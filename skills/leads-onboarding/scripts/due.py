"""List what needs doing: leads not answered yet, drafts not sent, follow-ups due, and calls coming up.

Usage (from the project root):
    python .claude/skills/leads-onboarding/scripts/due.py
    python .claude/skills/leads-onboarding/scripts/due.py --today 2027-01-15 --dir path/to/leads

Follow-ups for status "replied" or "times_offered": step 2 after 1 day, step 3 after
3 days, step 4 after 7 days; 7 days after step 4 the lead closes as lost.
Calls: status "call_booked" with a call_date today or tomorrow.
"""

import argparse
import csv
import re
import sys
from datetime import date, timedelta
from pathlib import Path

GAP_AFTER_STEP = {1: 1, 2: 3, 3: 7}
OPEN = {"replied", "times_offered"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dir", default="leads")
    parser.add_argument("--today", default=date.today().isoformat(), help="YYYY-MM-DD")
    args = parser.parse_args()
    today = date.fromisoformat(args.today)
    csv_path = Path(args.dir) / "pipeline.csv"
    if not csv_path.exists():
        print(f"No pipeline at {csv_path}. Run setup first.")
        return 1

    new, drafted, due, closing, calls, problems = [], [], [], [], [], []
    with csv_path.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            who = f"{r['name']} ({r.get('company') or r['email']}, {r.get('origin') or 'inbound'})"
            status = r.get("status", "")
            if status == "new":
                new.append((r.get("score") or "unscored", r["date_received"], who))
            elif status == "drafted":
                drafted.append((r.get("score") or "unscored", who))
            elif status == "call_booked":
                m = re.search(r"\d{4}-\d{2}-\d{2}", r.get("call_date", ""))
                if m and today <= date.fromisoformat(m.group()) <= today + timedelta(days=1):
                    calls.append((r["call_date"], who))
            elif status in OPEN:
                try:
                    step = int(r.get("step") or 0)
                    last = date.fromisoformat(r["last_contacted"])
                except ValueError:
                    problems.append(who)
                    continue
                days = (today - last).days
                if step >= 4:
                    if days >= 7:
                        closing.append(who)
                elif step >= 1 and days >= GAP_AFTER_STEP[step]:
                    due.append((step + 1, days, status, who))

    print(f"Calls today/tomorrow {len(calls)} | new {len(new)} | drafts not sent {len(drafted)} | follow-ups due {len(due)} | to close {len(closing)}")
    for when, who in sorted(calls):
        print(f"  CALL {when} | {who}: prep note needed")
    for score, received, who in sorted(new):
        print(f"  NEW [{score}] {who}, received {received}")
    for score, who in sorted(drafted):
        print(f"  DRAFT waiting to be sent [{score}] {who}")
    for step, days, status, who in sorted(due):
        print(f"  FOLLOW-UP step {step} | {days}d since last | {status} | {who}")
    for who in closing:
        print(f"  CLOSE as lost (no reply after step 4) | {who}")
    for who in problems:
        print(f"  ! {who}: fix step or last_contacted")
    return 0


if __name__ == "__main__":
    sys.exit(main())
