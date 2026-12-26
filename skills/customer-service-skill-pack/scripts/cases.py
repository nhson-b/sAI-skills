#!/usr/bin/env python3
"""The case log: one row per customer case.

  cases.py log --customer a@b.com --type known --summary "..." [--status open|waiting|solved|closed]
               [--id N] [--owner Sam] [--due YYYY-MM-DD] [--card "..."] [--channel email]
               [--auto] [--replied ISO] [--received ISO]
  cases.py find a@b.com
  cases.py due [--date YYYY-MM-DD]
  cases.py report [--days 7] [--date YYYY-MM-DD]

--id updates a case; without it a new one is added. File: data/support/cases.csv (--file).
"""
import argparse
import csv
import datetime as dt
import os
import statistics
import sys

TYPES = ["known", "lookup", "change", "complaint", "sensitive", "unknown"]
STATUS = ["open", "waiting", "solved", "closed"]
FIELDS = ["id", "customer", "channel", "type", "summary", "status", "owner", "due",
          "card", "auto", "received", "replied", "updated", "reopened"]


def load(path):
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save(path, rows):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FIELDS)
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp, path)


def when(s):
    if not s:
        return None
    t = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--file", default="data/support/cases.csv")
    sub = p.add_subparsers(dest="cmd", required=True)
    lg = sub.add_parser("log")
    lg.add_argument("--id")
    for name in ("customer", "channel", "summary", "owner", "due", "card", "received", "replied"):
        lg.add_argument("--" + name)
    lg.add_argument("--type", choices=TYPES)
    lg.add_argument("--status", choices=STATUS)
    lg.add_argument("--auto", action="store_true", help="answered with no person")
    sub.add_parser("find").add_argument("customer")
    sub.add_parser("due").add_argument("--date")
    rp = sub.add_parser("report")
    rp.add_argument("--days", type=int, default=7)
    rp.add_argument("--date")
    a = p.parse_args()
    rows = load(a.file)
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)

    if a.cmd == "log":
        for v in (a.due,):
            if v:
                dt.date.fromisoformat(v)
        for v in (a.received, a.replied):
            when(v)
        if a.id:
            row = next((r for r in rows if r["id"] == a.id), None)
            if not row:
                sys.exit(f"no case {a.id}")
        else:
            if not (a.customer and a.type and a.summary):
                sys.exit("a new case needs --customer, --type and --summary")
            row = dict.fromkeys(FIELDS, "")
            row.update(id=str(max([int(r["id"]) for r in rows] or [0]) + 1), status="open",
                       received=now.isoformat())
            rows.append(row)
        if a.status == "open" and row["status"] in ("solved", "closed"):
            row["reopened"] = "yes"
        for name in ("customer", "channel", "type", "summary", "owner", "due", "card", "status", "received", "replied"):
            if getattr(a, name):
                row[name] = getattr(a, name)
        if a.auto:
            row["auto"] = "yes"
        row["updated"] = now.isoformat()
        save(a.file, rows)
        print(row["id"])
    elif a.cmd == "find":
        for r in rows:
            if r["customer"].lower() == a.customer.lower():
                print(f'{r["id"]} {r["status"]} {r["type"]}: {r["summary"]}')
    elif a.cmd == "due":
        today = a.date or now.date().isoformat()
        for r in rows:
            if r["status"] in ("open", "waiting") and r["due"] and r["due"] <= today:
                print(f'{r["id"]} due {r["due"]} {r["owner"] or "no owner"}: {r["summary"]} ({r["customer"]})')
    else:
        end = (when(a.date) + dt.timedelta(days=1)) if a.date else now + dt.timedelta(seconds=1)
        start = end - dt.timedelta(days=a.days)
        got = [r for r in rows if r["received"] and start <= when(r["received"]) < end]
        waits = [(when(r["replied"]) - when(r["received"])).total_seconds() / 3600 for r in got if r["replied"]]
        print(f"cases: {len(got)}")
        print(f"not replied: {sum(1 for r in got if not r['replied'])}")
        print(f"median first reply: {statistics.median(waits):.1f} h" if waits else "median first reply: unknown")
        print(f"solved: {sum(1 for r in got if r['status'] in ('solved', 'closed'))}")
        print(f"answered with no person: {sum(1 for r in got if r['auto'] == 'yes' and r['reopened'] != 'yes')}")
        print(f"reopened: {sum(1 for r in got if r['reopened'] == 'yes')}")
        print(f"no card: {sum(1 for r in got if not r['card'])}")
        print("by type: " + ", ".join(f"{t} {n}" for t in TYPES if (n := sum(1 for r in got if r["type"] == t))))


if __name__ == "__main__":
    main()
