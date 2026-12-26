# WhatsApp (Twilio)

WhatsApp leads come through a Twilio WhatsApp sender. Twilio keeps every message, so the skill can read new ones on each run with no webhook or server.

## What the business needs (setup)
1. A Twilio account and a WhatsApp sender on the business number (Twilio console > Messaging > Senders > WhatsApp senders). This needs a Meta Business account and Meta's approval. It takes days, not minutes. Start it early.
   The number can't be in use on the regular WhatsApp or WhatsApp Business app at the same time.
2. One approved message template for follow-ups outside the 24-hour window (Twilio console > Content Template Builder), for example:
   "Hi {{1}}, just checking in on your message to <business>. Still keen to <their goal>? Reply here and we'll pick it up."
   Its Content SID (`HX...`) goes in `whatsapp_followup_template`. The variables are `{"1": "<first name>"}` plus any others it has.
3. The Account SID (`AC...`) goes in `twilio_account_sid` (not secret). The sender goes in `whatsapp_from` as `whatsapp:+<number>`.
4. The auth: Twilio uses the Account SID as username and the Auth Token (or an API key secret) as password. In a cloud session, save it as a network secret for `api.twilio.com` with type username and password (basic). Elsewhere, set env `TWILIO_ACCOUNT_SID` and `TWILIO_AUTH_TOKEN`. Never in the repo.

Costs: Twilio and Meta charge per message or conversation. Tell the business up front.

## Catch
```
python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/whatsapp.py inbox --sid <AC...> --to <whatsapp:+...> --since <ISO time> --include-outbound
```
Prints a JSON array of messages: `direction` (`inbound` from leads, `outbound` from the business number), `from`, `to` (as `whatsapp:+...`), `profile_name` when Twilio has it, `body`, `sent_at` (ISO, UTC), `media` (count), `sid`.
Outbound messages the skill didn't send (not in `inbound/sent-log.csv`) are the owner's: use them like owner replies in Gmail (`channels/gmail.md`, Catch step 4) to clear pending drafts and to leave `escalated`.
Group messages by sender: several messages in a row are one turn. For each sender:
- Phone is the number without `whatsapp:`. Add or match with `add_leads.py` (`channel: whatsapp`, `phone`, `source_ref: whatsapp:+...`, `received: <last sent_at>`).
- `add_leads.py` sets `wa_last_inbound` for new and known people. For known people also set `last_inbound` with `update_lead.py`. `wa_last_inbound` is what opens the 24-hour window.
- Media (photos, voice notes, files): the script can't read them. Say "sent a <n> media message(s)" in `message`, and if the text alone isn't enough to answer, escalate.

## Send
Inside the 24-hour window (`wa_last_inbound` less than 24 hours ago):
```
python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/whatsapp.py send --sid <AC...> --from <whatsapp:+...> --to <whatsapp:+...> --body "<text>"
```
Outside it, only the template:
```
python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/whatsapp.py send --sid <AC...> --from <whatsapp:+...> --to <whatsapp:+...> --template <HX...> --vars '{"1":"Sam"}'
```
It prints the message SID and status, or the error. Errors that matter:
- 63016: outside the window. Use the template.
- 21610 or a STOP reply: the person opted out. Set `do_not_contact`.
- 20003 (auth): stop WhatsApp for this run and report it.

WhatsApp style: shorter than email. 1 to 4 short lines. No subject, no signature block; the first message can end with "- <Signs messages as>". Links are fine, one per message.

`reply_mode: draft`: write the message to `inbound/drafts/YYYY-MM-DD-<name>-whatsapp.md` with the number and the exact text, set the row's `draft`, and list it in the report. The owner sends it from Twilio (the next run sees it with `--include-outbound`) or says "send it".
