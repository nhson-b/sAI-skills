---
name: client-onboarding
description: Turn inbound leads into onboarded clients for a service business that gets more inquiries than it can handle. Reply to every new inquiry fast, qualify it, book the call, follow up, then once a client signs run onboarding (welcome email, intake questions, access checklist, kickoff agenda, 30-day plan) and chase what's missing. Use when the user mentions new inquiries, inbound leads, lead response, qualifying leads, booking calls, a new client signing, client onboarding, kickoff, or putting inbound on autopilot. On first use it runs setup, which ends by asking about scheduled tasks.
---

# Client onboarding

From first inquiry to a client who is set up and getting work done, with nothing slipping:

1. **Inbound**: find new inquiries, reply within the hour, qualify, book the call, follow up, hand hot ones to a person. See `references/inbound.md`.
2. **Onboarding**: when a lead becomes a client, build their onboarding pack, send the welcome, collect intake and access, run the kickoff, track the first 30 days. See `references/onboarding.md`.

## Where things live (in the user's project)

| File | What it holds |
|---|---|
| `clients/profile.md` | Services, who's a good fit, where inquiries arrive, booking link, reply mode, voice, onboarding steps per service. Written in setup. |
| `clients/inbound.csv` | One row per inquiry, from first message to won or lost. |
| `clients/<client>/` | One folder per signed client: `onboarding.md` (checklist), `welcome.md`, `intake.md`, `access.md`, `kickoff.md`, `plan-30-days.md`. |

Starting copies are in `assets/`. Scripts in `scripts/` work on `clients/`.

## What to do

1. If `clients/profile.md` is missing or still has `{{` placeholders: run setup first (`references/setup.md`). Setup always ends with the scheduled-task question.
2. Otherwise match the request:
   - "check inquiries", "any new leads?", a pasted inquiry → inbound.
   - "follow up with leads" → inbound, step 4.
   - "we signed X", "X said yes", "onboard X" → onboarding for that client.
   - "where are we with X", "what's missing" → onboarding, the tracking step.
   - "run it", "daily check" → inbound first, then onboarding tracking for every open client.
   - "schedule it", "put it on autopilot" → the scheduling part of `references/setup.md`.
3. End every run with a short report. Lead with hot leads and anything a person must do today.

## Ground rules
- Speed wins: an inquiry answered within an hour converts far better than one answered the next day. Inbound comes first in every run.
- Never invent prices, dates, results, availability or promises. Use only what `clients/profile.md` says. Unsure: draft it and flag it.
- `reply_mode` in the profile decides if replies are sent or drafted. Anything outside the profile's rules (pricing talk, complaints, legal, refunds) is always a draft for a person.
- Never ask for passwords by email. Access is granted by adding the business as a user or partner, or through a password manager share. See `references/onboarding.md`.
- Don't ask a client for anything already known from the inquiry, the call notes or earlier answers.
- Client data stays in the user's project. Keep that repo private.
