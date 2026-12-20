"""List what needs doing today: unanswered inquiries, inbound follow-ups due, and onboarding items overdue.

Inquiries with status "drafted" are listed as drafts waiting to be sent.

Usage (from the project root):
    python .claude/skills/client-onboarding/scripts/due.py
    python .claude/skills/client-onboarding/scripts/due.py --today 2027-01-15 --dir path/to/clients

Inbound follow-ups (after the last message, status "replied"): step 2 after 1 day,
step 3 after 3 days, step 4 after 7 days; after step 4 the lead closes as lost.
Onboarding: rows in clients/<client>/onboarding.md with a due date before today and Done empty.
"""

import argparse
import csv
import re
import sys
from datetime import date
from pathlib import Path

GAP_AFTER_STEP = {1: 1, 2: 3, 3: 7}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dir", default="clients")
    parser.add_argument("--today", default=date.today().isoformat(), help="YYYY-MM-DD")
    args = parser.parse_args()
    today = date.fromisoformat(args.today)
    root = Path(args.dir)

    unanswered, drafted, due, closing, problems = [], [], [], [], []
    csv_path = root / "inbound.csv"
    if csv_path.exists():
        with csv_path.open(newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                who = f"{r['name']} ({r.get('company') or r['email']})"
                if r["status"] == "new":
                    unanswered.append((r.get("score") or "unscored", r["date_received"], who))
                    continue
                if r["status"] == "drafted":
                    drafted.append((r.get("score") or "unscored", who))
                    continue
                if r["status"] != "replied":
                    continue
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
                    due.append((step + 1, days, who))

    overdue = []
    for ob in sorted(root.glob("*/onboarding.md")):
        text = ob.read_text(encoding="utf-8")
        if re.search(r"^Status:\s*onboarded", text, re.M | re.I):
            continue
        for line in text.splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) != 4 or cells[0] in ("Item", "") or set(cells[0]) <= {"-"}:
                continue
            item, owner, due_s, done = cells
            m = re.search(r"\d{4}-\d{2}-\d{2}", due_s)  # tolerates "Mon 2027-01-04 (proposed)"
            if not m:
                continue
            d = date.fromisoformat(m.group())
            if not done and d < today:
                overdue.append((ob.parent.name, item, owner, (today - d).days))

    print(f"Unanswered {len(unanswered)} | drafts not sent {len(drafted)} | follow-ups due {len(due)} | to close {len(closing)} | onboarding overdue {len(overdue)}")
    for score, received, who in sorted(unanswered):
        print(f"  NEW [{score}] {who}, received {received}")
    for score, who in sorted(drafted):
        print(f"  DRAFT waiting to be sent [{score}] {who}")
    for step, days, who in sorted(due):
        print(f"  FOLLOW-UP step {step} | {days}d since last | {who}")
    for who in closing:
        print(f"  CLOSE as lost (no reply after step 4) | {who}")
    for client, item, owner, days in overdue:
        print(f"  ONBOARDING {client} | {item} ({owner}) | {days}d overdue")
    for who in problems:
        print(f"  ! {who}: fix step or last_contacted")
    return 0


if __name__ == "__main__":
    sys.exit(main())
