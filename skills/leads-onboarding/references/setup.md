# Setup

Goal: fill `leads/profile.md`, connect the calendar, then put it on a schedule. Leads live in `outbound/leads.csv`, the table email-outbound uses.

## Rules
- Before asking, read what the project already has (`CLAUDE.md`, a `context/` folder, a README, `outbound/profile.md` and `outbound/sending.md` from email-outbound). Prefill from it and only ask to confirm or fill gaps.
- Ask in small batches (3 to 5 questions), plain words, one topic at a time. Offer examples.
- Write each part as soon as its answers are in. "Not sure" and "none yet" are fine; write them down as such.

## 1. Create the folder
Copy `assets/profile.md` → `leads/profile.md`. Create `leads/drafts/`. If `outbound/leads.csv` doesn't exist yet (email-outbound not set up), copy `assets/leads.csv` there.

## 2. Business and fit
Ask: business name, services (with a typical price range or "on request"), who takes the calls, what makes a lead a good fit, and what's an instant no.

## 3. Where leads come from
- **Outbound**: is `email-outbound` set up here? If yes, a lead who replies with interest turns `interested` in its table, and this skill picks it up from there. Note its sending mailbox and connector: replies to those leads go from there.
- **Inbound**: which inbox gets inquiries, is it connected (Gmail connector), and which emails count as inquiries. Write it as a Gmail search in `inbox_query`, for example `to:hello@brand.com -from:me newer_than:2d` or `subject:"New enquiry from website"`. No connector: inbound works on pasted inquiries only.

## 4. Replies
Explain the two modes, then ask:
- `send` (default): replies, nudges and bookings go out on their own. Pricing, complaints and anything unusual stay drafts for a person.
- `draft`: every reply and booking waits for a person. Pick it if the user wants to check each one first.
Ask: business hours and time zone, public prices (or none), voice (reuse it if already written).

## 5. Calendar and calls
Explain: replies ask the lead when they're free for a 30-minute or 1-hour call. When they answer, the call goes straight into Google Calendar, so the Google Calendar connector must be connected for the calendar the calls go in.
Ask:
- Which calendar (usually the call owner's main calendar).
- Default call length when the lead doesn't choose (30 minutes).
- Video link: Google Meet (default) or a fixed link.

## 6. Scheduled tasks (always ask)
Ask: "Do you want this to check leads and book calls on its own?" Explain the task:

| Task | When | What |
|---|---|---|
| Leads check | daily at the start of the business day, or every 1 to 2 hours in business hours | handoffs, new inquiries, replies, follow-ups, booking |

- More often means faster replies but uses more of the plan's limits. Daily is the minimum; every 2 hours is a fair trade.
- If email-outbound runs on a schedule, put this check after its follow-up task, so handoffs from today's replies get picked up the same day.
- Pick minutes off the hour (e.g. :17). Show times in the user's time zone.

If yes:
1. The project must be a private git repo on GitHub with this skill committed at `.claude/skills/leads-onboarding/`. Each run clones it, works, then commits `leads/` and `outbound/leads.csv` and pushes. Check both first.
2. Create the task with the scheduling tool this environment offers (a scheduled-task or trigger tool, or the `/schedule` command), using the prompt in `scheduling.md`, filled in. Only a tool whose tasks survive the session counts.
3. Give it these connectors only: the inquiry inbox, the outbound sending mailbox (if outbound is set up), and Google Calendar.
4. No suitable scheduling tool here: give the user the filled prompt and times to paste into their scheduler (for example claude.ai, Scheduled), and save it to `leads/schedule-prompt.md`.
5. Write the schedule into `leads/profile.md` under "Schedule".

If no: write "Schedule: run by hand". They can say "schedule leads onboarding" later.

## 7. Wrap up
Show the profile for a quick check. List what's still missing (connectors, calendar) and the next run time.
