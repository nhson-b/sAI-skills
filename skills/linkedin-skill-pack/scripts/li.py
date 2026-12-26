#!/usr/bin/env python3
"""The LinkedIn lead list (data/linkedin/leads.csv): add leads, say what's due, record what happened.

  python li.py add leads.json          add new companies (keys: company, name, title, profile_url, ...)
  python li.py import other.csv        copy leads with a named person from an email lead list
  python li.py no-profile              rows still missing a profile URL
  python li.py due                     what to do today, inside the daily limits (JSON)
  python li.py set "<company>" <status> [--date YYYY-MM-DD] [--note "..."]

Statuses: new, ready (listed to connect), invited (request sent), connected, dm1, fu1, fu2,
replied, booked, lost, do_not_contact.
"""
import argparse
import csv
import datetime as dt
import json
import sys
import urllib.parse
from pathlib import Path

FIELDS = ["date_found", "company", "website", "country", "name", "title", "profile_url", "company_linkedin",
          "signal", "signal_url", "role_tasks", "status", "status_date", "notes"]
STATUSES = ["new", "ready", "invited", "connected", "dm1", "fu1", "fu2", "replied", "booked", "lost", "do_not_contact"]


def read(path):
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as f:
        return [{k: (row.get(k) or "") for k in FIELDS} for row in csv.DictReader(f)]


def write(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def key(company):
    return " ".join(company.lower().split())


def setting(folder, name, default):
    p = folder / "profile.md"
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.startswith(f"- {name}:"):
                value = line.split(":", 1)[1].split("(")[0].strip()
                if value.isdigit():
                    return int(value)
    return default


def add(rows, new, today):
    seen = {key(r["company"]) for r in rows}
    added = 0
    for lead in new:
        company = str(lead.get("company", "")).strip()
        if not company or key(company) in seen:
            continue
        seen.add(key(company))
        row = {k: str(lead.get(k, "") or "").strip() for k in FIELDS}
        row.update(date_found=today, status="new", status_date=today)
        if "linkedin.com/in/" not in row["profile_url"]:
            row["profile_url"] = ""
        rows.append(row)
        added += 1
    return added


def from_email_list(path):
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            name = (r.get("contact_name") or "").split(";")[0].strip()
            if not name or r.get("status") in ("lost", "do_not_contact"):
                continue
            yield {**{k: r.get(k, "") for k in ("company", "website", "country", "signal", "signal_url", "role_tasks")},
                   "name": name, "title": r.get("contact_title", ""), "profile_url": r.get("contact_linkedin", ""),
                   "notes": "emailed" if r.get("last_contacted") else ""}


def link(row):
    """The profile, or a LinkedIn people search the owner can tap when the profile isn't known."""
    return row["profile_url"] or ("https://www.linkedin.com/search/results/people/?keywords="
                                  + urllib.parse.quote(f"{row['name']} {row['company']}"))


def due(rows, folder, today):
    def age(r):
        try:
            return (today - dt.date.fromisoformat(r["status_date"])).days
        except ValueError:
            return 0

    def pick(status, days=0, cap=None):
        out = [{**r, "link": link(r)} for r in rows if r["status"] == status and age(r) >= days]
        return out[:cap] if cap is not None else out

    per_day = setting(folder, "connects_per_day", 10)
    listed = sum(1 for r in rows if r["status"] == "ready")
    # Profile known first, then newest. Never pile up more than three days of unsent requests.
    fresh = sorted((r for r in rows if r["status"] == "new" and r["name"]),
                   key=lambda r: (not r["profile_url"], r["date_found"]))
    room = max(0, min(per_day, per_day * 3 - listed))
    return {
        "connect": [{**r, "link": link(r)} for r in fresh[:room]],
        "waiting_to_connect": listed,
        "dm1": pick("connected"),
        "followup1": pick("dm1", setting(folder, "followup1_days", 4)),
        "followup2": pick("fu1", setting(folder, "followup2_days", 7)),
        "close": pick("fu2", setting(folder, "close_days", 14)),
        "open_replies": pick("replied"),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["add", "import", "due", "set", "no-profile"])
    ap.add_argument("args", nargs="*")
    ap.add_argument("--dir", default="data/linkedin")
    ap.add_argument("--date", help="today, YYYY-MM-DD, in the owner's time zone")
    ap.add_argument("--note")
    a = ap.parse_args()
    folder = Path(a.dir)
    path = folder / "leads.csv"
    rows = read(path)
    today = dt.date.fromisoformat(a.date) if a.date else dt.date.today()
    if a.cmd in ("add", "import"):
        new = (json.loads(Path(a.args[0]).read_text(encoding="utf-8")) if a.cmd == "add"
               else from_email_list(a.args[0]))
        n = add(rows, new, today.isoformat())
        write(path, rows)
        print(f"Added {n}, {len(rows)} on the list.")
    elif a.cmd == "due":
        json.dump(due(rows, folder, today), sys.stdout, indent=1, ensure_ascii=False)
        print()
    elif a.cmd == "no-profile":
        print(json.dumps([{"company": r["company"], "name": r["name"]} for r in rows
                          if r["name"] and not r["profile_url"] and r["status"] in ("new", "ready")], ensure_ascii=False))
    else:
        company, status = a.args
        if status not in STATUSES:
            sys.exit(f"Status must be one of: {', '.join(STATUSES)}")
        hits = [r for r in rows if key(r["company"]) == key(company)]
        if not hits:
            sys.exit(f"Not on the list: {company}")
        for r in hits:
            r["status"], r["status_date"] = status, today.isoformat()
            if a.note:
                r["notes"] = f"{r['notes']}; {a.note}".strip("; ")
        write(path, rows)
        print(f"{company}: {status}")


if __name__ == "__main__":
    main()
