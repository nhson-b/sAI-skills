# The run

One run catches, replies, closes and follows up. Scheduled runs do the whole thing; a run by hand can do part of it.
All scripts run from the project root: `python .claude/skills/inbound-leads/scripts/<name>.py`.

## 0. Start
1. Read `inbound/switch.md`, `inbound/profile.md` and `references/guardrails.md`.
2. Note `last_run`. Catch everything since then, minus 15 minutes so nothing slips between runs. No `last_run`: since 24 hours ago.
3. Note this run's start time. It becomes the new `last_run` at the end.

## 1. Catch
Follow `catch.md` for each channel that's on. New people go in with `add_leads.py` as `new`. New messages from people already in the table update their row (`last_inbound`, and back to an open status if it was closed as `lost`).

## 2. See what's due
```
python .claude/skills/inbound-leads/scripts/due.py --tz <time zone from the profile> --weekend <days off, default sat,sun>
```
It lists, in order: new leads (oldest first, with their age), leads who wrote back, follow-ups due, open WhatsApp windows closing soon, calls today and tomorrow, escalations still open.

## 3. Respond
Follow `respond.md` for every new lead and every lead who wrote back. Oldest first. Hot leads before warm.

## 4. Close
For leads who are ready, follow `close.md`: book the call, or send the payment link. Check the calendar for bookings made through the booking link, and Gmail for payment emails.

## 5. Follow up
Follow `follow-ups.md` for the follow-ups `due.py` listed.

## 6. Finish
1. Send the one escalation email to the owner if anything escalated this run (`guardrails.md` section 4).
2. Set `last_run` in `inbound/switch.md` to this run's start time.
3. If the project is a git repo: commit `inbound/` (`Inbound run <date> <time>`) and push. Never commit secrets.
4. Report, only the lines with something in them:
   - Sold: who, which package. Calls booked: who, when, prep note.
   - Needs you: escalations and drafts waiting, with the reason.
   - Replied: how many new leads, average time from caught to reply.
   - Followed up, closed as lost, skipped or spam (counts).
   - Channel problems (missing connector, failed sends).

A scheduled run with nothing new: one line, "No new leads."
