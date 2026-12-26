# The run

One run catches, replies, closes and follows up. Scheduled runs do the whole thing; a run by hand can do part of it.
All scripts run from the project root: `python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/<name>.py`.

## 0. Start
1. One run at a time. If the project is a git repo, pull first. If `run_lock` in `inbound/switch.md` is set and less than 50 minutes old, another run is going: stop and report "Skipped: another run in progress". Otherwise set `run_lock` to now, and (git) commit and push that one change before doing anything else. Older than 50 minutes: a run died; take over.
2. Read `inbound/switch.md`, `inbound/profile.md` and `references/guardrails.md`.
3. Note `last_run`. Catch everything since then, minus 15 minutes so nothing slips between runs. No `last_run`: since 24 hours ago.
4. Note this run's start time. It becomes the new `last_run` at the end.

## 1. Catch
Follow `catch.md` for each channel that's on. New people go in with `add_leads.py` as `new`. New messages from people already in the table update their row (`last_inbound`, and back to an open status if it was closed as `lost`).

## 2. See what's due
```
python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/due.py --tz <time zone from the profile> --weekend <days off, default sat,sun>
```
It lists, in order: new leads (oldest first, with their age), leads who wrote back, follow-ups due, open WhatsApp windows closing soon, calls today and tomorrow, escalations still open.

## 3. Respond
Follow `respond.md` for every new lead and every lead who wrote back. Oldest first. Hot leads before warm.

## 4. Close
For leads who are ready, follow `close.md`: book the call, or send the payment link. Check the calendar for bookings made through the booking link, and Gmail for payment emails.

## 5. Follow up
Follow `follow-ups.md` for the follow-ups `due.py` listed.

## 6. Finish
1. Send the one escalation email to the owner if anything escalated this run, or an escalated lead wrote again (`guardrails.md` section 4).
2. Set `last_run` in `inbound/switch.md` to this run's start time, and empty `run_lock`.
3. If the project is a git repo: commit `inbound/` (`Inbound run <date> <time>`) and push. Rejected: pull with rebase and push again. A conflict in `inbound/leads.csv`: don't force anything; stop and report it. Never commit secrets.
4. Report, only the lines with something in them:
   - Sold: who, which package. Calls booked: who, when, prep note.
   - Needs you: escalations and drafts waiting, with the reason.
   - Replied: how many new leads, average time from caught to reply.
   - Followed up, closed as lost, skipped or spam (counts).
   - Channel problems (missing connector, failed sends).
   - Possible payments to confirm, and messages ignored under `guardrails.md` section 0.

A scheduled run with nothing new: one line, "No new leads."
