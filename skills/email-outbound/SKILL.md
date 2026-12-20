---
name: email-outbound
description: Run B2B cold email outbound end to end. Find leads that show a buying signal right now, write personalized first emails, send follow-ups on day 3, 7, 14 and 21, stop on reply, and run it all on a schedule. Use when the user wants to set up outbound, find leads, build a lead list, write or send cold emails, send follow-ups, check replies, or put outbound on autopilot, or set up and check a sending domain or mailbox (SPF, DKIM, DMARC, switching from Gmail to a domain). On first use it runs setup, which ends by asking about scheduled tasks.
---

# Email outbound

Signal-based cold email for a B2B business: the right company, at the moment it has the problem, with an email that names it.
Three stages share one pipeline file:

1. **Find leads**: companies that fit the ideal client and show a hot signal now. See `references/find-leads.md`.
2. **First emails**: one personalized email per lead, one campaign per signal. See `references/first-emails.md`.
3. **Follow-ups**: check replies first, then send day 3, 7, 14 and 21+ steps. Stop on any reply. See `references/follow-ups.md`.
4. **Handoff**: a lead that replies with interest gets `status: interested` in the same row of `outbound/leads.csv`. If the `leads-onboarding` skill is installed, it takes that row to a booked call.

Sending rules, the warm-up ramp and compliance live in `references/sending-rules.md`. Every stage follows them.
Two ways to send, chosen in setup: a free Gmail (no domain needed), or a mailbox on the user's own domain (`references/domain-setup.md`, checked with `scripts/check_domain.py`).

## Where things live (in the user's project)

All state sits in an `outbound/` folder at the project root:

| File | What it holds |
|---|---|
| `outbound/profile.md` | Business, offer, ideal client, hot signals, voice. Written in setup. |
| `outbound/sending.md` | Sending switch, account, signature, countries, warm-up start, caps. |
| `outbound/leads.csv` | The pipeline. One row per company. |
| `outbound/campaigns/<campaign>/` | `sequence.md`, `drafts.md`, `followups-YYYY-MM-DD.md` per campaign. |

Starting copies are in `assets/`. The scripts in `scripts/` read and write `outbound/leads.csv`.

## What to do

1. If `outbound/profile.md` or `outbound/sending.md` is missing, or still has `{{` placeholders: run setup first (`references/setup.md`). Setup always ends with the scheduled-task question.
2. Otherwise match the request:
   - "find leads", "fill the pipeline" → find leads.
   - "write emails", "draft outreach" → first emails.
   - "follow up", "check replies" → follow-ups.
   - "run outbound", "do today's outbound" → follow-ups first, then find leads, then first emails.
   - "put it on autopilot", "schedule it" → the scheduling part of `references/setup.md`.
   - "use my domain", "switch to a domain", "check my domain" → `references/domain-setup.md`.
3. End every run with a short report. Lead with replies and anything that needs the user.

## Ground rules
- Never invent facts, names, emails, results or clients. Leave a field empty rather than guess.
- Read only public pages and official APIs. Never log in to LinkedIn or scrape it. Don't get around sites that block bots.
- Send only when `outbound/sending.md` has `status: on` and its fields are filled. Otherwise draft and say what's missing.
- Replies to prospects are drafted for the user, never sent on their own.
- The pipeline holds personal data. Keep the project repo private.

## Works well with
If the `cold-email` and `prospecting` skills (github.com/coreyhaines31/marketingskills, MIT) are installed, use them for deeper copy and scoring advice. This skill works without them.
