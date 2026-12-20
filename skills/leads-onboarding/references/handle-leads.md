# Handle leads

Goal: every interested lead gets a fast, specific reply, a fair score, and a clear path to a call.

## 1. Collect
- **From outbound**: rows already in `leads/pipeline.csv` with `origin: outbound` and `status: new` (handed over by `email-outbound`).
- **Inbound**: search the inquiry inbox with `inbox_query` from `leads/profile.md`, since the last run. Also take anything the user pasted. Save new ones with `scripts/add_lead.py` (`origin: inbound`). It skips duplicates (same email and thread).
- **Replies**: for every open lead (`replied`, `time_asked`), check its `mailbox` for new messages in its `thread` since `last_contacted`.
- Skip newsletters, vendors pitching the business, job applicants, and existing clients (list those in the report).

## 2. Qualify
Score from what they wrote, their website, and the fit rules in the profile. Outbound leads also have their signal in `notes`.
- `hot`: wants a service you sell, fits, ready to talk.
- `warm`: fits, but vague on need, budget or timing.
- `cold`: weak fit (wrong service, too small, far outside budget), but a real person.
- `spam`: bots, link-building and SEO pitches, scams. No reply.

One line in `notes` on why.

## 3. Reply
Aim for under an hour, in business hours.

| Score | Reply |
|---|---|
| hot | Thank them for something specific. Confirm you can help. Ask if a 30-minute or 1-hour call suits them and when they're free (`booking.md`). One question to prep the call. |
| warm | Specific thanks. Ask the 2 or 3 questions that decide fit (need, timeline, budget range). Say you're happy to talk when they're ready. |
| cold | Honest and kind: what you do and don't do. Leave the door open. Always a draft. |

Every reply:
- 60 to 120 words, plain text, their first name, the Voice in the profile.
- Only facts in the profile. No prices unless listed as public. No promises on dates or results.
- Same mailbox, same thread.
- `reply_mode: send`: send hot and warm replies and follow-ups. `reply_mode: draft`: save every reply as a draft and put it at the top of the report.

Where drafts go: a Gmail draft in the lead's `mailbox` (its connector) if connected, else `leads/drafts/YYYY-MM-DD-<name>.md`.
- Drafted, not sent: `status` = `drafted`.
- Sent (by you, or by the user: check that mailbox's Sent mail, or the user says so): `status` = `replied` (or `time_asked` if it asked for their time), `step` = `1`, `last_contacted` = the send date.

## 4. Follow up
```
python .claude/skills/leads-onboarding/scripts/due.py
```

| Step | Days after the last message | Angle |
|---|---|---|
| 2 | 1 | Short nudge: still keen to talk? A 30-minute or 1-hour call, whenever suits them |
| 3 | 3 | Answer the question they're most likely stuck on (process, timing, price range if public) |
| 4 | 7 | Close the loop: "Should I close this for now?" |

After step 4 with no answer: `status` = `lost`, `notes` += "no reply".
Any message from them stops the follow-ups: read it, update the score, answer (step 3), or book (`booking.md`).

## Save
JSON array in a scratch file, then:
```
python .claude/skills/leads-onboarding/scripts/add_lead.py <file.json>
```
Fields: `name`, `email` (required), `origin` (`inbound` or `outbound`), `mailbox`, `thread`, `company`, `website`, `source`, `service`, `summary`, `budget`, `timeline`, `score`, `notes`.

## Statuses
`new` > `drafted` > `replied` > `time_asked` > `call_booked`. Closed: `lost`, `not_a_fit`, `spam`, `nurture` (date to check back in `notes`).
After the call the user may set `won` or `lost`; this skill's job ends at `call_booked`.
