"""List what needs doing now in the inbound table: new leads, replies, follow-ups, WhatsApp windows, calls, escalations.

Usage (from the project root):
    python .claude/skills/inbound-leads/scripts/due.py
    python .claude/skills/inbound-leads/scripts/due.py --now 2027-01-15T10:00Z --csv path/to/leads.csv

New: status "new" with no drafted reply, oldest first, with age (over 60
minutes is late). Wrote back: open leads whose last_inbound is after our
last_outbound. Follow-ups for replied, time_asked and link_sent: step 1 after
1 day, step 2 after 3 days, step 3 after 7 days, close as lost 7 days after step 3.
WhatsApp: open leads on WhatsApp with hours left in their 24-hour window.
"""

import argparse
import sys
from datetime import timedelta
from pathlib import Path

import _table as t

GAP_DAYS = {0: 1, 1: 3, 2: 7}
CLOSE_AFTER_DAYS = 7
FOLLOW = {"replied", "time_asked", "link_sent"}


def age(delta: timedelta) -> str:
    mins = int(delta.total_seconds() // 60)
    if mins < 60:
        return f"{mins}m"
    if mins < 48 * 60:
        return f"{mins // 60}h{mins % 60:02d}m"
    return f"{mins // 1440}d"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--csv", default="inbound/leads.csv")
    parser.add_argument("--now", default="", help="ISO time, default now (UTC)")
    args = parser.parse_args()
    now = t.parse_time(args.now) or t.now_utc()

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

        if status == "call_booked":
            start = t.parse_time(r.get("call_date", ""))
            if start and now - timedelta(hours=1) <= start <= now + timedelta(days=2):
                calls.append((start, t.who(r)))
            if inbound and outbound and inbound > outbound:
                wrote.append((inbound, status, score, t.who(r)))
            continue

        if r.get("channel") == "whatsapp" and inbound:
            left = inbound + timedelta(hours=24) - now
            if left.total_seconds() > 0:
                windows.append((left, status, t.who(r)))

        if status == "new":
            if "reply drafted" in r.get("notes", ""):
                drafts.append((score, t.who(r)))
            else:
                new.append((inbound or now, score, t.who(r)))
            continue
        if status == "escalated":
            esc.append((inbound or now, t.who(r), r.get("notes", "")[-120:]))
            continue
        if inbound and (not outbound or inbound > outbound):
            wrote.append((inbound, status, score, t.who(r)))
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
            days = (now - outbound).total_seconds() / 86400
            if step >= 3:
                if days >= CLOSE_AFTER_DAYS:
                    closing.append(t.who(r))
            elif days >= GAP_DAYS[step]:
                due.append((step + 1, int(days), status, t.who(r)))

    late = sum(1 for when, _, _ in new if now - when > timedelta(minutes=60))
    print(
        f"New {len(new)} ({late} over 1h) | wrote back {len(wrote)} | follow-ups due {len(due)} | to close {len(closing)} | "
        f"calls soon {len(calls)} | escalated {len(esc)} | drafts waiting {len(drafts)}"
    )
    for when, score, w in sorted(new):
        print(f"  NEW [{score}] waiting {age(now - when)} | {w}")
    for when, status, score, w in sorted(wrote):
        print(f"  WROTE BACK [{status}, {score}] {age(now - when)} ago | {w}")
    for step, days, status, w in sorted(due):
        print(f"  FOLLOW-UP step {step} | {days}d since our last | {status} | {w}")
    for w in closing:
        print(f"  CLOSE as lost (no reply after step 3) | {w}")
    for left, status, w in sorted(windows):
        print(f"  WHATSAPP window {age(left)} left [{status}] | {w}")
    for start, w in sorted(calls):
        print(f"  CALL {t.iso(start)} | {w}: prep note")
    for when, w, notes in sorted(esc):
        flag = " (over 1 day)" if now - when > timedelta(days=1) else ""
        print(f"  ESCALATED {age(now - when)}{flag} | {w} | {notes}")
    for score, w in drafts:
        print(f"  DRAFT waiting for the owner [{score}] | {w}")
    for p in problems:
        print(f"  ! {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
