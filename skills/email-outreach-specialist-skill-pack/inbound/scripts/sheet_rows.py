"""New Google Forms responses from the form's linked Google Sheet, exported as CSV.

Usage (from the project root):
    python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/sheet_rows.py export.csv --after-row 41
    python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/sheet_rows.py export.b64 --after-row 41 --date-order dmy --tz Europe/London

The input is the response sheet downloaded through the Google Drive connector
(download_file_content, exportMimeType text/csv). Plain CSV or the base64 the
connector returns both work.

--after-row: the last data row already handled (sheet_last_row in
inbound/switch.md; 0 the first time). Row 1 of the data is the first response
under the header.

Prints a JSON array of new responses: provider "gsheet", row, response_id
("row-<n>"), submitted_at (ISO UTC, from the Timestamp column, empty if it
can't be read), fields ({question: answer}). Then, on stderr, "last_row: <n>":
write that to sheet_last_row once the leads are saved.

Google Forms writes the Timestamp in the sheet's locale: --date-order dmy (UK,
most of Europe) or mdy (US), and the sheet's time zone with --tz.
If the sheet has fewer rows than --after-row (rows were deleted), it warns and
returns every row: add_leads.py skips people already in the table.
"""

import argparse
import base64
import binascii
import csv
import io
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

try:
    from zoneinfo import ZoneInfo
except ImportError:  # Python < 3.9
    ZoneInfo = None

import _table as t

STAMP = re.compile(r"^\s*(\d{1,4})[/.-](\d{1,2})[/.-](\d{1,4})[ T]+(\d{1,2}):(\d{2})(?::(\d{2}))?\s*$")


def read_text(path: Path) -> str:
    raw = path.read_bytes().strip()
    if b"," not in raw[:2000] and b"\n" not in raw[:2000]:
        try:
            raw = base64.b64decode(raw, validate=False)
        except (binascii.Error, ValueError):
            pass
    return raw.decode("utf-8-sig", "replace")


def parse_stamp(s: str, order: str, tz):
    iso = t.parse_time(s)
    if iso:
        return iso
    m = STAMP.match(s or "")
    if not m:
        return None
    a, b, c, hh, mm, ss = m.groups()
    if len(a) == 4:
        y, mo, d = int(a), int(b), int(c)
    elif order == "mdy":
        mo, d, y = int(a), int(b), int(c)
    else:
        d, mo, y = int(a), int(b), int(c)
    if y < 100:
        y += 2000
    try:
        local = datetime(y, mo, d, int(hh), int(mm), int(ss or 0), tzinfo=tz)
    except ValueError:
        return None
    return local.astimezone(timezone.utc)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("file", help="the exported sheet: CSV or base64 of it")
    parser.add_argument("--after-row", type=int, default=0)
    parser.add_argument("--date-order", choices=["dmy", "mdy"], default="dmy")
    parser.add_argument("--tz", default="UTC", help="the sheet's time zone, e.g. Europe/London")
    args = parser.parse_args()

    tz = timezone.utc
    if args.tz != "UTC":
        if ZoneInfo is None:
            print("! Python 3.9+ needed for --tz; using UTC", file=sys.stderr)
        else:
            try:
                tz = ZoneInfo(args.tz)
            except Exception:
                print(f"! unknown time zone {args.tz}; using UTC", file=sys.stderr)

    rows = list(csv.reader(io.StringIO(read_text(Path(args.file)))))
    if not rows:
        print("[]")
        print("last_row: 0", file=sys.stderr)
        return 0
    header = [h.strip() or f"column {i + 1}" for i, h in enumerate(rows[0])]
    data = [r for r in rows[1:] if any(c.strip() for c in r)]
    stamp_col = next((i for i, h in enumerate(header) if h.lower() in ("timestamp", "horodateur", "marca temporal", "zeitstempel", "dấu thời gian")), 0)

    start = args.after_row
    if len(data) < start:
        print(f"! the sheet has {len(data)} rows but sheet_last_row is {start}: rows were deleted. Returning all rows.", file=sys.stderr)
        start = 0

    out = []
    for n, r in enumerate(data[start:], start=start + 1):
        fields = {header[i]: r[i].strip() for i in range(min(len(header), len(r))) if r[i].strip() and i != stamp_col}
        when = parse_stamp(r[stamp_col] if stamp_col < len(r) else "", args.date_order, tz)
        out.append({
            "provider": "gsheet",
            "row": n,
            "response_id": f"row-{n}",
            "submitted_at": t.iso(when) if when else "",
            "fields": fields,
        })
    print(json.dumps(out, ensure_ascii=False, indent=2))
    print(f"last_row: {len(data)}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
