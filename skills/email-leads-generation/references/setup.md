# Setup

Goal: fill `leads/profile.md` and `leads/sending.md`, create the table, connect the mailbox and calendar, then put it on a schedule.

## Rules
- Before asking, read what the project already has (`CLAUDE.md`, a `context/` folder, a README). Prefill from it and only ask to confirm or fill gaps. Never ask twice for something written down.
- Ask in small batches (3 to 5 questions), plain words, one topic at a time. Offer examples so answers are quick.
- Write each file as soon as its answers are in.
- "Not sure" and "none yet" are fine answers. Write them down as such. Never invent proof or numbers.

## 1. Create the folder
Copy from this skill's `assets/`: `profile.md`, `sending.md` and `leads.csv` into `leads/`. Create `leads/campaigns/` and `leads/drafts/`.

## 2. Business and offer
Ask: business name, what you do and for whom (one line), the first step with a new client (call, audit, trial), services with a typical price range (or "on request"), any real results, who takes calls with leads.
Write the Business and Offer sections.

## 3. Ideal client
Ask: type of business you sell to (with sub-types), company size, target countries, who decides to buy (title), and what's an instant no.

## 4. Hot signals
Ask: what makes a company worth emailing this week rather than someday? Offer examples:
- `hiring`: job ad for a role your offer can cover.
- `overloaded`: owner posting about being at capacity, a waitlist, burnout.
- `lead_overflow`: can't keep up with inbound leads.
- `lead_shortage`: struggling to find clients.
- `funding`, `new_office`, `new_leader`, `big_client_win`: change that creates the problem you solve.

For each signal write a slug (lowercase, underscores), what it looks like, and 2 or 3 search queries. `scripts/add_leads.py` accepts only these slugs.

## 5. Voice
Ask: how should emails sound? Any words or styles to avoid? Default: casual but professional, short sentences, no em dashes, no hype.

## 6. Sending mailbox
Ask first: "Do you have your own domain to send from, or should we start with a free Gmail?"

**Option A: no domain (free Gmail)**
- Create a new Gmail just for outreach. Never the user's personal inbox, so a ban can't hit it. Real name and photo on the account.
- Connect it to Claude as a Gmail connector. Note the connector's name and tool prefix.
- Set `mailbox_type: gmail`. Fine to start; once there's revenue, move to option B.

**Option B: own domain**
- Follow `domain-setup.md`: a secondary domain, a Google Workspace mailbox on it, SPF, DKIM and DMARC, then `scripts/check_domain.py <domain>` until every line says OK.
- Connect the mailbox to Claude as a Gmail connector. Set `mailbox_type: domain` and `domain`.
- Nothing sends until the domain check passes.

Both:
- New mailboxes warm up: 2 a day for two weeks, then 5, then 10 (`sending-rules.md`).
- Ask: sending address, connector name, sender first name, postal address (or none yet), countries to email, warm-up start date (today if new).
- Pick `send_countries` with `sending-rules.md` "Countries": with no postal address, leave out the US and Canada.
- Fill `leads/sending.md`. `status` is `on` by default: sending starts as soon as every field is filled and the connector is there. Tell the user that, and that `status: off` pauses it.

## 7. Interested leads and calls
Explain: when a lead says yes, the reply goes out from the same mailbox and thread, asking whether a 30-minute or 1-hour call suits them and when they're free. When they answer, the call goes into Google Calendar.
- Reply mode: `send` (default: replies, nudges and bookings go out on their own; pricing, complaints and anything unusual stay drafts) or `draft` (every reply and booking waits for a person).
- Business hours and time zone, public prices (or none).
- Does anyone email you first (contact form, inbox)? Which inbox, is it connected, and which emails count as inquiries: write a Gmail search in `inbox_query` (for example `subject:"New enquiry from website"`). None: write "none".
- Google Calendar: connect the connector for the calendar calls go in. Which calendar, default call length (30 minutes), video link (Google Meet).

## 8. Scheduled tasks (always ask)
Ask: "Do you want this to run on its own every day?" Explain the four tasks:

| Task | When | What |
|---|---|---|
| Follow-ups | daily, early morning in the prospects' time zone | check replies (a yes turns `interested`), send due follow-ups |
| Interested leads | daily, 1 hour after follow-ups (or every 1 to 2 hours in business hours) | reply to interested leads, nudges, book calls |
| Find leads | daily, a few hours before first emails | find `leads_per_day` new leads (default 100), sends nothing |
| First emails | daily, 3 hours after follow-ups | write and send first emails, capped by the Ramp |

- Follow-ups run first so they get the daily cap before new emails, and today's yes replies get answered the same day.
- Finding and sending are separate tasks: finding works to its daily target, sending only to the warm-up Ramp.
- Keep the tasks apart so they never run at the same time: they all write the table and push it.
- Pick minutes off the hour (e.g. 7:31, 8:31, 10:31). Ask the user's and the prospects' time zones; show both.

If yes:
1. The project must be a private git repo on GitHub (it holds leads), with this skill committed at `.claude/skills/email-leads-generation/`. Each run clones it, works, then commits `leads/` and pushes. Check both first.
2. Create the tasks with the scheduling tool this environment offers (a scheduled-task or trigger tool, or the `/schedule` command), using the prompts in `scheduling.md`, filled in. Only a tool whose tasks survive the session counts.
3. Connectors per task: none for find leads; the sending mailbox for the other three, plus Google Calendar and the inquiry inbox (if any) for the interested-leads task. No personal mailboxes.
4. Connectors usually can't be attached by Claude: tell the user to open each task and add them, plus the repo and the cloud environment.
5. No suitable scheduling tool here: give the user the filled prompts and times to paste into their scheduler (for example claude.ai, Scheduled), and save them to `leads/schedule-prompts.md`.
6. Write the schedule into `leads/sending.md` under "Schedule".

If no: write "Schedule: run by hand". They can say "schedule lead generation" later.

## 9. Wrap up
Show the filled files for a quick check. List what's still missing (connectors, empty fields: sending waits for them) and the next run time.
