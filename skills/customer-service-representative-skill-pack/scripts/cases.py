#!/usr/bin/env python3
"""The case log: one row per customer case. One email thread or call = one case.

  cases.py log --thread T --msg M --customer a@b.com --type known --summary "..."
               [--status open|waiting|solved|closed] [--owner Sam] [--due YYYY-MM-DD]
               [--card "..."] [--channel email] [--received ISO] [--replied ISO]
               [--answered ISO] [--auto] [--id N]
  cases.py seen MSG             exit 0 if that message was already handled, else 1
  cases.py skip MSG --why "..." handled with no case (spam, phishing, legal): never picked up again
  cases.py find a@b.com
  cases.py show N
  cases.py due [--date YYYY-MM-DD]
  cases.py stale --days 7       waiting on the customer and quiet that long
  cases.py report [--days 7] [--date YYYY-MM-DD]
  cases.py open                 every open and waiting case, with its thread
  cases.py limits a@b.com       automatic messages today, refunds and changes in 30 days, refunds today

--sent records one message sent with no person. --action "refund 29" records money or a change made.

--replied is the first message back (an acknowledgement counts). --answered is the real answer.
A known --thread or --id updates that case; otherwise a new one is added.
Run it from the project root. File: data/support/cases.csv (--file).
"""
import argparse
import contextlib
import csv
import datetime as dt
import os
import re
import statistics
import sys
import tempfile
import time

TYPES = ["known", "lookup", "change", "complaint", "sensitive", "unknown"]
STATUS = ["open", "waiting", "solved", "closed"]
FIELDS = ["id", "thread", "msgs", "customer", "channel", "type", "summary", "status", "owner",
          "due", "card", "auto", "auto_count", "received", "replied", "answered", "updated", "reopened",
          "sends", "actions"]
TEXT = ("thread", "customer", "channel", "summary", "owner", "card")


def load(path):
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return [{k: r.get(k) or "" for k in FIELDS} for r in csv.DictReader(f)]


def save(path, rows):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path) or ".", suffix=".tmp")
    with os.fdopen(fd, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FIELDS)
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp, path)


