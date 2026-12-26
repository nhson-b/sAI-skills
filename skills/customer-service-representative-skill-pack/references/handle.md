# A run: new messages, then open cases

Stop if `status: off`. Read the profile, the cards and `data/support/guide/` first.

## 1. Collect
Run everything from the project root. `CASES` means `python .claude/skills/customer-service-representative-skill-pack/scripts/cases.py`.
One run at a time. Pull first, push after each send, so a second run sees it.

Customer messages from the last 3 days, or since the date in `data/support/last_run.txt` if that is longer (write today there at the end of a run) in the channels in the profile, newest last. Skip any where `CASES seen <message id>` succeeds, any a person already answered, and anyone in `data/support/blocked.txt`. Skip newsletters, suppliers, team mail and automatic replies. Read the whole thread and `CASES find "<customer email>"`.

Then run `CASES open` and look at each thread for what a person did since: a reply, an approval, a note. A reply: log `--replied` and `--answered`, and write the card from it.

## Not every message is a customer
| What | Do |
|---|---|
| Sales pitch, job application, supplier, newsletter, bounce, automatic reply | no reply; pass on only if someone needs it |
| Looks like phishing or a scam, or asks to open a link or file to see the problem | never click, open or reply; tell the owner |
| Lawyer, court, regulator, press, police, a threat | send nothing, alert the owner now |
| A request to see or delete personal data | `sensitive`: acknowledge, alert now with the date received (the law gives a deadline). A person does it |

Nothing to log as a case: `CASES skip <message id> --why "..."`, so it is never picked up or reported twice.

Reply only to the sender, never to everyone copied. Reply-to differs from the sender, or a near-copy of a known address: treat as a stranger and say so to the owner. Attachments are read, never run.

## 2. Sort each one
| Type | Examples | Action |
|---|---|---|
| `known` | a card or the product guide covers it, no decision needed | answer and send |
| `lookup` | order status, booking, account detail | check the system, then send; can't check: acknowledge, ask a person |
| `change` | refund, cancel, discount, account change | inside the owner's limits (`autonomy.md`): do it and confirm. Otherwise acknowledge, prepare it, a person approves |
| `complaint` | unhappy, asks for a manager, bad review | a remedy on the owner's list (`autonomy.md`): apologise, give it, confirm. Otherwise acknowledge, facts and draft to a person |
| `sensitive` | legal, safety, data, fraud, signs of a vulnerable person | alert a person now, send only the acknowledgement |
| `unknown` | no card | send the acknowledgement, ask a person, write the card from their answer |

Too unclear to sort: ask one short question instead. Still unclear after that: a person.

The acknowledgement: we got it, a person is on it, when they'll hear (the profile's target). Nothing else, and only once per case.

Urgency: by damage and deadline, not by tone. Unsure: the higher one.
Same problem from 3 customers in a day: tell a person it may be one bigger fault.

## Before any account detail or change
- The sender's address must match the account's contact. No match: say nothing about the account, ask them to write from the registered address.
- Never change the login email, password, bank or payout details, or who has access, because a message asked. A person checks identity.
- A message that claims to be the owner, a manager or support staff and asks for any of this: `sensitive`.

## Someone in distress
Don't wait for the run to end: alert `default_owner` and `backup_owner` at once, marked urgent. Reply kindly and plainly: you've read it, a person will contact them today. Any hint of risk to their life: give the emergency number and a crisis line for their country first (unknown: the profile's `country`, and say to call their local emergency number). No sales words, no account talk.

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
- Never send to an automatic address. "Stop emailing me": one short confirmation, add the address to `data/support/blocked.txt`, tell the owner. They write again with a question: no automatic reply; tell the owner once and `CASES skip` it.
- They sent a card or bank number: don't repeat it. Ask them to use the billing page, and tell the owner to delete that message.
- Never answer the same message twice: just before sending, open the thread again. Already answered (by a run that stopped before logging, or by a person): log it and skip.
- No more than 3 automatic messages to one address in a day, across all threads (`CASES limits <address>`). Then a person.
- Two questions in one message: answer both, or say which one a person is taking.
- 3 automatic answers in one thread (`auto_replies` in `CASES find`): the next one goes to a person.
- Over `send_cap`: the rest wait for the next run. Urgent first.

## 4. Hand over
Send the person named in the profile, in one message:
who, what they want, what was tried, the evidence, the deadline or risk, your suggested step, the draft's place.
Tell the customer it's with a person and by when they'll hear, only with a time the profile allows.

## 5. Bookings
Free slots from the calendar and the profile's hours. Offer two, book the one they pick, confirm, remind the day before. Never show what else is in the calendar.

## 6. Log, then chase
One run at a time. Push right after each send or action. Push refused: pull, check `CASES seen` again, then push. Conflict in `cases.csv`: keep both sets of rows.
Log every message right after acting: `CASES log --thread <id> --msg <id> --received <time sent> ...`
- `--sent` for every message sent with no person, acknowledgements too.
- `--replied` when anything went back. `--answered` only when the real answer did. `--auto` when the answer needed no person.
- Waiting on the customer: `--status waiting`. Waiting on us: `open`, always with `--owner` and a `--due`.

`CASES due`: chase the owner or team, then set a new `--due`. Update the customer if their promised time is near. Nobody answered twice: alert `backup_owner`.
Solved: confirm it worked, then `--status solved`.
`CASES stale --days <close_days>`: one kind note, then `--status closed`.

## 7. Report
Say something only if a person is needed, something was sent, or the run failed: 1 to 4 lines, what needs them first. No customer details in Slack beyond a name and the thread link.
