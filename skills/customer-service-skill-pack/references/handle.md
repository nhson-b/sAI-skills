# A run: new messages, then open cases

Stop if `status: off`. Read the profile, the cards and `data/support/guide/` first.

## 1. Collect
New customer messages since the last run, from the channels in the profile. Skip newsletters, suppliers, team mail and automatic replies. Read the whole thread and `python scripts/cases.py find "<customer email>"`.

## 2. Sort each one
| Type | Examples | Action |
|---|---|---|
| `known` | a card or the product guide covers it, no decision needed | answer and send |
| `lookup` | order status, booking, account detail | check the system, then send; can't check: acknowledge, ask a person |
| `change` | refund, cancel, discount, account change | send an acknowledgement, prepare the change, a person approves |
| `complaint` | unhappy, asks for a manager, bad review | send an acknowledgement, facts and draft to a person |
| `sensitive` | legal, safety, data, fraud, signs of a vulnerable person | alert a person now, send only the acknowledgement |
| `unknown` | no card | send the acknowledgement, ask a person, write the card from their answer |

The acknowledgement: we got it, a person is on it, when they'll hear (the profile's target). Nothing else, and only once per case.

Urgency: by damage and deadline, not by tone. Unsure: the higher one.
Same problem from 3 customers in a day: tell a person it may be one bigger fault.

## 2b. Investigate a problem
Something isn't working and no card solves it:
1. Ask only for what's missing: what they tried to do, what happened, the exact error or screenshot, when it last worked, steps to repeat it.
2. Check their record, past cases and cards for the same problem. A known fix: use it.
3. Still open: hand over with steps, expected, actual, who else is affected, and what is only a guess. Log it with a due date.
4. Fixed: tell every customer with that problem, and write the card.

## 3. Reply
- The answer first. Short. Numbered steps when there are steps. One question at a time.
- Use the profile's name, tone and sign-off. The customer's language.
- Only facts from the card, the product guide or their record.
- How-to: give the guide's steps with its exact button and menu names, a few at a time, and ask what they see. Not in the guide: don't guess the screen, hand over, and add it to the guide once answered.
- `mode: send` (default): send as the table says, up to `send_cap` a run. A card marked `auto: no` (it failed the test) is a draft. `mode: draft`: draft everything.
- Never send to someone who asked to stop, or to an automatic address.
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
