# email-skill-pack

Your email, on autopilot: it finds new clients, sends the first emails and follow-ups, answers replies, books calls, and runs your everyday inbox. You only see what needs you.

## Set it up

Open your project in Claude Code (web, desktop or terminal) and paste this:

```
Set this up: https://github.com/nhson-b/sAI-skills/tree/main/skills/email-skill-pack
```

Claude installs it, asks you a few short rounds of questions, and creates the scheduled tasks itself.

**Have these ready**
- A **private** GitHub repo for the project. It will hold your leads and settings.
- A Claude plan with scheduled tasks and connectors.
- Gmail connected in Claude (Settings > Connectors). To find new clients: a separate Gmail or a mailbox on your own domain, never your personal one.
- Google Calendar connected, if you want calls booked. Slack connected, if you want the reports there.

**Good to know**
- After setup it sends email on its own. Cold emails start at 2 a day and grow slowly.
- Say "drafts only" to check replies first, "pause" to stop everything, "no schedule" to run it by hand.
- It never pays, signs, shares passwords or deletes email.

## What runs after setup

| Task | When | What it does | Created for |
|---|---|---|---|
| `<Business> email` | every hour at :01 | check, sort, act (reply, nudge, book calls), report | finding clients, everyday inbox |
| `<Business> lead finding` | daily 4:31 | finds new leads (100 a day by default), sends nothing | finding clients |
| `<Business> follow-ups` | daily 7:31 | checks replies, sends the follow-ups that are due | finding clients |
| `<Business> first emails` | daily 10:31 | writes and sends first emails, inside the daily limit | finding clients |
| `<Business> inbound` | hourly in business hours, at :07 | answers leads from website forms and WhatsApp | inbound leads |

Daily times are in your prospects' time zone. Finding clients plus the everyday inbox is 4 tasks in total.

---

## Setup steps for Claude

You were given this link, or asked to set this skill up. Do all of it, in this order. The owner answers questions and clicks what only they can click. You do the rest, scheduled tasks included.

### 1. Install
1. Check the project: a git repo on GitHub, and private. No repo: help them make a private one first. Public: stop and say why, because leads and email settings would be visible to everyone.
2. `.claude/skills/email-skill-pack/` isn't there: clone `https://github.com/nhson-b/sAI-skills` into a temporary folder, copy `skills/email-skill-pack` to `.claude/skills/email-skill-pack`, and remove the temporary folder. It's there: keep it, and keep their files in `data/`.
3. Already set up (`data/leads/sending.md` or `data/email/profile.md` filled in, no `{{` left): don't start over. Do only what's missing, such as the tasks.
4. Read `SKILL.md`. From here, paths start in the skill's folder.

### 2. Look before you ask
- Read `CLAUDE.md`, `context/` and the README of the project, and check which connectors are there: Gmail (which addresses), Google Calendar, Slack.
- Once you have their website, read it too. Prefill everything you can and ask them only to confirm it. Never invent a result, a client, a price or an address.

### 3. Ask
Start by telling them, in two lines: what you'll ask, and that **their answers are the OK to create the scheduled tasks and let them send email within the limits above**. They can say "no schedule" or "drafts only" now or any time.

Ask in short rounds, with a suggested answer for each. Skip a round their choice in round 1 doesn't need, and anything you already know.

| Round | Ask |
|---|---|
| 1. What you want | Find new clients, run my everyday inbox, answer inbound leads (forms, WhatsApp). More than one is fine. Suggest the first two. Business name, website, and first name to sign with. |
| 2. Your clients (find clients) | Who you sell to, in which countries, and who decides to buy. What a new client's first step is. How pricing works. Real results, or "none yet". What shows a company needs you this week: suggest 2 or 3 signals from their offer (`outreach/references/setup.md` step 4). |
| 3. Sending (find clients) | Which mailbox sends the cold emails (a separate one, never personal). Free Gmail or own domain. Postal address, or "none": then leave out the US and Canada. |
| 4. Calls | Who takes them, on which days and hours, in which time zone. |
| 5. Your inbox (everyday inbox) | The three questions in `references/setup.md` step 3: how you should sound, when to ask you first, and whether your people are right. Read the sent emails before asking (its step 2). |
| 6. Reports | Slack message to you, or only in Claude. After every run, or only when something happened. |

Inbound leads has its own questions: `inbound/references/setup.md`, after the rounds above.

### 4. Fill the files
Follow these for the details. They're the full version of the rounds above, so don't ask anything twice:
- Find clients: `outreach/references/setup.md` steps 1 to 7. Own domain: `outreach/references/domain-setup.md`.
- Everyday inbox: `references/setup.md` steps 1, 2, 4 and 5.
- Inbound leads: `inbound/references/setup.md`.

A connector is missing: tell them exactly where to click (Claude > Settings > Connectors), keep going with the rest, and come back to it. Then commit and push to the main branch, because the tasks read their settings from there.

### 5. Create the scheduled tasks
Don't ask again: they were told at the start of step 3. Said "no schedule": skip this step and write that in the settings.

1. List the tasks that already exist. Update one that does the same job, never make a second: two tasks on one mailbox means people get two answers.
2. Create the ones their choice needs, from the table above, with the scheduling tool you have (a scheduled-task or trigger tool, or `/schedule`). Only a tool whose tasks keep running after this session counts.
3. Prompts, filled in, no `<...>` left:
   - `email`: `references/scheduling.md`
   - `lead finding`, `follow-ups`, `first emails`: `outreach/references/scheduling.md`
   - `inbound`: `inbound/references/scheduling.md`
4. Each run is a fresh session on the project's repo and main branch. Sonnet is enough.
5. Connectors: lead finding none; follow-ups and first emails the sending mailbox; email the mailbox, Google Calendar, and Slack if they chose it; inbound its own list. Slack reports go to the owner in private, never a shared channel.
6. Save the exact prompts in `data/leads/scheduled-tasks.md` (inbox only: `data/email/scheduled-tasks.md`) and the times in `data/leads/sending.md` under "Schedule". Commit and push.
7. You can't attach a connector, the repo or the environment: say which task needs what, one line each, and where to click. No scheduling tool at all: give them the filled prompts and times to paste into Claude > Scheduled.

### 6. Check, then finish
- List the tasks again: each one exists once, is on, and has the right time, repo and connectors.
- Run the email task once now. Say what it did, and whether the report arrived.
- End with a short summary: what's running, what runs next and when, what still needs them (one line each), and "say 'pause' to stop it".

Say it's done only when every task they need exists and the check passed. Otherwise say what's left.
