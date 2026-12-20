"""Add leads to leads/pipeline.csv, skipping ones already there.

Usage (from the project root):
    python .claude/skills/leads-onboarding/scripts/add_lead.py leads.json
    python .claude/skills/leads-onboarding/scripts/add_lead.py leads.json --dir path/to/leads

Input: a JSON array. Required: name, email. Optional: origin (inbound or outbound,
default inbound), mailbox, thread, company, website, source, service, summary,
budget, timeline, score (hot, warm, cold, spam), notes.
email-outbound uses this to hand over leads that replied with interest.
A duplicate is the same email with the same thread (or no thread on either).
"""

import argparse
import csv
import json
import sys
from datetime import date
from pathlib import Path

FIELDS = [
    "date_received", "origin", "mailbox", "name", "email", "company", "website", "source",
    "service", "summary", "budget", "timeline", "score", "status", "step", "last_contacted",
    "times_offered", "call_date", "event_id", "thread", "notes",
]
ORIGINS = {"inbound", "outbound"}
SCORES = {"", "hot", "warm", "cold", "spam"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("input")
    parser.add_argument("--dir", default="leads", help="leads folder (holds pipeline.csv)")
    args = parser.parse_args()

    csv_path = Path(args.dir) / "pipeline.csv"
    items = json.loads(Path(args.input).read_text(encoding="utf-8"))
    if not isinstance(items, list):
        print("Input must be a JSON array.", file=sys.stderr)
        return 1

    seen = set()
    if csv_path.exists():
        with csv_path.open(newline="", encoding="utf-8") as f:
            seen = {(r["email"].lower(), r.get("thread", "")) for r in csv.DictReader(f)}

    added, dupes, invalid = [], [], []
    for it in items:
        name, email = str(it.get("name", "")).strip(), str(it.get("email", "")).strip().lower()
        if not name or "@" not in email:
            invalid.append((name or "?", "needs name and a valid email"))
            continue
        score = str(it.get("score", "")).strip().lower()
        if score not in SCORES:
            invalid.append((name, f"bad score {score!r}"))
            continue
        origin = str(it.get("origin", "") or "inbound").strip().lower()
        if origin not in ORIGINS:
            invalid.append((name, f"bad origin {origin!r}"))
            continue
        key = (email, str(it.get("thread", "")).strip())
        if key in seen:
            dupes.append(name)
            continue
        seen.add(key)
        row = {k: str(it.get(k, "")).strip() for k in FIELDS}
        row.update(date_received=row["date_received"] or date.today().isoformat(), name=name, email=email,
                   origin=origin, score=score, status="spam" if score == "spam" else "new", step="0")
        added.append(row)

    new_file = not csv_path.exists()
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        if new_file:
            w.writeheader()
        w.writerows(added)

    print(f"Added {len(added)} | duplicates skipped {len(dupes)} | invalid {len(invalid)}")
    for r in added:
        print(f"  + [{r['origin']}, {r['score'] or 'unscored'}] {r['name']} <{r['email']}> {r['company']} {r['summary'][:60]}")
    for n in dupes:
        print(f"  = {n} already in pipeline.csv")
    for n, why in invalid:
        print(f"  ! {n}: {why}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
