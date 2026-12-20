---
name: leads-onboarding
description: Take every interested lead from first reply to a booked call in Google Calendar. Picks up positive replies handed over by email-outbound and new inquiries that arrive on their own (contact forms, inbox), replies fast, qualifies, follows up, asks when they're free for a 30-minute or 1-hour call, and books it in Google Calendar with an invite when they answer. Use when the user mentions a lead replied, new inquiries, inbound leads, qualifying, follow-ups with interested leads, booking a call, scheduling a meeting with a lead, or putting lead handling on autopilot. On first use it runs setup, which ends by asking about scheduled tasks.
---

# Leads onboarding

From "yes, interested" to a call in the calendar, with nobody slipping through.

The workflow:
1. **Leads come in** from two places:
   - **Outbound**: the `email-outbound` skill hands over every lead that replies with interest or a question (see "Handoff from email-outbound").
   - **Inbound**: new inquiries that arrive on their own, found with `inbox_query`.
2. **Reply and qualify** fast, in the same thread. Follow up if they go quiet. See `references/handle-leads.md`.
3. **Book the call**: ask the lead when they're free for a 30-minute or 1-hour call; when they say, create the event in Google Calendar and invite them. The workflow ends at `call_booked`. See `references/booking.md`.

## Where things live (in the user's project)

| File | What it holds |
|---|---|
| `leads/profile.md` | Services, who's a good fit, inboxes, reply mode, calendar and call settings, voice. Written in setup. |
| `leads/pipeline.csv` | One row per lead conversation, from first reply to booked call. |
| `leads/drafts/` | Reply drafts when no inbox connector is available. |

Starting copies are in `assets/`. Scripts in `scripts/` work on `leads/`.

## What to do
1. If `leads/profile.md` is missing or still has `{{` placeholders: run setup first (`references/setup.md`). Setup always ends with the scheduled-task question.
2. Otherwise match the request:
   - "check leads", "any replies?", "new inquiries?", a pasted email → handle leads.
   - "book a call with X", "X picked Tuesday" → booking.
   - "run it", "daily check" → handle leads, then booking, for every open lead.
   - "schedule it", "put it on autopilot" → the scheduling part of `references/setup.md`.
3. End every run with a short report: calls booked first, then hot leads waiting, then drafts a person must send.

## Handoff from email-outbound
When `email-outbound` finds a positive reply or an information request, and this skill is installed, it adds the lead here with `scripts/add_lead.py` (`origin: outbound`, the sending mailbox, the thread, and the signal and campaign in `notes`), sets the outbound row to `replied`, and stops its sequence. From then on only this skill writes to that lead. It answers from the same mailbox and thread the conversation started in.

## Ground rules
- Speed wins: a lead answered within an hour converts far better than one answered the next day. Leads come first in every run.
- Never invent prices, availability, results or promises. Use only what `leads/profile.md` and the calendar say.
- `reply_mode` decides if replies are sent and calls booked on their own, or drafted for a person. Pricing, complaints, legal and anything unusual are always drafts.
- Never offer times from the calendar: ask the lead for theirs. Check the calendar for a clash before booking.
- Reply in the thread and mailbox the lead used. Never switch a lead to another address.
- Lead data stays in the user's project. Keep that repo private.
