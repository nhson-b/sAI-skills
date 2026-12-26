"""Plan today's cold sends: follow-ups due, and which new leads get today's first emails.

Usage (from the project root):
    python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/plan_today.py
    python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/plan_today.py --today 2027-01-15 --hour 10

Reads sending.md (status, warmup_start, ramp, send_countries, max_step), profile.md
(dial_level) and leads.csv. Changes nothing. The ramp caps first emails only:
follow-ups are limited per company (max_step), not per day. Pick order for new leads: the
decision maker's own email, then a named decision maker behind another inbox, then
nobody named (leads whose signal is over 30 days old are skipped); within each, countries in office hours now, then dial level, then a
person's email over a shared inbox, then the newest date_found. Ends with results so far, by email variant.
"""

import argparse
import csv
import re
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timezone
from pathlib import Path

from due_followups import read_max_step, split_due

DEFAULT_DIR = Path("data/leads")
RAMP = [(21, 10), (14, 5), (0, 2)]  # default: days since warmup_start -> first emails per day
# Rough offsets are enough to tell day from night.
UTC_OFFSET = {"uk": 0, "united kingdom": 0, "ireland": 0, "australia": 10, "new zealand": 12}
SHARED = {
    "hello", "hi", "hey", "info", "contact", "contactus", "enquiries", "enquiry", "inquiries", "admin",
    "office", "team", "mail", "email", "sales", "support", "help", "marketing", "press", "media", "studio",
    "reception", "general", "customerservice", "privacy", "accounts",
}
HIRING_INBOX = {"careers", "career", "jobs", "job", "hr", "recruitment", "recruiting", "talent", "people", "work"}
SAID_YES = {"interested", "time_asked", "call_booked", "won"}
# Rows whose last_contacted is still the date of a cold email.
COLD_SENT = {"contacted", "interested", "replied", "not_a_fit", "do_not_contact", "lost", "nurture"}


def setting(text: str, key: str) -> str:
    m = re.search(rf"^{key}:[ \t]*(.*)$", text, re.M)
    return m.group(1).strip() if m else ""


def cap_for(day: date, warmup_start: date, ramp: str = "") -> int:
    """`ramp` is the owner's own dates, "YYYY-MM-DD=cap, ...". Empty: the default RAMP."""
    if ramp:
        steps = [part.split("=") for part in ramp.split(",")]
        dated = sorted((date.fromisoformat(start.strip()), int(cap)) for start, cap in steps)
        return next((cap for start, cap in reversed(dated) if day >= start), 0)
    days = (day - warmup_start).days
    return next((cap for start, cap in RAMP if days >= start), 0)


def dial_of(row: dict) -> int:
    m = re.search(r"\bdial:(\d)", row.get("notes") or "")
    return int(m.group(1)) if m else 4


def email_rank(email: str) -> int:
    """0 a person, 1 a shared inbox, 2 a hiring inbox."""
    local = re.sub(r"[^a-z]", "", email.split("@")[0].lower())
    return 2 if local in HIRING_INBOX else 1 if local in SHARED else 0


def reach_rank(row: dict) -> int:
    """How likely the email reaches someone who can say yes to a call.
    0 the decision maker's own address, 1 decision maker named but another inbox, 2 nobody named."""
    names = re.findall(r"[a-z]{3,}", (row.get("contact_name") or "").lower())
    if not names or not (row.get("contact_title") or "").strip():
        return 2
    if email_rank(row["contact_email"]):
        return 1  # marketing@ is not Mark's own address
    local, _, domain = row["contact_email"].lower().partition("@")
    # stockwell@stockwell.com.au is the company's inbox, not Mark Stockwell's.
    return 0 if any(n in local and not (n == local and n in domain) for n in names) else 1


def waiting(row: dict, today: date) -> bool:
    """A "wait_until:YYYY-MM-DD" in notes keeps a lead back, e.g. while the company is on a break."""
    m = re.search(r"\bwait_until:(\d{4}-\d\d-\d\d)", row.get("notes") or "")
    return bool(m) and today < date.fromisoformat(m.group(1))


MAX_AD_AGE = 30  # days: after that "saw you're hiring" is probably wrong


