"""Read and send WhatsApp messages through Twilio.

Usage (from the project root):
    python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/whatsapp.py inbox --sid AC... --to whatsapp:+447700900000 --since 2027-01-12T08:00Z
    python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/whatsapp.py send --sid AC... --from whatsapp:+447700900000 --to whatsapp:+447700900123 --body "Hi Sam, ..."
    python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/whatsapp.py send --sid AC... --from whatsapp:+447700900000 --to whatsapp:+447700900123 --template HX... --vars '{"1":"Sam"}'

inbox: inbound messages to the business number since --since, as a JSON array
(direction, from, to, profile_name, body, sent_at ISO UTC, media, sid), oldest
first. --include-outbound adds messages sent from the business number (the
owner's own replies from Twilio, drafts the owner sent), direction "outbound".
send: free text (only inside the 24-hour window) or an approved template
(Content SID). Prints the message SID and status, or the Twilio error code.

Auth: env TWILIO_AUTH_TOKEN (with --sid, or env TWILIO_API_KEY + TWILIO_API_SECRET)
sent as basic auth. Otherwise none is sent, and a cloud session's network proxy
adds the network secret saved for api.twilio.com.
--raw FILE (inbox only): parse a saved Messages API response instead of calling Twilio.
"""

import argparse
import base64
import json
import os
import sys
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.parse import quote, urlencode

import _http
import _table as t

API = "https://api.twilio.com"
HINTS = {
    63016: "outside the 24-hour window: use the approved template",
    21610: "the person opted out (STOP): set do_not_contact",
    63024: "invalid recipient: check the number",
    20003: "authentication failed: check the Twilio credential",
    21211: "invalid 'To' number",
    63007: "the 'From' WhatsApp sender is not set up on this account",
}


def auth(sid: str):
    key, secret = os.environ.get("TWILIO_API_KEY", ""), os.environ.get("TWILIO_API_SECRET", "")
    token = os.environ.get("TWILIO_AUTH_TOKEN", "")
    user, pwd = (key, secret) if key and secret else (sid, token) if token else ("", "")
    if not user:
        return {}
    return {"Authorization": "Basic " + base64.b64encode(f"{user}:{pwd}".encode()).decode()}


def wa(number: str) -> str:
    number = number.strip()
    return number if number.startswith("whatsapp:") else f"whatsapp:{number}"


def parse_messages(pages, since, include_outbound=False):
    out, seen = [], set()
    for page in pages:
        for m in page.get("messages") or []:
            inbound = m.get("direction") == "inbound"
            if (not inbound and not include_outbound) or m.get("sid") in seen:
                continue
            seen.add(m.get("sid"))
            try:
                when = parsedate_to_datetime(m.get("date_sent") or m.get("date_created"))
            except (TypeError, ValueError):
                continue
            if when < since:
                continue
            out.append({
                "direction": "inbound" if inbound else "outbound",
                "from": m.get("from"),
                "to": m.get("to"),
                "profile_name": m.get("profile_name") or "",
                "body": m.get("body") or "",
                "sent_at": t.iso(when),
                "media": int(m.get("num_media") or 0),
                "sid": m.get("sid"),
            })
    out.sort(key=lambda x: x["sent_at"])
    return out


def inbox(args) -> int:
    since = t.parse_time(args.since)
    if not since:
        print(f"--since is not an ISO time: {args.since}", file=sys.stderr)
        return 1
    if args.raw:
        pages = [json.loads(Path(args.raw).read_text(encoding="utf-8"))]
    else:
        pages = []
        filters = [{"To": wa(args.to)}] + ([{"From": wa(args.to)}] if args.include_outbound else [])
        for f in filters:
            q = urlencode({**f, "DateSent>": since.strftime("%Y-%m-%d"), "PageSize": 100})
            url, n = f"{API}/2010-04-01/Accounts/{args.sid}/Messages.json?{q}", 0
            while url and n < 20:
                page = _http.request("GET", url, auth(args.sid))
                pages.append(page)
                n += 1
                nxt = page.get("next_page_uri")
                url = f"{API}{nxt}" if nxt else None
    print(json.dumps(parse_messages(pages, since, args.include_outbound), ensure_ascii=False, indent=2))
    return 0


def send(args) -> int:
    if bool(args.body) == bool(args.template):
        print("Give either --body (inside the 24-hour window) or --template (a Content SID).", file=sys.stderr)
        return 1
    form = {"From": wa(args.sender), "To": wa(args.to)}
    if args.template:
        form["ContentSid"] = args.template
        if args.vars:
            json.loads(args.vars)  # fail early on bad JSON
            form["ContentVariables"] = args.vars
    else:
        form["Body"] = args.body
    url = f"{API}/2010-04-01/Accounts/{quote(args.sid)}/Messages.json"
    msg = _http.request("POST", url, auth(args.sid), form=form)
    print(json.dumps({"sid": msg.get("sid"), "status": msg.get("status"), "to": msg.get("to")}))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("inbox")
    p.add_argument("--sid", default=os.environ.get("TWILIO_ACCOUNT_SID", ""))
    p.add_argument("--to", required=True, help="the business WhatsApp number")
    p.add_argument("--since", required=True)
    p.add_argument("--raw")
    p.add_argument("--include-outbound", action="store_true", help="also list messages sent from the business number")
    p = sub.add_parser("send")
    p.add_argument("--sid", default=os.environ.get("TWILIO_ACCOUNT_SID", ""))
    p.add_argument("--from", dest="sender", required=True, help="the business WhatsApp number")
    p.add_argument("--to", required=True)
    p.add_argument("--body", default="")
    p.add_argument("--template", default="", help="approved Content SID (HX...)")
    p.add_argument("--vars", default="", help='template variables as JSON, e.g. {"1":"Sam"}')
    args = parser.parse_args()

    if not args.sid and not getattr(args, "raw", None):
        print("Missing the Twilio Account SID: pass --sid or set TWILIO_ACCOUNT_SID.", file=sys.stderr)
        return 1
    try:
        return inbox(args) if args.cmd == "inbox" else send(args)
    except _http.ApiError as e:
        code = e.data.get("code")
        hint = HINTS.get(code, "")
        print(f"! Twilio error {code or e.status}: {e.data.get('message') or e.body[:300]}" + (f" ({hint})" if hint else ""), file=sys.stderr)
        return 2
    except (OSError, ValueError) as e:
        print(f"! {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
