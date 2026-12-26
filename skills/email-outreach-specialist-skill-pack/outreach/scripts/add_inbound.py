"""Add leads who emailed first to the shared leads table (data/leads/leads.csv).

Usage (from the project root):
    python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/add_inbound.py inquiries.json
    python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/add_inbound.py inquiries.json --csv path/to/leads.csv

Input: a JSON array. Required: name, email. Optional: company, website, country,
thread, summary, score (hot, warm, cold), status (interested or not_a_fit, default
interested), notes. Rows get origin "inbound", signal_type "inbound" and the summary
as the signal. Anyone already in the table (same email) is skipped: for an
outbound lead who said yes, change its row's status to interested instead.
"""

import argparse
import csv
import json
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

HEADER = Path(__file__).resolve().parents[1] / "assets" / "leads.csv"
STATUSES = {"interested", "not_a_fit"}
SCORES = {"", "hot", "warm", "cold"}


def domain_of(url: str) -> str:
    url = url.strip().lower()
    if not url:
        return ""
    if "://" not in url:
        url = "https://" + url
    return urlparse(url).netloc.split(":")[0].removeprefix("www.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("input")
    parser.add_argument("--csv", default="data/leads/leads.csv", help="the shared leads table")
    args = parser.parse_args()

    csv_path = Path(args.csv)
    items = json.loads(Path(args.input).read_text(encoding="utf-8"))
    if not isinstance(items, list):
        print("Input must be a JSON array.", file=sys.stderr)
        return 1

    if csv_path.exists():
        with csv_path.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            fields = reader.fieldnames
            emails = {r.get("contact_email", "").lower() for r in reader}
    else:
        fields = HEADER.read_text(encoding="utf-8").strip().split(",")
        emails = set()
    missing = [c for c in ("origin", "thread", "call_date", "event_id") if c not in fields]
    if missing:
        print(f"{csv_path} has no {', '.join(missing)} column(s). Add them to its header first.", file=sys.stderr)
        return 1

    added, dupes, invalid = [], [], []
    today = date.today().isoformat()
    for it in items:
        name, email = str(it.get("name", "")).strip(), str(it.get("email", "")).strip().lower()
        if not name or "@" not in email:
            invalid.append((name or "?", "needs name and a valid email"))
            continue
        status = str(it.get("status", "") or "interested").strip().lower()
        score = str(it.get("score", "")).strip().lower()
        if status not in STATUSES:
            invalid.append((name, f"status must be interested or not_a_fit, not {status!r}"))
            continue
        if score not in SCORES:
            invalid.append((name, f"bad score {score!r}"))
            continue
        if email in emails:
            dupes.append(name)
            continue
        emails.add(email)
        website = str(it.get("website", "")).strip()
        row = {k: "" for k in fields}
        row.update(
            date_found=today, score=score, company=str(it.get("company", "")).strip(), website=website,
            domain=domain_of(website) or email.split("@")[1], country=str(it.get("country", "")).strip(),
            signal_type="inbound", signal=str(it.get("summary", "")).strip(), signal_date=today,
            contact_name=name, contact_email=email, email_source="they emailed us",
            status=status, origin="inbound", thread=str(it.get("thread", "")).strip(),
            notes=str(it.get("notes", "")).strip(),
        )
        added.append({k: row.get(k, "") for k in fields})

    new_file = not csv_path.exists()
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        if new_file:
            w.writeheader()
        w.writerows(added)

    print(f"Added {len(added)} | already in the table {len(dupes)} | invalid {len(invalid)}")
    for r in added:
        print(f"  + [{r['status']}, {r['score'] or 'unscored'}] {r['contact_name']} <{r['contact_email']}> {r['company']}")
    for n in dupes:
        print(f"  = {n} already in the table: update that row instead")
    for n, why in invalid:
        print(f"  ! {n}: {why}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
