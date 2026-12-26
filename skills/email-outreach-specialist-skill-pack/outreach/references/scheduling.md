# Scheduled task prompts

The four tasks from `setup.md` step 8. Fill in the `<...>` parts. Each prompt must stand alone: a scheduled run starts fresh, with no memory of earlier chats.

## <Business> follow-ups (daily 7:31, prospects' time)
```
Run the follow-up stage of the email-outreach-specialist-skill-pack skill's outreach part in the repo <owner/repo>, branch <branch>. Read .claude/skills/email-outreach-specialist-skill-pack/outreach/GUIDE.md first: every references/ and scripts/ path below is in that outreach folder.

1. Follow references/follow-ups.md. Using only the Gmail connector for <sending address>, check replies from every `contacted` lead since their `last_contacted`. Any reply from a person stops the sequence; automatic replies and out-of-office don't. A yes or a question: status interested, save the thread id (the email task answers it, don't answer it here). Other replies: per other_replies in data/leads/profile.md, as references/follow-ups.md says.
2. Find due follow-ups with scripts/due_followups.py and draft them, never past max_step. Set the leads it lists to close to status lost.
3. Send only as data/leads/sending.md allows: status on, countries in send_countries. Send every due follow-up today, as a reply in the lead's thread: follow-ups have no daily cap, the Ramp is for first emails only. Never use any other Gmail account. If the connector is missing, send nothing and say so. On a Gmail error, or when the bounce rule under Stop rules in references/sending-rules.md is hit, set status off and stop.
4. Commit changes to data/leads/ and push to <branch>.
5. Report: interested leads first, then other replies, follow-ups sent, leads closed, anything that needs the owner.
```

## <Business> email (every hour at :01, so a yes never waits a day)
Catches new replies and inquiries, answers, nudges, books calls, and runs the everyday inbox when that part is on. The prompt is in the skill's main folder: `.claude/skills/email-outreach-specialist-skill-pack/references/scheduling.md`.

## <Business> lead finding (daily 4:31, prospects' time; sends nothing)
```
Run the find-leads stage of the email-outreach-specialist-skill-pack skill's outreach part in the repo <owner/repo>, branch <branch>. Read .claude/skills/email-outreach-specialist-skill-pack/outreach/GUIDE.md first: every references/ and scripts/ path below is in that outreach folder. Find and save leads only: write and send no emails.

1. Find leads: follow references/find-leads.md. Find leads_per_day new leads (default 100, the rule of 100), whatever the send cap; if today's adds already reach it, skip the search. Countries in send_countries first. For a hiring signal, save the role and 2 to 4 tasks from the job ad (role, role_tasks). LinkedIn's public job search first (scripts/linkedin_jobs.py, logged out, never an account, stop at a sign-in wall), then any web tool that fits; blocked: Obscura (scripts/web_search.py).
2. Save in batches of about 20 with scripts/add_leads.py, and commit and push each batch to <branch> (git pull --rebase first), so a run that's cut short keeps what it found.
3. Report: leads added vs leads_per_day (or why the search was skipped), the unsent backlog, sources that ran dry, anything that needs the owner.
```

## <Business> first emails (daily 10:31, prospects' time)
```
Run the first-emails stage of the email-outreach-specialist-skill-pack skill's outreach part in the repo <owner/repo>, branch <branch>. Read .claude/skills/email-outreach-specialist-skill-pack/outreach/GUIDE.md first: every references/ and scripts/ path below is in that outreach folder. Don't search for leads: the find-leads task does that.

1. First emails: follow references/first-emails.md for hot and warm leads with status new. scripts/plan_today.py gives the free slots and which leads fill them, in order; use its numbers and never leave a slot empty while a sendable lead exists. Open a lead's signal_url only to fill an empty role_tasks. Alternate the two variants and save the letter in `variant`.
2. Send only as data/leads/sending.md allows: status on, only from <sending address> through its Gmail connector, countries in send_countries, today's first-email cap from its Ramp minus today's first emails (never more; follow-ups don't count). Set other countries to hold. If the connector is missing, send nothing and say so. On a Gmail error, or when the bounce rule under Stop rules in references/sending-rules.md is hit, set status off and stop.
3. Commit changes to data/leads/ (nothing secret) and push to <branch>.
4. Report: first emails sent vs today's cap and to whom, results so far by variant, the unsent backlog, leads on hold, anything that needs the owner.
```
