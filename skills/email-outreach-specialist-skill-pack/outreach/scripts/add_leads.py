"""Add leads to data/leads/leads.csv, skipping duplicates.

Usage (from the project root):
    python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/add_leads.py leads.json
    python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/add_leads.py leads.json --dir path/to/outbound

Input: a JSON array of lead objects. Required keys: score, company, website,
signal_type, signal, signal_url, contact_email, email_source (the page where the
email is published; no email, not a lead). signal_type must be a slug from the Hot signals
section of data/leads/profile.md. Duplicates are matched by website domain.
"""

import argparse
import re
import csv
import json
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

from find_emails import blocked

DEFAULT_DIR = Path("data/leads")

FIELDS = [
    "date_found",
    "score",
    "confidence",
    "company",
    "website",
    "domain",
    "service_type",
    "company_size",
    "country",
    "signal_type",
    "signal",
    "signal_url",
    "signal_date",
    "role",
    "role_tasks",
    "contact_name",
    "contact_title",
    "contact_linkedin",
    "contact_email",
    "email_source",
    "contact_whatsapp",
    "contact_phone",
    "phone_source",
    "status",
    "campaign",
    "variant",
    "step",
    "last_contacted",
    "origin",
    "thread",
    "call_date",
    "event_id",
    "notes",
]
REQUIRED = ["score", "company", "website", "signal_type", "signal", "signal_url", "contact_email", "email_source"]


def load_signal_types(path: Path) -> set[str]:
    """Slugs from lines like "- `hiring`: ..." in the Hot signals section of profile.md."""
    if not path.exists():
        return set()
    text = path.read_text(encoding="utf-8")
    if "## Hot signals" in text:
        text = text.split("## Hot signals", 1)[1].split("\n## ", 1)[0]
    return {m for m in re.findall(r"^- `([a-z0-9_]+)`", text, re.M)}


SCORES = {"hot", "warm", "cold"}
CONFIDENCE = {"", "high", "medium", "low"}


def domain_of(url: str) -> str:
    url = url.strip().lower()
    if "://" not in url:
        url = "https://" + url
    host = urlparse(url).netloc.split(":")[0]
    return host.removeprefix("www.")


def upgrade_header(csv_path: Path) -> list[str]:
    """Rewrite the CSV with the current FIELDS if its header is older (keeps all data)."""
    if not csv_path.exists():
        return FIELDS
    with csv_path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        header = reader.fieldnames or []
        rows = list(reader)
    if all(k in header for k in FIELDS):
        return header
    fields = FIELDS + [h for h in header if h not in FIELDS]
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return fields


def load_existing(csv_path: Path) -> set[str]:
    if not csv_path.exists():
        return set()
    with csv_path.open(newline="", encoding="utf-8") as f:
        return {row["domain"] for row in csv.DictReader(f) if row.get("domain")}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("input", help="JSON file with a list of leads")
    parser.add_argument("--dir", default=str(DEFAULT_DIR), help="outbound folder (holds leads.csv and profile.md)")
    args = parser.parse_args()

    out_dir = Path(args.dir)
    csv_path = out_dir / "leads.csv"
    leads = json.loads(Path(args.input).read_text(encoding="utf-8"))
    if not isinstance(leads, list):
        print("Input must be a JSON array of leads.", file=sys.stderr)
        return 1

    signal_types = load_signal_types(out_dir / "profile.md")
    if not signal_types:
        print("No signal slugs in the Hot signals section of profile.md. Run setup first.", file=sys.stderr)
        return 1

    # "- require_linkedin: yes" in profile.md: a lead needs the buyer's own LinkedIn profile.
    profile = (out_dir / "profile.md").read_text(encoding="utf-8")
    need_profile = bool(re.search(r"^- require_linkedin:\s*yes\b", profile, re.M | re.I))

    fields = upgrade_header(csv_path)
    seen = load_existing(csv_path)
    added, skipped, invalid = [], [], []
    today = date.today().isoformat()

    for lead in leads:
        missing = [k for k in REQUIRED if not str(lead.get(k, "")).strip()]
        if missing:
            invalid.append((lead.get("company", "?"), f"missing {', '.join(missing)}"))
            continue
        if lead["signal_type"] not in signal_types:
            invalid.append((lead["company"], f"bad signal_type {lead['signal_type']!r}"))
            continue
        if str(lead["score"]).lower() not in SCORES:
            invalid.append((lead["company"], f"bad score {lead['score']!r} (skip leads are not saved)"))
            continue
        if str(lead.get("confidence", "")).lower() not in CONFIDENCE:
            invalid.append((lead["company"], f"bad confidence {lead['confidence']!r}"))
            continue
        if need_profile and "linkedin.com/in/" not in str(lead.get("contact_linkedin", "")):
            invalid.append((lead["company"], "no buyer's LinkedIn profile (contact_linkedin), require_linkedin is on"))
            continue
        if blocked(lead["contact_email"]):
            invalid.append((lead["company"], f"{lead['contact_email']} is not for outreach (privacy, legal, complaints, support, press)"))
            continue
        has_number = any(str(lead.get(k, "")).strip() for k in ("contact_whatsapp", "contact_phone"))
        if has_number and not str(lead.get("phone_source", "")).strip():
            invalid.append((lead["company"], "contact_whatsapp/contact_phone needs phone_source (page where it is published)"))
            continue
        domain = domain_of(lead["website"])
        if domain in seen:
            skipped.append(lead["company"])
            continue
        seen.add(domain)
        row = {k: str(lead.get(k, "")).strip() for k in FIELDS}
        row.update(
            date_found=today,
            domain=domain,
            score=row["score"].lower(),
            confidence=row["confidence"].lower(),
            status=row["status"] or "new",
            origin=row["origin"] or "outbound",
        )
        added.append(row)

    csv_path.parent.mkdir(parents=True, exist_ok=True)
    new_file = not csv_path.exists()
    with csv_path.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, restval="", lineterminator="\n")
        if new_file:
            writer.writeheader()
        writer.writerows(added)

    print(f"Added {len(added)} | duplicates skipped {len(skipped)} | invalid {len(invalid)}")
    for row in added:
        print(f"  + [{row['score']}] {row['company']} ({row['domain']}) [{row['signal_type']}]")
    for row in added:
        if row["signal_type"] == "hiring" and not row["role_tasks"]:
            print(f"  ? {row['company']}: no role_tasks (2 to 4 repeatable tasks from the job ad), the email needs them")
    for name in skipped:
        print(f"  = {name} already in pipeline")
    for name, reason in invalid:
        print(f"  ! {name}: {reason}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
