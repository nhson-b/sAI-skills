"""List what needs doing now in the inbound table: new leads, replies, follow-ups, WhatsApp windows, calls, escalations, drafts.

Usage (from the project root):
    python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/due.py --tz Europe/London
    python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/due.py --tz Europe/London --weekend sat,sun --now 2027-01-15T10:00Z --csv path/to/leads.csv

New: status "new" with no pending draft, oldest first, with age (over 60
minutes is late). Wrote back: open or booked leads whose last_inbound is after
our last_outbound; escalated ones are marked "no reply: add to the owner alert".
Drafts: rows with a pending draft (check whether the owner sent it).
Follow-ups for replied, time_asked and link_sent: step 1 after 1 business day,
step 2 after 3, step 3 after 7, close as lost 7 business days after step 3.
WhatsApp: rows with hours left in the 24-hour window (wa_last_inbound).
Escalations: age in business time, flagged after 1 business day.
Business time leaves out whole weekend days in the business's time zone:
pass --tz and --weekend from inbound/profile.md.
"""

import argparse
import sys
from datetime import datetime, time, timedelta, timezone
from pathlib import Path

try:
    from zoneinfo import ZoneInfo
except ImportError:  # Python < 3.9
    ZoneInfo = None

import _table as t

GAP_DAYS = {0: 1, 1: 3, 2: 7}
CLOSE_AFTER_DAYS = 7
FOLLOW = {"replied", "time_asked", "link_sent"}
DAYS = {"mon": 0, "tue": 1, "wed": 2, "thu": 3, "fri": 4, "sat": 5, "sun": 6}


def age(delta: timedelta) -> str:
    mins = int(delta.total_seconds() // 60)
    if mins < 60:
        return f"{mins}m"
    if mins < 48 * 60:
        return f"{mins // 60}h{mins % 60:02d}m"
    return f"{mins // 1440}d"


def business_time(start, end, tz, weekend) -> timedelta:
    """Time between start and end, leaving out whole weekend days in the business's time zone."""
    if end <= start:
        return timedelta(0)
    total = timedelta(0)
    a, b = start.astimezone(tz), end.astimezone(tz)
    day = a.date()
    while day <= b.date():
        lo = datetime.combine(day, time.min, tzinfo=tz)
        hi = lo + timedelta(days=1)
        if day.weekday() not in weekend:
            total += min(hi, b) - max(lo, a)
        day += timedelta(days=1)
    return total


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--csv", default="inbound/leads.csv")
    parser.add_argument("--now", default="", help="ISO time, default now (UTC)")
    parser.add_argument("--tz", default="UTC", help="the business's time zone, e.g. Europe/London")
    parser.add_argument("--weekend", default="sat,sun", help="days off, e.g. sat,sun or fri,sat; 'none' for 7 days a week")
    args = parser.parse_args()
    now = t.parse_time(args.now) or t.now_utc()
    tz = timezone.utc
    if args.tz != "UTC":
        if ZoneInfo is None:
            print("! Python 3.9+ needed for --tz; using UTC", file=sys.stderr)
        else:
            try:
                tz = ZoneInfo(args.tz)
            except Exception:
                print(f"! unknown time zone {args.tz}; using UTC", file=sys.stderr)
    weekend = set() if args.weekend.strip().lower() == "none" else {
        DAYS[d.strip()[:3].lower()] for d in args.weekend.split(",") if d.strip()[:3].lower() in DAYS
    }

    csv_path = Path(args.csv)
    if not csv_path.exists():
        print(f"No table at {csv_path}. Run setup first.")
        return 1
    _, rows = t.load(csv_path)

    new, drafts, wrote, due, closing, windows, calls, esc, problems = ([] for _ in range(9))
    for r in rows:
        status = r.get("status", "")
        if status not in t.OPEN and status != "call_booked":
            continue
        inbound = t.parse_time(r.get("last_inbound", "")) or t.parse_time(r.get("date_caught", ""))
        outbound = t.parse_time(r.get("last_outbound", ""))
        score = r.get("score") or "unscored"
        draft = (r.get("draft") or "").lstrip("'").strip()

        wa_in = t.parse_time(r.get("wa_last_inbound", ""))
        if wa_in is None and r.get("channel") == "whatsapp":
            wa_in = inbound
        if wa_in and status in t.OPEN:
            left = wa_in + timedelta(hours=24) - now
            if left.total_seconds() > 0:
                windows.append((left, status, t.who(r)))

        if draft:
            drafts.append((score, status, draft, t.who(r)))
            continue

        wrote_back = bool(inbound and outbound and inbound > outbound) or (status != "new" and inbound and not outbound)

        if status == "call_booked":
            start = t.parse_time(r.get("call_date", ""))
            if start and now - timedelta(hours=1) <= start <= now + timedelta(days=2):
                calls.append((start, t.who(r)))
            if wrote_back:
                wrote.append((inbound, status, score, t.who(r), ""))
            continue
        if status == "new":
            new.append((inbound or now, score, t.who(r)))
            continue
        if status == "escalated":
            # Age counts from the holding reply (our last message), not from later messages.
            esc.append((outbound or inbound or now, t.who(r), r.get("notes", "")[-120:]))
            if wrote_back:
                wrote.append((inbound, status, score, t.who(r), " | no reply from the skill: add to the owner alert"))
            continue
        if wrote_back:
            wrote.append((inbound, status, score, t.who(r), ""))
            continue
        if status in FOLLOW:
            if not outbound:
                problems.append(f"{t.who(r)}: no last_outbound")
                continue
            try:
                step = int(r.get("step") or 0)
            except ValueError:
                problems.append(f"{t.who(r)}: step is not a number")
                continue
            days = business_time(outbound, now, tz, weekend).total_seconds() / 86400
            if step >= 3:
                if days >= CLOSE_AFTER_DAYS:
                    closing.append(t.who(r))
            elif days >= GAP_DAYS[step]:
                due.append((step + 1, int(days), status, t.who(r)))

    late = sum(1 for when, _, _ in new if now - when > timedelta(minutes=60))
    print(
        f"New {len(new)} ({late} over 1h) | wrote back {len(wrote)} | drafts pending {len(drafts)} | follow-ups due {len(due)} | "
        f"to close {len(closing)} | calls soon {len(calls)} | escalated {len(esc)}"
    )
    for when, score, w in sorted(new):
        print(f"  NEW [{score}] waiting {age(now - when)} | {w}")
    for when, status, score, w, extra in sorted(wrote, key=lambda x: x[0]):
        print(f"  WROTE BACK [{status}, {score}] {age(now - when)} ago | {w}{extra}")
    for score, status, draft, w in drafts:
        print(f"  DRAFT pending [{status}, {score}] {draft} | {w}: check whether it was sent")
    for step, days, status, w in sorted(due):
        print(f"  FOLLOW-UP step {step} | {days} business day(s) since our last | {status} | {w}")
    for w in closing:
        print(f"  CLOSE as lost (no reply after step 3) | {w}")
    for left, status, w in sorted(windows):
        print(f"  WHATSAPP window {age(left)} left [{status}] | {w}")
    for start, w in sorted(calls):
        print(f"  CALL {t.iso(start)} | {w}: prep note")
    for when, w, notes in sorted(esc, key=lambda x: x[0]):
        waited = business_time(when, now, tz, weekend)
        flag = " (over 1 business day)" if waited > timedelta(days=1) else ""
        print(f"  ESCALATED {age(waited)} in business time{flag} | {w} | {notes}")
    for p in problems:
        print(f"  ! {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
