# Outreach: from hot signal to booked call

Part of the `email-outreach-specialist-skill-pack` skill. Every `references/`, `scripts/` and `assets/` path in this part starts in this folder, `outreach/`.

The right company, at the moment it has the problem, from first email to a call in the calendar. Every lead is one row in `data/leads/leads.csv` that moves along:

| Status | Stage | Means |
|---|---|---|
| `new` | 1. Find leads | found, with a hot signal, not emailed yet |
| `drafted` > `contacted` | 2. First emails, 3. Follow-ups | cold emails going out on the warm-up ramp |
| `interested` | 4. Interested leads | said yes (or emailed first): reply fast |
| `time_asked` | 4. Interested leads | asked when they're free for a 30-minute or 1-hour call |
| `call_booked` | 5. Booking | the call is in Google Calendar. The flow ends here. |

Closed: `replied` (any other reply), `lost`, `not_a_fit`, `do_not_contact`, `spam`, `nurture`, `hold` (country not sendable yet). After the call the user may set `won`.

## The stages
1. **Find leads** with a hot signal right now: `references/find-leads.md`.
2. **First emails**, one campaign per signal: `references/first-emails.md`.
3. **Follow-ups** from day 3, as many as `max_step` in `sending.md` allows, replies checked first. A "yes" turns the row `interested`: `references/follow-ups.md`.
4. **Interested leads**: catch the yes within the hour, send the teardown they accepted (`references/teardown.md`), ask when they're free, nudge on day 1, 3 and 7. Leads who email first join here: `references/interested-leads.md`.
5. **Booking**: they give a time, check the calendar for a clash, create the event and invite them: `references/booking.md`.

Search and open pages with whichever web tool fits. Blocked, a captcha or thin results: switch to Obscura right away (`scripts/web_search.py`): `references/find-leads.md`. Hiring signals start with LinkedIn's public job search, `scripts/linkedin_jobs.py`. Emails always come from `scripts/find_emails.py`, which reads the whole site and the job ad.

Every send follows `references/sending-rules.md` (switch, warm-up ramp, compliance). Sending from a free Gmail or the user's own domain: `references/domain-setup.md`, checked with `scripts/check_domain.py`.

## Where things live (in the user's project)

| File | What it holds |
|---|---|
| `data/leads/profile.md` | Business, offer, ideal client, hot signals, voice, replies, calls. Written in setup. |
| `data/leads/sending.md` | Sending switch, mailbox, signature, countries, warm-up start, schedule. |
| `data/leads/leads.csv` | The one table. One row per company. |
| `data/leads/campaigns/<campaign>/` | `sequence.md`, `drafts.md`, `followups-YYYY-MM-DD.md` per campaign. |
| `data/leads/drafts/` | Reply drafts when no inbox connector is available. |

An older setup keeps these files in `leads/` at the project root: with the tasks paused, move them (`git mv leads data/leads`), then change `leads/` to `data/leads/` in the task prompts and settings. Never run setup again for that.

Starting copies are in `assets/`. Scripts:
- `web_search.py`: web search through Obscura (`--print-obscura` gives the binary for opening pages).
- `linkedin_jobs.py`: LinkedIn public job search through Obscura, the first hiring-signal source.
- `add_leads.py`: save found leads.
- `plan_today.py`: follow-ups due, today's first-email cap, which new leads get the slots, and results by variant.
- `due_followups.py`: cold follow-ups due.
- `add_inbound.py`: add someone who emailed first.
- `due_interested.py`: interested leads to answer, nudges due, calls coming up.
- `check_domain.py`: check a sending domain.

## What to do
1. If `data/leads/profile.md` or `data/leads/sending.md` is missing, or still has `{{` placeholders: run setup first (`references/setup.md`). Setup always ends by creating the 4 scheduled tasks, unless they said no (`references/setup.md` step 8).
   - `sending.md` filled in, but its "Schedule" is empty or still a placeholder: setup was cut short. Do what was asked first, then say you're finishing the setup and create the tasks.
2. Otherwise match the request:
   - "find leads", "fill the pipeline" → stage 1.
   - "write emails", "draft outreach" → stage 2.
   - "follow up", "check replies" → stage 3.
   - "any interested leads?", "new inquiries?", a pasted reply → stage 4.
   - "book a call with X", "X said Tuesday 10am" → stage 5.
   - "run it", "do today's outbound" → stages 3, 4, 5, then 1 and 2.
   - "use my domain", "check my domain" → `references/domain-setup.md`.
   - "schedule it", "put it on autopilot" → the scheduling part of `references/setup.md`.
3. End every run with a short report: calls booked first, then interested leads, then anything that needs the user.

## Ground rules
- Never invent facts, names, emails, prices, availability, results or clients. Leave a field empty rather than guess.
- Read only public pages and official APIs. Never log in to LinkedIn or use an account there. Its public, logged-out job search (`scripts/linkedin_jobs.py`, through Obscura, capped) is the first source for hiring signals; a sign-in wall means skip it for the run. Don't get around sites that block bots.
- Cold email sends only when `data/leads/sending.md` has `status: on` and its fields are filled. Otherwise draft and say what's missing.
- Replies to interested leads follow `reply_mode` in the profile (`send` by default). Objections, referrals, "not now" and price questions follow `other_replies` (`draft` if it's missing). Complaints, legal and anything unusual are always drafts.
- Never offer times from the calendar: ask the lead for theirs. Check for a clash before booking.
- The table holds personal data. Keep the project repo private.

## Built-in guides
Two deeper guides ship inside this part (from github.com/coreyhaines31/marketingskills, MIT, see each `SOURCE.md`):
- `references/prospecting/GUIDE.md` and its `references/`: signals, scoring, enrichment, list sizing, compliance. Use for stage 1.
- `references/cold-email/GUIDE.md` and its `references/`: copy, subject lines, personalization, follow-ups, reply handling, deliverability. Use for stages 2 to 4.

Read them when a stage needs more depth. Read `data/leads/profile.md` wherever they say `product-marketing.md`. Where they disagree with this part's own references, this part wins. Where they say to ask the user something, take the answer from the profile and `context/`; still missing, work without it and say so in the report.