def stale(row: dict, today: date) -> bool:
    """The job ad (or other signal) is too old to write about. No signal date: the day it was found."""
    try:
        seen = date.fromisoformat((row.get("signal_date") or row.get("date_found") or "")[:10])
    except ValueError:
        return False
    return (today - seen).days > MAX_AD_AGE


def in_office_hours(country: str, utc_hour: int) -> bool:
    offset = UTC_OFFSET.get(country.strip().lower())
    return offset is not None and 8 <= (utc_hour + offset) % 24 < 17


def pick_order(row: dict, dial_level: int, utc_hour: int) -> tuple:
    found = row.get("date_found") or "0001-01-01"
    return (
        reach_rank(row),
        not in_office_hours(row.get("country", ""), utc_hour),
        max(dial_of(row), dial_level),
        email_rank(row["contact_email"]),
        -date.fromisoformat(found).toordinal(),
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    now = datetime.now(timezone.utc)
    parser.add_argument("--dir", default=str(DEFAULT_DIR))
    parser.add_argument("--today", default=now.date().isoformat(), help="YYYY-MM-DD, UTC")
    parser.add_argument("--hour", type=int, default=now.hour, help="current UTC hour")
    args = parser.parse_args()

    folder, today = Path(args.dir), date.fromisoformat(args.today)
    sending = (folder / "sending.md").read_text(encoding="utf-8")
    profile = (folder / "profile.md").read_text(encoding="utf-8")
    with (folder / "leads.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    countries = {c.strip().lower() for c in setting(sending, "send_countries").split(",") if c.strip()}
    dial_level = int(setting(profile, "dial_level") or 3)
    try:
        cap = cap_for(today, date.fromisoformat(setting(sending, "warmup_start")), setting(sending, "ramp"))
    except ValueError:
        print("warmup_start or ramp is missing or malformed in sending.md: cap 0.", file=sys.stderr)
        cap = 0
    if setting(sending, "status") != "on":
        print("Sending is off (status in sending.md): draft only, follow-ups too.")
        cap = 0

    sent_today = sum(
        r.get("last_contacted") == today.isoformat() and r.get("step") == "1"
        and r.get("origin") == "outbound" and r["status"] in COLD_SENT
        for r in rows
    )
    due = split_due(rows, today, read_max_step(folder))[0]
    slots = max(0, cap - sent_today)

    ready = [
        r for r in rows
        if r["status"] == "new" and r.get("score") in {"hot", "warm"} and r.get("contact_email")
        and r.get("email_source") and r.get("country", "").strip().lower() in countries
        and not waiting(r, today) and not stale(r, today)
    ]
    ready.sort(key=lambda r: pick_order(r, dial_level, args.hour))
    no_email = sum(r["status"] == "new" and not r.get("contact_email") for r in rows)

    print(f"Follow-ups due {len(due)}: send all, no daily cap")
    print(f"First emails: cap {cap} | sent today {sent_today} | slots left {slots}")
    old = sum(r["status"] == "new" and stale(r, today) for r in rows)
    print(f"Ready new leads {len(ready)} | need an email address {no_email} | skipped, signal over {MAX_AD_AGE} days {old}")
    for r in ready[:slots]:
        kind = ("person", "shared inbox", "hiring inbox")[email_rank(r["contact_email"])]
        tasks = "" if r.get("role_tasks") else " | no role_tasks: read signal_url first"
        reach = ("decision maker's own email", "decision maker named", "nobody named")[reach_rank(r)]
        print(f"  > {reach} | dial {dial_of(r)} | {kind} | {r['country']} | {r['company']} ({r['domain']}){tasks}")

    results = defaultdict(Counter)
    for r in rows:
        if r.get("origin") == "outbound" and (r.get("step") or "0") != "0":
            for key in ("all", r.get("variant") or "no variant"):
                results[key]["emailed"] += 1
                results[key]["yes"] += r["status"] in SAID_YES
                results[key]["other reply"] += r["status"] in {"replied", "not_a_fit", "do_not_contact", "nurture"}
                results[key]["call"] += r["status"] in {"call_booked", "won"} or bool(r.get("call_date"))
    print("Results so far (companies):")
    for key, c in sorted(results.items(), key=lambda kv: (kv[0] != "all", kv[0])):
        print(f"  {key}: emailed {c['emailed']}, yes {c['yes']}, other reply {c['other reply']}, call {c['call']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
