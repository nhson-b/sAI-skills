# Handle leads

Goal: every interested lead gets a fast, specific reply that asks when they're free for a call.
The table is `data/leads/leads.csv`. Change rows in place; never copy a lead.

## 1. Collect
- **Fresh replies to cold emails, first**: search the sending mailbox for new messages from every `contacted` lead since `last_contacted`, and classify them with the table in `follow-ups.md`. A yes or a question becomes `interested` and gets its reply in this same run. Don't leave it for the daily follow-ups run: that can cost a day.
- **Outbound "yes"**: rows with `status: interested` and `origin: outbound`. The follow-up stage set them; they already fit the ideal client, so no scoring.
- **Someone emails first**: search the inquiry inbox with `inbox_query` from `data/leads/profile.md`, since the last run. Also take anything the user pasted. Skip anyone already in the table (same email): if they're there, it's a reply, see below.
  Score each new one from what they wrote, their website and the fit rules in the profile:
  - fits (`hot` or `warm`): add with `scripts/add_inbound.py` as `status: interested`, `origin: inbound`.
  - weak fit (`cold`): add as `not_a_fit`, and draft a kind "not a fit" reply for the user.
  - `spam` (bots, link-building pitches, scams): don't add, no reply. Count them in the report.
- **Replies**: for every `interested`, `time_asked` or `replied` row, check its mailbox for new messages in its `thread` since `last_contacted`.
- Skip newsletters, vendors pitching the business, job applicants, and existing clients (list those in the report).
- Only take people who want to buy, or who send a problem or a job ad to solve. Email from co-workers, employees, suppliers or anyone else in the company is not a lead: don't add it, answer it or draft for it. `data/email/profile.md` exists: the inbox part of this skill handles that mail, and everyone in its People table marked `team`, `client` or `supplier` is skipped here.

## 2. Reply
Reply in the run that finds the message, at any hour. Same mailbox, same thread.
- **They accepted the teardown (or any write-up a cold email offered): send it now**, in this reply, as `teardown.md` says. Never answer that yes with only a request for a call. The rules below are for every other reply.
- They asked for a call: skip the teardown and go straight to their times.
- Thank them for something specific they said.
- Confirm you can help with it (only what the profile says you do).
- Ask whether a 30-minute or 1-hour call suits them, and when they're free in the next week or two (`booking.md`).
- If it helps the call, one question to prep it.
- 60 to 120 words, plain text, their first name, the Voice in the profile. No prices unless listed as public; asked about price: with `other_replies: send`, answer as `price_answer` in the profile says, then ask for their time; otherwise draft it. No promises on dates or results.

`reply_mode: send`: send it. `reply_mode: draft`: save it as a draft and put it at the top of the report.
Where drafts go: a Gmail draft in the lead's mailbox (its connector) if connected, else `data/leads/drafts/YYYY-MM-DD-<name>.md`.
- Drafted, not sent yet: leave `status: interested`, add "reply drafted <date>" to `notes`.
- Sent (by you, or by the user: check that mailbox's Sent mail, or the user says so): `status` = `time_asked`, `step` = `1`, `last_contacted` = the send date.

## 3. Nudge if they go quiet
```
python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/due_interested.py
```

| Step | Days after our last message | Angle |
|---|---|---|
| 2 | 1 | Short nudge: still keen to talk? 30 minutes or an hour, whenever suits them |
| 3 | 3 | Answer what they're most likely unsure about (process, timing, price range if public) |
| 4 | 7 | Close the loop: "Should I close this for now?" |

After step 4 with no answer: `status` = `lost`, `notes` += "no reply".
Any message from them stops the nudges: answer it, or book (`booking.md`).

## Add someone who emailed first
JSON array in a scratch file, then:
```
python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/add_inbound.py <file.json>
```
Fields: `name`, `email` (required), `company`, `website`, `country`, `thread`, `summary` (one line of what they want), `score`, `status` (`interested` or `not_a_fit`), `notes`. It skips anyone already in the table.
