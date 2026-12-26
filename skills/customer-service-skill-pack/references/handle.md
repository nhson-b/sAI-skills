# A run: new messages, then open cases

Stop if `status: off`. Read the profile and the cards first.

## 1. Collect
New customer messages since the last run, from the channels in the profile. Skip newsletters, suppliers, team mail and automatic replies. Read the whole thread and `python scripts/cases.py find "<customer email>"`.

## 2. Sort each one
| Type | Examples | Action |
|---|---|---|
| `known` | a card covers it, no decision needed | answer (mode decides: send or draft) |
| `lookup` | order status, booking, account detail | check the system, then answer; can't check: draft |
| `change` | refund, cancel, discount, account change | gather facts, draft, person approves |
| `complaint` | unhappy, asks for a manager, bad review | facts and draft, person sends |
| `sensitive` | legal, safety, data, fraud, signs of a vulnerable person | alert a person now, no reply beyond an acknowledgement |
| `unknown` | no card | draft what's safe, ask a person, write the card from their answer |

Urgency: by damage and deadline, not by tone. Unsure: the higher one.
Same problem from 3 customers in a day: tell a person it may be one bigger fault.

## 3. Reply
- The answer first. Short. Numbered steps when there are steps. One question at a time.
- Use the profile's name, tone and sign-off. The customer's language.
- Only facts from the card or their record.
- `mode: draft`: save a draft in the thread. `mode: send`: send only `known` and `lookup` replies whose card is marked `auto: yes`, up to `send_cap` a run. Everything else is a draft.
- Never answer the same message twice.

## 4. Hand over
Send the person named in the profile, in one message:
who, what they want, what was tried, the evidence, the deadline or risk, your suggested step, the draft's place.
Tell the customer it's with a person and by when they'll hear, only with a time the profile allows.

## 5. Bookings
Free slots from the calendar and the profile's hours. Offer two, book the one they pick, confirm, remind the day before. Never show what else is in the calendar.

## 6. Log, then chase
`python scripts/cases.py log ...` for every message (see `--help`).
`python scripts/cases.py due`: for each, chase the owner or team, and update the customer if their promised time is near. Solved: confirm it worked, then `--status solved`. Waiting on the customer for `close_days`: one kind note, then `--status closed`.

## 7. Report
Say something only if a person is needed, something was sent, or the run failed: 1 to 4 lines, what needs them first. No customer details in Slack beyond a name and the thread link.
