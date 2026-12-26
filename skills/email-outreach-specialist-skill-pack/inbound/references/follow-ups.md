# Follow-ups

Goal: a lead who goes quiet gets three short nudges, then the row closes. They reached out first, so a nudge is a service, not spam. Still keep it light.

`due.py` lists what's due. The gaps count business days from our last message (`last_outbound`), so weekends don't count:

| Step | After | Angle |
|---|---|---|
| 1 | 1 business day | Short nudge on the open question or next step. "Did you get a chance to look at <thing>?" |
| 2 | 3 business days | Help them decide: answer what they're most likely unsure about (from the FAQ), or restate the one thing they wanted. |
| 3 | 7 business days | Close the loop: "Should I close this for now? Happy to pick it up whenever suits." |

After step 3 with no answer for 7 more business days: `status: lost`, `notes: no reply`.

## Per status
- `replied`: nudge on the question you asked or the answer you gave.
- `time_asked`: first check the calendar for a booking (`close.md`). Not booked: re-send the booking link, or ask again for their times.
- `link_sent`: first check for a payment. Not paid: step 1 asks if they had any questions about <package>; step 2 says what happens once they start; step 3 closes the loop. Never discount to push it.
- `escalated`: no follow-ups from the skill. List open escalations older than 1 business day in the report.
- `new` (no reply sent, e.g. drafts waiting): no follow-up. The first reply comes first.

## Channel
- Email: reply in the same thread.
- WhatsApp: inside the 24-hour window, free text. Outside it, the template from `whatsapp_followup_template` only. No template: switch to email if the row has one, else skip the WhatsApp follow-up and leave the step where it is.

## Update
```
python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/update_lead.py --lead <email or phone> --set step=<n> last_outbound=now --log "follow-up <n>"
```
Drafted, not sent: set `draft` instead (`respond.md` section 4) and leave `step` until it's sent.
Any message from them stops the follow-ups and sets `step=0` (`respond.md` section 5).
