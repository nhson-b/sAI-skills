"""Add caught leads to the inbound table (inbound/leads.csv), one row per person across channels.

Usage (from the project root):
    python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/add_leads.py caught.json
    python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/add_leads.py caught.json --csv path/to/leads.csv

Input: a JSON array. Required: channel (gmail, form, whatsapp) and email or phone.
Optional: name, company, website, country, message, source_ref, thread, received
(ISO time of their message; default now).

New people are added as status "new", step 0. Anyone already in the table (same
email, or same phone) is not added: the script prints MATCH with the row's
status, so the message is handled as a reply. A local number that fits more
than one row prints AMBIGUOUS and changes nothing. If the match was missing an email
or phone that the new message has, it is filled in; a WhatsApp message also
sets wa_last_inbound (the 24-hour window). last_inbound is left to update_lead.py.
"""

import argparse
import json
import sys
from datetime import date
from pathlib import Path

import _table as t


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("input")
    parser.add_argument("--csv", default="inbound/leads.csv", help="the inbound leads table")
    args = parser.parse_args()

    csv_path = Path(args.csv)
    items = json.loads(Path(args.input).read_text(encoding="utf-8"))
    if not isinstance(items, list):
        print("Input must be a JSON array.", file=sys.stderr)
        return 1

    fields, rows = t.load(csv_path)
    missing = [c for c in t.HEADER if c not in fields]
    if missing:
        print(f"{csv_path} has no {', '.join(missing)} column(s). Add them to its header first.", file=sys.stderr)
        return 1

    added, matched, bad, changed = [], [], [], False
    for i, it in enumerate(items):
        channel = str(it.get("channel", "")).strip().lower()
        email = t.norm_email(str(it.get("email", "")))
        phone = str(it.get("phone", "")).strip().removeprefix("whatsapp:")
        if channel not in t.CHANNELS:
            bad.append(f"item {i}: channel must be one of {', '.join(sorted(t.CHANNELS))}")
            continue
        if not email and not t.norm_phone(phone):
            bad.append(f"item {i}: needs an email or a phone")
            continue
        received = t.parse_time(str(it.get("received", ""))) or t.now_utc()

        hits = t.find(rows, email, phone)
        if len(hits) > 1 and email:
            by_email = [h for h in hits if t.norm_email(h.get("email", "")) == email]
            hits = by_email or hits
        if len(hits) > 1:
            names = "; ".join(t.who(h) for h in hits)
            matched.append(f"AMBIGUOUS {channel} message from {email or phone} matches {len(hits)} rows: {names}. Nothing changed: decide which person it is, then update that row.")
            continue
        if hits:
            r = hits[0]
            if email and not r.get("email"):
                r["email"], changed = email, True
            if phone and not r.get("phone"):
                r["phone"], changed = phone, True
            if channel == "whatsapp":
                r["wa_last_inbound"], changed = t.iso(received), True
            matched.append(f"MATCH [{r.get('status')}] {t.who(r)} <- new {channel} message")
            continue

        r = {k: "" for k in fields}
        r.update({
            "date_caught": date.today().isoformat(),
            "channel": channel,
            "source_ref": str(it.get("source_ref", "")),
            "name": str(it.get("name", "")).strip(),
            "company": str(it.get("company", "")).strip(),
            "email": email,
            "phone": phone,
            "website": str(it.get("website", "")).strip(),
            "country": str(it.get("country", "")).strip(),
            "message": " ".join(str(it.get("message", "")).split())[:500],
            "thread": str(it.get("thread", "")),
            "status": "new",
            "step": "0",
            "last_inbound": t.iso(received),
            "wa_last_inbound": t.iso(received) if channel == "whatsapp" else "",
        })
        rows.append(r)
        added.append(f"ADDED {t.who(r)}")
        changed = True

    if changed:
        t.save(csv_path, fields, rows)
    print(f"Added {len(added)} | matched existing {len(matched)} | rejected {len(bad)}")
    for line in added + matched:
        print("  " + line)
    for line in bad:
        print("  ! " + line)
    return 1 if bad and not added and not matched else 0


if __name__ == "__main__":
    sys.exit(main())
