# Setup

Goal: fill `outbound/profile.md` and `outbound/sending.md`, create the pipeline, then put the work on a schedule.

## Rules
- Before asking, read what the project already has (`CLAUDE.md`, a `context/` folder, a README). Prefill from it and only ask to confirm or fill gaps. Never ask twice for something written down.
- Ask in small batches (3 to 5 questions), plain words, one topic at a time. Offer examples so answers are quick.
- Write each file as soon as its answers are in.
- "Not sure" and "none yet" are fine answers. Write them down as such. Never invent proof or numbers.

## 1. Create the folder
Copy from this skill's `assets/`:
- `assets/profile.md` → `outbound/profile.md`
- `assets/sending.md` → `outbound/sending.md`
- `assets/leads.csv` → `outbound/leads.csv`
Create `outbound/campaigns/`.

## 2. Business and offer
Ask: business name, what you do and for whom (one line), what the first step with a new client is (call, audit, trial), any real results or case studies.
Write the Business and Offer sections of `outbound/profile.md`.

## 3. Ideal client
Ask: type of business you sell to (with sub-types), company size, target countries, who decides to buy (title).
Write the Ideal client section.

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
Write the Voice section.

## 6. Sending
Ask first: "Do you have your own domain to send from, or should we start with a free Gmail?"

**Option A: no domain (free Gmail)**
- Create a new Gmail just for outreach. Never the user's personal inbox, so a ban can't hit it. Real name and photo on the account.
- Connect it to Claude as a Gmail connector. Note the connector's name and tool prefix.
- Set `mailbox_type: gmail`.
- Fine to start. Once there's revenue, move to option B: lower ban risk and room for more mailboxes.

**Option B: own domain**
- Follow `domain-setup.md`: pick a secondary domain, set up a Google Workspace mailbox on it, add SPF, DKIM and DMARC, then run `scripts/check_domain.py <domain>` until every line says OK.
- Connect the mailbox to Claude as a Gmail connector.
- Set `mailbox_type: domain` and `domain`.
- Nothing sends until the domain check passes (`sending-rules.md`).

Both options:
- New mailboxes warm up: 2 a day for two weeks, then 5, then 10 (see `sending-rules.md`).
- Ask: sending address, connector name, sender first name, postal address (or none yet), countries to email, warm-up start date (today if new).
- Pick `send_countries` with `sending-rules.md` "Countries": with no postal address, leave out the US and Canada.
- Fill `outbound/sending.md`. `status` is `on` by default: sending starts as soon as every field is filled and the connector is there. Tell the user that, and that `status: off` pauses it.

## 7. Scheduled tasks (always ask)
Ask: "Do you want this to run on its own every day?" Explain the two tasks:

| Task | When | What |
|---|---|---|
| Follow-ups | daily, early morning in the prospects' time zone | check replies, send due follow-ups |
| Leads and first emails | weekdays, at least 3 hours after follow-ups | find leads, write and send first emails |

- Follow-ups run first so they get the daily cap before new emails.
- Keep 3 hours or more between the two so they never overlap. Both write the pipeline and push it.
- Pick minutes off the hour (e.g. 7:31, 10:31). Many jobs start on the hour.
- Ask the user's time zone and the prospects' time zone. Show both times in the table.

If yes:
1. The project must be a git repo on GitHub (private, it holds leads), with this skill committed at `.claude/skills/email-outbound/`. Each run clones it, works, then commits `outbound/` and pushes. Check both before creating tasks.
2. Create both tasks with the scheduling tool this environment offers (a scheduled-task or trigger tool, or the `/schedule` command). Use the prompts in `scheduling.md`, filled in.
3. Give each task access to the sending mailbox's Gmail connector only. No personal mailboxes.
4. If there is no scheduling tool here, give the user both filled prompts and times to paste into their scheduler (for example claude.ai, Scheduled), and say where.
5. Write the schedule into `outbound/sending.md` under "Schedule".

If no: write "Schedule: run by hand" in `outbound/sending.md`. Remind them they can say "schedule outbound" later.

## 8. Wrap up
Show the filled files for a quick check. List what's still missing (for example the connector or an empty field: sending waits for it) and the next run time.