@contextlib.contextmanager
def locked(path):
    """One writer at a time, so two runs can't drop each other's rows."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    lock = path + ".lock"
    for _ in range(600):
        try:
            os.close(os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
            break
        except FileExistsError:
            try:
                if time.time() - os.path.getmtime(lock) > 60:
                    os.remove(lock)  # left by a run that died
            except OSError:
                pass
            time.sleep(0.1)
    else:
        sys.exit("cases.csv is locked, try again")
    try:
        yield
    finally:
        with contextlib.suppress(OSError):
            os.remove(lock)


def skipped(path):
    return os.path.join(os.path.dirname(path) or ".", "skipped.tsv")


def key(s):
    """Ids and addresses: kept exactly, only whitespace removed, so they always match."""
    return "".join((s or "").split())


def when(s):
    if not s:
        return None
    t = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def clean(s):
    """No card or bank numbers in the log, no spreadsheet formulas, one line."""
    s = re.sub(r"\b(?:\d[ -]?){8,}\d\b", "[number removed]", " ".join(s.split()))
    return "'" + s if s[:1] in "=+-@" else s


def hours(rows, key):
    w = [(when(r[key]) - when(r["received"])).total_seconds() / 3600 for r in rows if r[key]]
    return f"{statistics.median(w):.1f} h" if w else "unknown"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--file", default="data/support/cases.csv")
    sub = p.add_subparsers(dest="cmd", required=True)
    lg = sub.add_parser("log")
    for name in ("id", "msg", "due", "received", "replied", "answered") + TEXT:
        lg.add_argument("--" + name)
    lg.add_argument("--type", choices=TYPES)
    lg.add_argument("--status", choices=STATUS)
    lg.add_argument("--auto", action="store_true", help="an answer sent with no person")
    lg.add_argument("--sent", action="store_true", help="a message just went out with no person")
    lg.add_argument("--action", help='money or account change made, such as "refund 29"')
    sub.add_parser("open")
    sub.add_parser("limits").add_argument("customer")
    sub.add_parser("seen").add_argument("msg")
    sk = sub.add_parser("skip")
    sk.add_argument("msg")
    sk.add_argument("--why", required=True)
    sub.add_parser("find").add_argument("customer")
    sub.add_parser("show").add_argument("id")
    sub.add_parser("due").add_argument("--date")
    sub.add_parser("stale").add_argument("--days", type=int, default=7)
    rp = sub.add_parser("report")
    rp.add_argument("--days", type=int, default=7)
    rp.add_argument("--date")
    a = p.parse_args()
    try:
        if a.cmd in ("log", "skip"):
            with locked(a.file):
                run(a)
        else:
            run(a)
    except ValueError as e:
        sys.exit(f"bad date: {e}")


def run(a):
    rows = load(a.file)
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)

    def line(r):
        return (f'{r["id"]} {r["status"]} {r["type"]} {r["owner"] or "no owner"} due {r["due"] or "-"} '
                f'auto_replies {r["auto_count"] or 0}: {r["summary"]} ({r["customer"]})')

    if a.cmd == "log":
        if a.due:
            dt.date.fromisoformat(a.due)
        for v in (a.received, a.replied, a.answered):
            when(v)
        a.thread, a.customer, a.msg = key(a.thread), key(a.customer), key(a.msg)
        row = None
        if a.id:
            row = next((r for r in rows if r["id"] == a.id), None)
            if not row:
                sys.exit(f"no case {a.id}")
        elif a.thread:
            row = next((r for r in rows if r["thread"] == a.thread), None)
        if not row:
            if not (a.customer and a.type and a.summary):
                sys.exit("a new case needs --customer, --type and --summary")
            row = dict.fromkeys(FIELDS, "")
            row.update(id=str(max([int(r["id"]) for r in rows] or [0]) + 1), status="open",
                       received=a.received or now.isoformat())
            rows.append(row)
        if a.status in ("open", "waiting") and row["status"] in ("solved", "closed"):
            row["reopened"] = "yes"
            row["due"] = ""
        for name in TEXT:
            if getattr(a, name):
                value = getattr(a, name)
                row[name] = value if name in ("thread", "customer") else clean(value)
        for name in ("type", "status", "due"):
            if getattr(a, name):
                row[name] = getattr(a, name)
        for name in ("replied", "answered"):
            if getattr(a, name) and not row[name]:
                row[name] = getattr(a, name)
        if a.msg and a.msg not in row["msgs"].split():
            row["msgs"] = (row["msgs"] + " " + a.msg).strip()
        if a.auto:
            row["auto"] = "yes"
            row["auto_count"] = str(int(row["auto_count"] or 0) + 1)
        if row["status"] == "open" and not row["due"]:
            row["due"] = (now.date() + dt.timedelta(days=1)).isoformat()
        if a.sent:
            row["sends"] = (row["sends"] + " " + now.isoformat()).strip()
        if a.action:
            entry = now.isoformat() + "=" + "_".join(a.action.split())
            row["actions"] = (row["actions"] + " " + entry).strip()
        row["updated"] = now.isoformat()
        save(a.file, rows)
        print(row["id"])
        if row["status"] == "open" and not row["owner"]:
            print(f'warning: case {row["id"]} is open with no owner, add --owner', file=sys.stderr)
    elif a.cmd == "open":
        for r in rows:
            if r["status"] in ("open", "waiting"):
                print(line(r) + f' thread {r["thread"] or "-"}')
    elif a.cmd == "limits":
        who, today = key(a.customer).lower(), now.date()
        sends = [when(t) for r in rows if r["customer"].lower() == who for t in r["sends"].split()]
        acts = [(when(t), v, r["customer"].lower()) for r in rows for t, v in
                (x.split("=", 1) for x in r["actions"].split())]
        mine = [f"{t.date()} {v}" for t, v, c in acts if c == who and now - t <= dt.timedelta(days=30)]
        print(f"messages today: {sum(1 for t in sends if t.date() == today)}")
        print(f"actions in 30 days: {', '.join(mine) or 'none'}")
        print(f"refunds today, all customers: {sum(1 for t, v, c in acts if t.date() == today and v.startswith('refund'))}")
    elif a.cmd == "skip":
        with open(skipped(a.file), "a", encoding="utf-8") as f:
            f.write(f"{key(a.msg)}\t{now.isoformat()}\t{clean(a.why)}\n")
    elif a.cmd == "seen":
        done = any(key(a.msg) in r["msgs"].split() for r in rows)
        if not done and os.path.exists(skipped(a.file)):
            with open(skipped(a.file), encoding="utf-8") as f:
                done = any(x.split("\t")[0] == key(a.msg) for x in f)
        sys.exit(0 if done else 1)
    elif a.cmd == "find":
        for r in rows:
            if r["customer"].lower() == key(a.customer).lower():
                print(line(r))
    elif a.cmd == "show":
        for r in rows:
            if r["id"] == a.id:
                print("\n".join(f"{k}: {v}" for k, v in r.items()))
    elif a.cmd == "due":
        today = a.date or now.date().isoformat()
        for r in rows:
            if r["status"] in ("open", "waiting") and r["due"] and r["due"] <= today:
                print(line(r))
    elif a.cmd == "stale":
        for r in rows:
            if r["status"] == "waiting" and r["updated"] and now - when(r["updated"]) >= dt.timedelta(days=a.days):
                print(line(r))
    else:
        end = (when(a.date) + dt.timedelta(days=1)) if a.date else now + dt.timedelta(seconds=1)
        start = end - dt.timedelta(days=a.days)
        got = [r for r in rows if r["received"] and start <= when(r["received"]) < end]
        print(f"cases: {len(got)}")
        print(f"not replied: {sum(1 for r in got if not r['replied'])}")
        print(f"median first reply (acknowledgements count): {hours(got, 'replied')}")
        print(f"median real answer: {hours(got, 'answered')}")
        print(f"no real answer yet: {sum(1 for r in got if not r['answered'] and r['status'] in ('open', 'waiting'))}")
        print(f"solved: {sum(1 for r in got if r['status'] in ('solved', 'closed'))}")
        print(f"answered with no person: {sum(1 for r in got if r['auto'] == 'yes' and r['reopened'] != 'yes')}")
        print(f"reopened: {sum(1 for r in got if r['reopened'] == 'yes')}")
        print(f"how-to with no card: {sum(1 for r in got if not r['card'] and r['type'] in ('known', 'unknown'))}")
        print("by type: " + ", ".join(f"{t} {n}" for t in TYPES if (n := sum(1 for r in got if r["type"] == t))))


if __name__ == "__main__":
    main()
