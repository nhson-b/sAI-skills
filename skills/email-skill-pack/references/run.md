# One run

## 1. Start
- Read the profile. `status` isn't `on`: stop.
- Find new mail: `in:inbox newer_than:2d`, minus threads in `data/email/log.csv` with no newer message.

## 2. Skip what isn't yours
- **Leads**: a lead part is set up on this mailbox (outreach: `leads/leads.csv` or `data/leads/leads.csv`; inbound: `inbound/leads.csv`): every thread or address in that table is its job, and so is anyone new who wants to buy. Don't answer, file or log them here. In the scheduled task (`scheduling.md`) the lead steps of the same run handle them.
- Threads the owner already answered, or has a draft open in.

## 3. Sort
Read the whole thread, not only the last message. Give it one kind (SKILL.md table) and one action:

| Action | When |
|---|---|
| `reply` | they need an answer, and it's in the profile, the thread or the calendar |
| `forward` | someone else owns it, and the profile says who |
| `book` | they want to meet, and the calendar is connected |
| `ask` | "When to ask" in the profile or `safety.md` says so, or the answer isn't anywhere you can look |
| `file` | nothing to do. Copied (cc) and not asked anything is this |

Look before you ask: the thread, older threads with the same person, the calendar, `context/`. Asking for what you could have found is a failure too.

## 4. Act
- **Reply**: in the same thread, in the owner's style and the language they use with that person. Answer every question asked, nothing more. Reply to all only if the thread already went to all and everyone needs it.
- **Forward**: one line on top saying what's needed and by when.
- **Book**: check for a clash, create the event, invite them, confirm in the thread. Clash or vague time: ask them for another.
- **Ask**: tell the owner in the report. The other person is waiting for an answer: send one short holding line in the owner's style ("Got it, I'll come back to you on this"), once per thread, with no date and no promise. Not for anything suspicious.
- **File**: take it out of the inbox.
- Labels: `AI/Done` on what was handled, `AI/Needs you` on what waits. Create them on the first run.
- `mode: draft`: save replies and forwards as drafts, book nothing.

**Chasing**: a question the owner sent to `team`, `client` or `supplier`, unanswered for 3 working days: one friendly nudge, once. Still nothing after 3 more: tell the owner.

## 5. Log and learn
One line per thread in `data/email/log.csv`: `date,thread,from,kind,action,status`

`status`: `sent`, `booked`, `filed`, `asked`, `drafted`. An `asked` line becomes `done` when the owner answered.

Fix the profile when:
- the owner corrects a reply in chat, or writes again in a thread to change what was sent: correct the fact, rule or style line that caused it.
- the owner answers something you asked: save it under Facts or Rules if it will come up again, so it's asked once.
- the owner wrote emails themselves: use them to keep the style fresh.

## 6. Tell the owner
Each hour: only new `asked` items. None: say nothing.
```
Needs you (2)
1. Anna wants Friday off. Nobody else is away. Yes or no?
2. Acme sent an invoice: 420 pounds, due Jan 5.
```
Each item can be answered in a word. Give your suggestion when you have one.

Once a day, in the first run after `summary_time`, add one line: how many were answered, booked, passed on and filed, and anything sent that the owner might want to know about.
