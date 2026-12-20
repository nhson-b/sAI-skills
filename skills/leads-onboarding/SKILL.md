---
name: leads-onboarding
description: Take every interested lead from "yes" to a booked call in Google Calendar. Works on the same leads table as email-outbound - when a lead replies with interest their row turns `interested`, and this skill replies, asks when they're free for a 30-minute or 1-hour call, follows up, and books the call with an invite when they answer. Also adds leads who email first (contact forms, inbox) to that table. Use when the user mentions a lead replied or said yes, interested leads, new inquiries, inbound leads, follow-ups with interested leads, booking a call, or putting lead handling on autopilot. On first use it runs setup, which ends by asking about scheduled tasks.
---

# Leads onboarding

From "yes, interested" to a call in the calendar, with nobody slipping through.

## One table
Every lead lives in one row of `outbound/leads.csv`, the table `email-outbound` fills. This skill never copies a lead: it changes that row.

| Status | Who sets it | Means |
|---|---|---|
| `contacted` | email-outbound | cold emails going out |
| `interested` | email-outbound (a "yes" reply), or this skill (someone emailed first) | wants to talk: this skill takes over |
| `time_asked` | this skill | we asked when they're free for a call |
| `call_booked` | this skill | the call is in the calendar. The workflow ends here. |

Closed: `lost`, `not_a_fit`, `spam`, `nurture` (date to check back in `notes`). After the call the user may set `won` or `lost`.

Columns this skill uses besides the usual ones: `origin` (`outbound` or `inbound`), `thread` (the Gmail thread to reply in), `call_date`, `event_id`. `step` and `last_contacted` restart at its first reply, for its own nudges.

## The workflow
1. **Leads come in**: rows with `status: interested`. Outbound sets them on a "yes" reply. Leads who email first (found with `inbox_query`) are added as new `interested` rows with `origin: inbound`.
2. **Reply and ask for their time**: reply fast in the same thread, ask whether a 30-minute or 1-hour call suits them and when they're free. Nudge if they go quiet. See `references/handle-leads.md`.
3. **Book the call**: when they give a time, check the calendar for a clash, create the event and invite them. See `references/booking.md`.

## Other files (in the user's project)

| File | What it holds |
|---|---|
| `leads/profile.md` | Services, fit rules for inbound, inboxes, reply mode, calendar, voice. Written in setup. |
| `leads/drafts/` | Reply drafts when no inbox connector is available. |

If `outbound/leads.csv` doesn't exist (no email-outbound), setup creates it from `assets/leads.csv`.

## What to do
1. If `leads/profile.md` is missing or still has `{{` placeholders: run setup first (`references/setup.md`). Setup always ends with the scheduled-task question.
2. Otherwise match the request:
   - "check leads", "any replies?", "new inquiries?", a pasted email → handle leads.
   - "book a call with X", "X said Tuesday 10am" → booking.
   - "run it", "daily check" → handle leads, then booking, for every open row.
   - "schedule it", "put it on autopilot" → the scheduling part of `references/setup.md`.
3. End every run with a short report: calls booked first, then interested leads waiting, then drafts a person must send.

## Ground rules
- Speed wins: an interested lead answered within an hour converts far better than one answered the next day.
- Never invent prices, availability, results or promises. Use only what `leads/profile.md` says.
- `reply_mode` decides if replies are sent and calls booked on their own, or drafted for a person. Pricing, complaints, legal and anything unusual are always drafts.
- Never offer times from the calendar: ask the lead for theirs. Check the calendar for a clash before booking.
- Reply in the thread and mailbox the lead used: the outbound sending mailbox for `origin: outbound`, the inquiry inbox for `origin: inbound`.
- Lead data stays in the user's project. Keep that repo private.
