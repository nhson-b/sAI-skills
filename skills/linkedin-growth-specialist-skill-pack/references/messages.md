# Connect, first DM, follow-ups, replies

`python .claude/skills/linkedin-growth-specialist-skill-pack/scripts/li.py due --date <today>` says what's due.

## Connect
- `li.py sheet` makes the day's list: name, link, the job they're hiring for, a ready first DM.
- No note. It reads less like a pitch and free accounts have few notes.
- The owner says `sent 1-20`: `li.py sent "1-20"`.
- LinkedIn limits connection requests (about 100 a week on a normal account). A list longer than that is for choosing from: say so once.

`li.py` writes the standard DMs and follow-ups from the role they're hiring for. Write by hand, under the same rules, for replies and anything it can't know.

## First DM (status `connected`)
Under 60 words. Three short parts:
1. The real reason: the role they're hiring for.
2. What you'd do: show which parts of that job could run automatically, before the new person starts.
3. A yes-or-no question offering the free first step.

Don't quote a line from the ad and claim it can run on its own. No link, no pitch of services, no "hope you're well", no compliments you can't back.

Example:
> Thanks for connecting, Sam. Saw you're hiring a Customer Service Advisor. Before that person starts, I can show you which parts of the job could run automatically, so they spend their time on the rest. Want it on one page, free?

## Follow-ups
- Follow-up 1 (`followup1_days` after the DM): the same role, one new angle. Under 40 words.
- Follow-up 2 (`followup2_days` later): short and easy to say no to. "Should I leave this with you?"
- After that: `lost`. Never a third.
- A company already emailed: don't send the same text twice; say you also wrote by email.

## Replies
- Yes: thank them, deliver what was offered, ask when they're free for a call. Status `replied`.
- Question: answer from the profile and the lead's row only. Unknown: ask the owner.
- Price: only what the profile allows.
- "No" or "stop": one kind line, then `do_not_contact`.
- A booked time: `booked`.

## Format
Each message in its own block, ready to copy, under the person's name linked to `link`.

## Connect with people who engage
Someone likes or comments on the owner's post:
- A message with no pitch: thank them for the specific post, ask one question about them or their view. Under 40 words. No link, no offer.
- Each person once. Stop at `do_not_contact`. The goal is TRUST: see where the conversation goes.

