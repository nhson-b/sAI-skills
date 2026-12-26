# Follow-ups

Goal: the right follow-up at the right time to every contacted lead, and stop the moment they reply.

## Cadence

| Step | Day | Angle |
|---|---|---|
| 1 | 0 | First email (`first-emails.md`) |
| 2 | 3 | A different angle and one new piece of value |
| 3 | 7 | Proof from a similar company. No proof yet: a one-line question about their setup |
| 4 | 14 | A useful insight or resource, worth reading even without replying |
| 5 | 21+ | Breakup: short, numbered options (1. not now, 2. someone else, 3. let's talk) |

- **How many steps**: `max_step` in `data/leads/sending.md` (default 5). This limit per company is the only one on follow-ups: there is no daily cap on them. At 2, a company gets the first email and one follow-up, which bring most of the replies (`cold-email/references/benchmarks.md`). The last step always carries the short numbered options.
- Each step stands alone, adds one new thing, never repeats a point. Never "just checking in" or "bumping this".
- Send as a reply in the same thread, same subject.
- Best send time: Tuesday to Thursday, mid-morning or early afternoon in the lead's time zone.

## 1. Check replies first
More on classifying replies: `cold-email/references/reply-handling.md` (but never offer times or booking links: interested leads go to `interested-leads.md`).
Search the sending mailbox for replies from every `contacted` lead's `contact_email` since `last_contacted`. Also use any replies the user pasted.
Classify each and act:

| Reply | Action |
|---|---|
| Positive, or asks for info | `interested`, `thread` = the Gmail thread id, one line of what they said in `notes`. The interested-leads stage takes it from here (`interested-leads.md`). |
| Objection or "not now" | `replied`. Short, respectful answer to what they said. Note any "check back" date in `notes`. |
| Referral to someone else | `replied`. Thank them, add the new person as a lead if their email is public. |
| Asks about price | `interested`. The interested-leads stage answers it (`interested-leads.md`). |
| Clear no | `not_a_fit`. No answer needed. |
| Unsubscribe or "stop" | `do_not_contact`. Never email again. |
| Out of office | Don't stop. Note the return date in `notes`, wait until then. |
| Automatic reply ("we have received your enquiry", ticket number) | Not a reply. Don't stop, don't answer, don't add it as an inbound lead. It may arrive in a new thread: check the subject for "Automatic reply" or "Auto". If it names a person or a better address, note it. |
| Bounce (mailer-daemon) | `lost`, `notes` += "bounced <date>". Counts for the stop rule in `sending-rules.md`. |

- Objections, referrals and "not now" follow `other_replies` in the profile. `send`: send the answer in this run, in their thread. `draft` or missing: draft it for the user.
- Sent answers: 40 to 90 words, plain text. Answer the point once, honestly, with one easy next step. No arguing, no pressure, no second try after a no. Set `thread` to the thread id and `last_contacted` to today.
- Never answer the same message twice: check the thread for our own reply first.
- Always drafts: complaints, an angry tone, legal or data requests, anything unusual or unclear.
- Interested leads: same row, no copy. From `interested` on, the follow-up sequence never emails that lead; `interested-leads.md` and `booking.md` handle the reply, the nudges and the call.

## 2. Find who is due
```
python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/due_followups.py
```
Lists `contacted` leads whose next step is due today, up to `max_step`, and leads to close.

## 3. Draft
Write each due step from the campaign's `sequence.md`, personalized per lead. Append to `data/leads/campaigns/<campaign>/followups-YYYY-MM-DD.md`.

## 4. Send
If `data/leads/sending.md` allows, send every due follow-up today. The daily ramp doesn't apply to them; the switch, the stop rules and the gap between sends do.
After each send: `step` = the step sent, `last_contacted` = today, `Sent: <date time UTC>` under the draft.
No reply 14 days after the last step (the script lists them): `status` = `lost`. No more contact. Until then they stay `contacted`, so a late reply is still caught.

## 5. Report
Replies first (who, what they want, draft ready), then follow-ups sent, then anything that needs the user.
