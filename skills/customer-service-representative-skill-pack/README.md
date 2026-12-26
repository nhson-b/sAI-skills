# customer-service-representative-skill-pack

Free. Your customer service desk, on autopilot: answers, call notes, records, chasing and a weekly number. You set the limits for refunds and remedies; your people take what's outside them.

## Set it up

Open your project in Claude Code (web, desktop or terminal) and paste this:

```
Set this up: https://github.com/nhson-b/sAI-skills/tree/main/skills/customer-service-representative-skill-pack
```

Claude reads what you already have. If there's little to read, it interviews you in short rounds, with a suggested answer for every question. Then it sets everything up and starts running. Nothing to approve.

**Have these ready**
- A **private** GitHub repo for the project.
- Gmail connector for the address customers write to.
- Your product guide, if customers need to learn how to use something (manual, help pages, training videos).
- Optional: a voice agent service (to answer calls), Google Calendar (bookings), your help desk, shop or billing connector (orders, history, and needed for refunds and plan changes to run on their own), Slack (alerts).

**Good to know**
- **It sends replies on its own from the start.** It tests itself on your past messages first, and keeps as drafts any question type it got wrong. Check the sent folder in the first week.
- Live chat and social messages need a help desk or connector Claude can reach. With Gmail only, it covers email and web forms.
- Say "pause" to stop it, "drafts only" to check everything, "no schedule" to run it by hand.
- It refunds, cancels or compensates only inside limits you set. Set none, and a person approves each one. It never deletes.
- Answering the phone needs an AI voice agent service on your own account. It costs money; the pack is free.
- If another tool or skill already replies from the same mailbox (such as `email-outreach-specialist-skill-pack`), pick one. Two would answer twice.

## What runs after setup

| Task | When | What it does |
|---|---|---|
| `<Business> support inbox` | every hour, every day | answers new messages, handles orders, changes and bookings, alerts a person |
| `<Business> support day` | every morning | call notes, chasing, reminders, new answer cards |
| `<Business> support report` | Monday morning | the numbers before and now, gaps, top causes |

---

## Setup steps for Claude

You were given this link, or asked to set this skill up. Do all of it, in this order.

### 1. Install
1. The project is a private git repo on GitHub. None: help them make one. Public: stop and say why.
2. `.claude/skills/customer-service-representative-skill-pack/` isn't there: clone `https://github.com/nhson-b/sAI-skills` into a temporary folder, copy `skills/customer-service-representative-skill-pack` to `.claude/skills/customer-service-representative-skill-pack`, remove the temporary folder. It's there: keep it.
3. Already set up: don't start over, do only what's missing.
4. Read `SKILL.md`.

### 2. First message: the basics
Say in two lines what will run on its own, and that **their answers are the OK to create the scheduled tasks and send replies automatically**. Then ask only:
1. Their website, unless the project already says.
2. Which address or tool do customers write to?

### 3. Learn the business, then interview for the gaps
Follow `references/setup.md`. Enough context: ask only what's missing, or nothing. Little or none: interview. Never ask them to approve the result: go straight on.

### 4. Set it up
1. Save `data/support/profile.md`, `data/support/cards.md` (real cards only, not the example), and an empty `data/support/calls/`.
2. Record the starting numbers (`references/setup.md`, "The before number").
3. Missing connector: say exactly where to click, and go on with the rest.
4. Run `references/test.md`. It sets `auto:` on each card. Nothing is sent before it passes.
5. Commit and push to the main branch.
6. Create the scheduled tasks without asking again, unless they said "no schedule". List existing tasks first: update one that does the same job, never make a second. Prompts: `references/scheduling.md`. Save the exact prompts in the project.

### 5. Check, then finish
- Each task exists once, is on, with the right time, repo and connectors.
- Run the inbox task once and show what it sent and drafted.
- Every row in the coverage table of `SKILL.md` has a task, or is named as not covered.
- End with: the settings you chose (to correct, not to approve), what's running, what runs next, what still needs them, and "say 'pause' to stop it".

Say it's done only when the check passed. Otherwise say what's left.
