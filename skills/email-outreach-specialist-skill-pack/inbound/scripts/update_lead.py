"""Change one lead's row in the inbound table, and log a sent message.

Usage (from the project root):
    python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/update_lead.py --lead sam@acme.com --set status=replied step=0 last_outbound=now --log "reply: answered timeline, asked budget"
    python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/update_lead.py --lead +447700900123 --set status=link_sent path=buy package="Starter site" link_sent_date=now --log "payment link: Starter site"
    python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/update_lead.py --lead sam@acme.com --set "draft=2027-01-12 reply -> link_sent"
    python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/update_lead.py --lead sam@acme.com --set status=link_sent draft= last_outbound=2027-01-12T10:40Z

--lead: the lead's email or phone. --set: field=value pairs; "now" means the
current UTC time; "field=" empties it. --note: appended to notes with today's date. --log "kind:
summary": one line in inbound/sent-log.csv (channel and recipient from the row).
Status, score, intent and path values are checked.
"""

import argparse
import csv
import sys
from datetime import date
from pathlib import Path

import _table as t

CHECKS = {"status": t.STATUSES, "score": t.SCORES, "intent": t.INTENTS, "path": t.PATHS, "channel": t.CHANNELS}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--lead", required=True, help="email or phone")
    parser.add_argument("--set", nargs="*", default=[], metavar="FIELD=VALUE")
    parser.add_argument("--note", default="")
    parser.add_argument("--log", default="", help='"kind: summary" of a message just sent')
    parser.add_argument("--csv", default="inbound/leads.csv")
    parser.add_argument("--log-csv", default="inbound/sent-log.csv")
    args = parser.parse_args()

    csv_path = Path(args.csv)
    if not csv_path.exists():
        print(f"No table at {csv_path}. Run setup first.", file=sys.stderr)
        return 1
    fields, rows = t.load(csv_path)

    key = args.lead.strip()
    hits = t.find(rows, key if "@" in key else "", "" if "@" in key else key)
    if not hits:
        print(f"No lead matches {key}.", file=sys.stderr)
        return 1
    if len(hits) > 1:
        print(f"{len(hits)} rows match {key}: merge them first.", file=sys.stderr)
        for r in hits:
            print("  " + t.who(r), file=sys.stderr)
        return 1
    r = hits[0]

    now = t.iso(t.now_utc())
    changes = []
    for pair in args.set:
        if "=" not in pair:
            print(f"--set needs field=value, got {pair!r}", file=sys.stderr)
            return 1
        k, v = pair.split("=", 1)
        k = k.strip()
        if k not in fields:
            print(f"Unknown field {k!r}. Fields: {', '.join(fields)}", file=sys.stderr)
            return 1
        if v == "now":
            v = now
        if k in CHECKS and v not in CHECKS[k]:
            print(f"{k} must be one of: {', '.join(sorted(x for x in CHECKS[k] if x))}", file=sys.stderr)
            return 1
        changes.append(f"{k}: {r.get(k, '')!r} -> {v!r}")
        r[k] = v
    if args.note:
        note = f"{date.today().isoformat()} {args.note.strip()}"
        r["notes"] = f"{r['notes']}; {note}" if r.get("notes") else note
        changes.append(f"notes += {note!r}")

    t.save(csv_path, fields, rows)

    if args.log:
        log_path = Path(args.log_csv)
        new_file = not log_path.exists()
        kind, _, summary = args.log.partition(":")
        to = r.get("phone") if r.get("channel") == "whatsapp" and r.get("phone") else (r.get("email") or r.get("phone"))
        with log_path.open("a", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            if new_file:
                w.writerow(t.LOG_HEADER)
            w.writerow([now, r.get("channel", ""), t.safe_cell("to", to), t.safe_cell("lead", r.get("name", "")), t.safe_cell("summary", kind.strip()), t.safe_cell("summary", summary.strip())])
        changes.append(f"logged {kind.strip()!r}")

    print(f"Updated {t.who(r)}")
    for c in changes:
        print("  " + c)
    return 0


if __name__ == "__main__":
    sys.exit(main())
