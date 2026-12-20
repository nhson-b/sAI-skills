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

- Each step stands alone, adds one new thing, never repeats a point. Never "just checking in" or "bumping this".
- Send as a reply in the same thread, same subject.
- Best send time: Tuesday to Thursday, mid-morning or early afternoon in the lead's time zone.

## 1. Check replies first
Search the sending mailbox for replies from every `contacted` lead's `contact_email` since `last_contacted`. Also use any replies the user pasted.
Classify each and act:

| Reply | Action |
|---|---|
| Positive, or asks for info | If `leads-onboarding` is installed: `interested` (see below). Otherwise `replied`, and draft an answer as a Gmail draft, top of the report. Goal: the first call. |
| Objection or "not now" | `replied`. Draft a short, respectful answer. Note any "check back" date in `notes`. |
| Referral to someone else | `replied`. Draft a thank-you, add the new person as a lead if their email is public. |
| Clear no | `not_a_fit`. No answer needed. |
| Unsubscribe or "stop" | `do_not_contact`. Never email again. |
| Out of office | Don't stop. Note the return date in `notes`, wait until then. |

- Never send a reply to a prospect on your own. Drafts only (or mark them `interested` for `leads-onboarding`, which follows its own reply rules).

### Hand over to leads-onboarding
If `.claude/skills/leads-onboarding/` exists and `leads/profile.md` is set up, a positive reply or information request is handed over in the same row of `outbound/leads.csv`, no copy:
1. `status` = `interested`, `thread` = the Gmail thread id, and add one line of what they said to `notes`.
2. That's all. From here `leads-onboarding` owns the row: it replies, asks for their time and books the call. This skill never emails an `interested`, `time_asked` or `call_booked` lead.
3. In the report: "interested, handed over" with the name.
- Ask when they're free for a 30-minute or 1-hour call. Don't offer times or booking links.
- On a booked call: `call_booked`.

## 2. Find who is due
```
python .claude/skills/email-outbound/scripts/due_followups.py
```
Lists `contacted` leads whose next step is due today.

## 3. Draft
Write each due step from the campaign's `sequence.md`, personalized per lead. Append to `outbound/campaigns/<campaign>/followups-YYYY-MM-DD.md`.

## 4. Send
If `outbound/sending.md` allows, send due follow-ups first, inside today's cap.
After each send: `step` = the step sent, `last_contacted` = today, `Sent: <date time UTC>` under the draft.
After step 5 with no reply: `status` = `lost`. No more contact.

## 5. Report
Replies first (who, what they want, draft ready), then follow-ups sent, then anything that needs the user.
