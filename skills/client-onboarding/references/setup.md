# Setup

Goal: fill `clients/profile.md`, create the pipeline, then put inbound and onboarding on a schedule.

## Rules
- Before asking, read what the project already has (`CLAUDE.md`, a `context/` folder, a README, an existing `outbound/profile.md`). Prefill from it and only ask to confirm or fill gaps.
- Ask in small batches (3 to 5 questions), plain words, one topic at a time. Offer examples.
- Write each part as soon as its answers are in. "Not sure" and "none yet" are fine; write them down as such.

## 1. Create the folder
Copy `assets/profile.md` → `clients/profile.md` and `assets/inbound.csv` → `clients/inbound.csv`.

## 2. Business and services
Ask: business name, the services (with a typical price range or "on request"), how long a typical project or retainer runs, who on the team takes sales calls and who runs onboarding.

## 3. Who's a good fit
Ask: what makes an inquiry a good fit (service, budget, timeline, company type or size, location), and what's an instant no.
Write the scoring rules: `hot`, `warm`, `cold`, `spam` (see `inbound.md`, Qualify).

## 4. Where inquiries arrive
Ask where new inquiries show up:
- An inbox: which address, and is it connected to Claude (Gmail connector)? Which emails are inquiries: a contact-form notification subject, a label, or anything sent to that address? Write it as a Gmail search in `inbox_query`, for example `to:hello@brand.com -from:me newer_than:2d` or `subject:"New form submission"`.
- Pasted by hand, or another tool (form, CRM, chat): note it. Without a connector, inbound works only on pasted inquiries.

## 5. Replies
Explain the two modes, then ask which:
- `draft` (default): every reply is saved as a draft for a person to check and send. Safe start.
- `send`: first replies and follow-ups that fit the rules are sent right away. Pricing, complaints and anything unusual stay drafts.
Ask: booking link (Calendly, Cal.com, Google appointment page) or "none, offer two times"; business hours and time zone; how emails should sound (reuse the voice if it's already written).

## 6. Onboarding steps per service
Ask, per service: what you need from a new client before work starts (intake answers, assets, accounts and access), what happens at kickoff, and what the first 30 days look like.
Offer starting lists from `onboarding.md` (Access by service) so answers are quick.
Ask what the client gets on day 1 (welcome email, intake form link, contract or invoice link).

## 7. Scheduled tasks (always ask)
Ask: "Do you want this to check for new inquiries and chase onboarding on its own?" Explain the tasks:

| Task | When | What |
|---|---|---|
| Inbound check | every 1 or 2 hours in business hours, weekdays | new inquiries, replies, follow-ups due |
| Onboarding check | daily, start of the business day | open clients: what's missing, nudges due, today's kickoffs |

- Hourly checks reply fastest but use more of the plan's limits. Every 2 hours is a fair trade.
- Pick minutes off the hour (e.g. :17). Many jobs start on the hour.
- Show times in the user's time zone.

If yes:
1. The project must be a private git repo on GitHub with this skill committed at `.claude/skills/client-onboarding/`. Each run clones it, works, then commits `clients/` and pushes. Check both first.
2. Create both tasks with the scheduling tool this environment offers (a scheduled-task or trigger tool, or the `/schedule` command), using the prompts in `scheduling.md`, filled in. Only a tool whose tasks survive the session counts; a session-only timer does not.
3. Give each task the inquiry inbox's connector only (and the calendar connector if the user wants call times checked).
4. No suitable scheduling tool here: give the user both filled prompts and times to paste into their scheduler (for example claude.ai, Scheduled), and save them to `clients/schedule-prompts.md`.
5. Write the schedule into `clients/profile.md` under "Schedule".

If no: write "Schedule: run by hand" in the profile. They can say "schedule client onboarding" later.

## 8. Wrap up
Show the profile for a quick check. List what's still missing (connector, booking link) and the next run time.
