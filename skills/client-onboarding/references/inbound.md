# Inbound

Goal: every new inquiry gets a fast, specific reply, a fair score, and a clear next step. Nobody falls through.

## 1. Find new inquiries
- Search the inbox with `inbox_query` from `clients/profile.md`, since the last run. Also take any inquiries the user pasted.
- Skip anything already in `clients/inbound.csv` (same email and same thread).
- Skip newsletters, vendors pitching the business, job applicants, and existing clients. Existing clients: list them in the report instead.
- Save new ones with `scripts/add_inbound.py` (see Save).

## 2. Qualify
Score each from what they wrote, their website, and the fit rules in the profile:
- `hot`: wants a service you sell, fits the rules, has a timeline or budget, ready to talk.
- `warm`: fits, but vague on need, budget or timing.
- `cold`: weak fit (wrong service, too small, far outside budget) but a real person.
- `spam`: bots, SEO and link-building pitches, obvious scams. Mark `spam`, no reply.

One line in `notes` on why. If something key is missing (service, timeline, budget, company), that's what the reply asks.

## 3. Reply
Within business hours, aim for under an hour from arrival.

| Score | Reply |
|---|---|
| hot | Thank them for something specific they wrote. Confirm you can help with it. Offer the booking link (or two times). Ask one question to prep the call. |
| warm | Specific thanks. Ask the 2 or 3 questions that decide fit (need, timeline, budget range). Mention the booking link as an option. |
| cold | Honest and kind: what you do and don't do, a pointer elsewhere if you know one. Leave the door open. Draft only. |

Every reply:
- Short: 60 to 120 words. Plain text. Their name, your first name. The Voice in the profile.
- Only facts in the profile. No prices unless the profile lists them as public. No promises on dates.
- Reply in the same thread.
- `reply_mode: send`: send hot and warm first replies and follow-ups. Always a draft for: cold, pricing questions beyond the profile, complaints, legal, refunds, anything unusual.
- `reply_mode: draft`: save every reply as a draft, top of the report.

Where drafts go: a Gmail draft in the inquiry inbox (its connector) if connected, else `clients/drafts/YYYY-MM-DD-<name>.md`.
- Drafted, not sent: `status` = `drafted`.
- Sent (by you, or by the user: check the inbox's Sent mail, or the user says so): `status` = `replied`, `step` = `1`, `last_contacted` = the send date. Follow-up timing starts here.

## 4. Follow up
Find who's due:
```
python .claude/skills/client-onboarding/scripts/due.py
```
Inbound leads that went quiet:

| Step | Days after the last message | Angle |
|---|---|---|
| 2 | 1 | Short nudge with the booking link and one useful line |
| 3 | 3 | Answer the question they're most likely stuck on (price range, process, timing) |
| 4 | 7 | Close the loop: "Should I close this for now?" |

After step 4 with no answer: `status` = `lost`, `notes` = "no reply".
Any reply from them stops the follow-ups: read it, update the score, and answer (step 3 rules).

## 5. Book and hand off
- They book or agree a time: `status` = `call_booked`, the date in `call_date`. Put a prep note in the report: who, company, what they want, what we know, 3 questions to ask.
- Hot leads and booked calls go at the top of the report with the owner named in the profile.
- After the call, the user says how it went: `won` (start onboarding), `lost` (reason in `notes`), or `nurture` (date to check back in `notes`).

## Save
Write a JSON array to a scratch file, then:
```
python .claude/skills/client-onboarding/scripts/add_inbound.py <file.json>
```
Fields: `name`, `email` (required), `company`, `website`, `source`, `service`, `summary` (one line of what they want), `budget`, `timeline`, `score`, `thread`, `notes`. It dedupes by email + thread and sets `date_received`, `status: new`.

## Statuses
`new` > `drafted` > `replied` > `call_booked` > `won` / `lost` / `nurture` / `not_a_fit` / `spam`.
