"""List leads whose next follow-up is due.

Usage (from the project root):
    python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/due_followups.py
    python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/due_followups.py --today 2027-01-15 --dir path/to/outbound

A lead is due when status is "contacted", its step is below max_step, and the days
since last_contacted reach the gap for its next step (cadence: day 0, 3, 7, 14, 21+).
max_step comes from sending.md (1 to 5, default 5). Leads with no reply CLOSE_AFTER
days after their last step are listed to close as lost.
"""

import argparse
import csv
import re
import sys
from datetime import date
from pathlib import Path

DEFAULT_DIR = Path("data/leads")

# step already sent -> days to wait before the next step
GAP_AFTER_STEP = {1: 3, 2: 4, 3: 7, 4: 7}
LAST_STEP = 5
CLOSE_AFTER = 14


def read_max_step(folder: Path) -> int:
    path = folder / "sending.md"
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    m = re.search(r"^max_step:[ \t]*([1-5])[ \t]*$", text, re.M)
    return int(m.group(1)) if m else LAST_STEP


def split_due(rows, today: date, max_step: int):
    """Return (due, to_close, waiting count, problem companies)."""
    due, close, waiting, problems = [], [], 0, []
    for row in rows:
        if row.get("status") != "contacted":
            continue
        try:
            step = int(row.get("step") or 0)
            last = date.fromisoformat(row.get("last_contacted", ""))
        except ValueError:
            problems.append(row.get("company", "?"))
            continue
        if step < 1:
            problems.append(row.get("company", "?"))
            continue
        days = (today - last).days
        if step >= max_step:
            if days >= CLOSE_AFTER:
                close.append((row["company"], row["domain"], days))
            else:
                waiting += 1
        elif days >= GAP_AFTER_STEP[step]:
            due.append((row["campaign"], step + 1, days, row["company"], row["domain"]))
        else:
            waiting += 1
    return due, close, waiting, problems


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

    max_step = read_max_step(Path(args.dir))
    with csv_path.open(newline="", encoding="utf-8") as f:
        due, close, waiting, problems = split_due(csv.DictReader(f), today, max_step)

    print(f"Due {len(due)} | waiting {waiting} | to close {len(close)} | bad step/date {len(problems)}")
    for campaign, next_step, days, company, domain in sorted(due):
        tag = " (last one)" if next_step == max_step else ""
        print(f"  {campaign} | step {next_step}{tag} | {days}d since last | {company} ({domain})")
    for company, domain, days in close:
        print(f"  x {company} ({domain}): no reply {days}d after the last email, set status lost")
    for name in problems:
        print(f"  ! {name}: fix step or last_contacted")
    return 0


if __name__ == "__main__":
    sys.exit(main())
