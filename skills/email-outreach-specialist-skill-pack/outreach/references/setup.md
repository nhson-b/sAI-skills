# Setup

Goal: fill `data/leads/profile.md` and `data/leads/sending.md`, create the table, connect the mailbox and calendar, then put it on a schedule.

## Rules
- Before asking, read what the project already has (`CLAUDE.md`, a `context/` folder, a README). Prefill from it and only ask to confirm or fill gaps. Never ask twice for something written down.
- Two messages at most: `README.md` in the skill's main folder, steps 2 to 4. The "Ask" lists below are what the files need. Fill them from the project and the website first, suggest the rest, and ask only what's left.
- Write each file as soon as its answers are in.
- "Not sure" and "none yet" are fine answers. Write them down as such. Never invent proof or numbers.

## 1. Create the folder
Copy from this part's `assets/`: `profile.md`, `sending.md` and `leads.csv` into `data/leads/`. Create `data/leads/campaigns/` and `data/leads/drafts/`.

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
- New mailboxes warm up: 2 first emails a day for two weeks, then 5, then 10; follow-ups come on top (`sending-rules.md`).
- Ask: sending address, connector name, sender first name, postal address (or none yet), countries to email, warm-up start date (today if new).
- Pick `send_countries` with `sending-rules.md` "Countries": with no postal address, leave out the US and Canada.
- Fill `data/leads/sending.md`. `status` is `on` by default: sending starts as soon as every field is filled and the connector is there. Tell the user that, and that `status: off` pauses it.

## 7. Interested leads and calls
Explain: when a lead says yes, the reply goes out from the same mailbox and thread, asking whether a 30-minute or 1-hour call suits them and when they're free. When they answer, the call goes into Google Calendar.
- Reply mode: `send` (default: replies, nudges and bookings go out on their own; complaints and anything unusual stay drafts) or `draft` (every reply and booking waits for a person).
- Objections, referrals, "not now" and price questions: `other_replies` `draft` (default) or `send`, and how pricing works in `price_answer`.
- Business hours and time zone, public prices (or none).
- Does anyone email you first (contact form, inbox)? Which inbox, is it connected, and which emails count as inquiries: write a Gmail search in `inbox_query` (for example `subject:"New enquiry from website"`). None: write "none".
- Google Calendar: connect the connector for the calendar calls go in. Which calendar, default call length (30 minutes), video link (Google Meet).

## 8. Scheduled tasks (automatic)
Setup creates these itself. Say at the start of the questions that the answers are the OK for it, and that "no schedule" skips it. Setup isn't done until all four exist, or they said no.

Show this table with the times in their own zone, next to the prospects' zone:

| Task | When (prospects' time) | What |
|---|---|---|
| `<Business> lead finding` | daily 4:31 | find `leads_per_day` new leads (default 100), sends nothing |
| `<Business> follow-ups` | daily 7:31 | check replies, send every follow-up that's due |
| `<Business> first emails` | daily 10:31 | write and send first emails, capped by the Ramp |
| `<Business> email` | every hour at :01 | check, sort, act (reply, nudge, book calls), report. Runs the everyday inbox too when that part is on |

- 4 is the total, everyday inbox included: the email task covers both. An older setup had 5 (a separate leads check and inbox task).
- These are the recommended times. Prospects in several countries: use the zone most of them are in. The user can move any time.
- Keep the three daily tasks about 3 hours apart, in this order. Finding can take over an hour, and all four write the same table.
- All four by default: without the email task nobody answers a yes, and without lead finding the emails run dry. If they want fewer, say what stops working and create the ones they pick.
- Finding and sending are separate tasks: finding works to its daily target, first emails to the warm-up Ramp. Follow-ups have no daily cap.

Create them:
1. The project must be a private git repo on GitHub (it holds leads), with this skill committed at `.claude/skills/email-outreach-specialist-skill-pack/`. Each run clones it, works, then commits `data/leads/` and pushes. Check both first.
2. An email task from the inbox part already exists: keep that one, check its prompt and connectors, and create the other three. Never two on one mailbox.
   Create the rest with the scheduling tool this environment offers (a scheduled-task or trigger tool, or the `/schedule` command), using the prompts in `scheduling.md`, filled in (the email task: `references/scheduling.md` in the skill's main folder). Each run is a fresh session on the repo's main branch. Only a tool whose tasks survive the session counts.
3. Connectors per task: none for lead finding; the sending mailbox for the other three, plus Google Calendar and the inquiry inbox (if any) for the email task, and Slack if the owner wants the report there. No personal mailboxes.
4. If connectors, the repo or the cloud environment can't be attached from here, tell the user to open each task and add them, one line per task.
5. No suitable scheduling tool here: give the user the four filled prompts and times to paste into their scheduler (for example claude.ai, Scheduled).
6. Save the exact prompts to `data/leads/scheduled-tasks.md` and the table to `data/leads/sending.md` under "Schedule". Update both whenever a task changes.
7. Check: list the tasks and confirm there are four, each switched on, with the right time and connectors. Say which one runs next and when.

They said no: write "Schedule: run by hand (asked <date>)" under "Schedule". They can say "schedule lead generation" later.

## 9. Wrap up
Show the filled files for a quick check. List what's still missing (connectors, empty fields: sending waits for them) and the next run time.
