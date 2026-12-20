"""List leads whose next follow-up is due.

Usage (from the project root):
    python .claude/skills/email-leads-generation/scripts/due_followups.py
    python .claude/skills/email-leads-generation/scripts/due_followups.py --today 2027-01-15 --dir path/to/outbound

A lead is due when status is "contacted", step is 1 to 4, and the days since
last_contacted reach the gap for its next step (cadence: day 0, 3, 7, 14, 21+).
"""

import argparse
import csv
import sys
from datetime import date
from pathlib import Path

DEFAULT_DIR = Path("leads")

# step already sent -> days to wait before the next step
GAP_AFTER_STEP = {1: 3, 2: 4, 3: 7, 4: 7}
LAST_STEP = 5


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dir", default=str(DEFAULT_DIR), help="outbound folder (holds leads.csv)")
    parser.add_argument("--today", default=date.today().isoformat(), help="YYYY-MM-DD")
    args = parser.parse_args()

    today = date.fromisoformat(args.today)
    csv_path = Path(args.dir) / "leads.csv"
    if not csv_path.exists():
        print(f"No pipeline file at {csv_path}")
        return 1

    due, waiting, problems = [], 0, []
    with csv_path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row.get("status") != "contacted":
                continue
            try:
                step = int(row.get("step") or 0)
                last = date.fromisoformat(row.get("last_contacted", ""))
            except ValueError:
                problems.append(row.get("company", "?"))
                continue
            if step >= LAST_STEP or step < 1:
                continue
            days = (today - last).days
            if days >= GAP_AFTER_STEP[step]:
                due.append((row["campaign"], step + 1, days, row["company"], row["domain"]))
            else:
                waiting += 1

    print(f"Due {len(due)} | waiting {waiting} | bad step/date {len(problems)}")
    for campaign, next_step, days, company, domain in sorted(due):
        tag = " (breakup)" if next_step == LAST_STEP else ""
        print(f"  {campaign} | step {next_step}{tag} | {days}d since last | {company} ({domain})")
    for name in problems:
        print(f"  ! {name}: fix step or last_contacted")
    return 0


if __name__ == "__main__":
    sys.exit(main())
