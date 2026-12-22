# Scheduled task prompts

The four tasks from `setup.md` step 8. Fill in the `<...>` parts. Each prompt must stand alone: a scheduled run starts fresh, with no memory of earlier chats.

## <Business> follow-ups (daily 7:31, prospects' time)
```
Run the follow-up stage of the email-skill-pack skill's outreach part in the repo <owner/repo>, branch <branch>. Read .claude/skills/email-skill-pack/outreach/GUIDE.md first: every references/ and scripts/ path below is in that outreach folder.

1. Follow references/follow-ups.md. Using only the Gmail connector for <sending address>, check replies from every `contacted` lead since their `last_contacted`. Any reply from a person stops the sequence; automatic replies and out-of-office don't. A yes or a question: status interested, save the thread id (the leads check answers it, don't answer it here). Other replies: drafts for the owner, never sent.
2. Find due follow-ups with scripts/due_followups.py and draft them, never past max_step. Set the leads it lists to close to status lost.
3. Send only as leads/sending.md allows: status on, countries in send_countries. Send every due follow-up today, as a reply in the lead's thread: follow-ups have no daily cap, the Ramp is for first emails only. Never use any other Gmail account. If the connector is missing, send nothing and say so. On a Gmail error, or when the bounce rule under Stop rules in references/sending-rules.md is hit, set status off and stop.
4. Commit changes to leads/ and push to <branch>.
5. Report: interested leads first, then other replies, follow-ups sent, leads closed, anything that needs the owner.
```

## <Business> leads check (every hour at :01, so a yes never waits a day)
```
Run the interested-leads and booking stages of the email-skill-pack skill's outreach part in the repo <owner/repo>, branch <branch>. Read .claude/skills/email-skill-pack/outreach/GUIDE.md first: every references/ and scripts/ path below is in that outreach folder.

1. Follow references/interested-leads.md on the rows of leads/leads.csv: new replies from every `contacted` lead first (classify with references/follow-ups.md; a yes or a question is answered in this run; automatic replies don't count), every interested lead, new inquiries matching inbox_query in leads/profile.md (add them as interested rows), and new messages from every interested or time_asked lead in its own thread. Change rows in place, never copy a lead. Use only these connectors: <sending mailbox>, <inquiry inbox, if any>, Google Calendar. If one is missing, send and book nothing and say so.
2. Reply per reply_mode in leads/profile.md, sending the write-up from references/teardown.md to anyone who accepted it, and asking when they're free for a 30-minute or 1-hour call. Never offer times. Nudge quiet ones (scripts/due_interested.py). Objections, referrals, not now, pricing, complaints and anything unusual are drafts only, flagged for the owner.
3. Book per references/booking.md: when a lead gives a time, check the calendar for a clash, create the event with a Google Meet link and invite them (a clash, or draft mode: report it instead).
4. Commit changes to leads/ and push to <branch>.
5. Report only if something happened: calls booked first (with prep notes; research the company through Obscura, scripts/web_search.py and obscura fetch, built-in web tools only as fallback), then anything waiting on the owner, then replies and nudges sent, with the full text of any write-up sent.
```

## <Business> lead finding (daily 4:31, prospects' time; sends nothing)
```
Run the find-leads stage of the email-skill-pack skill's outreach part in the repo <owner/repo>, branch <branch>. Read .claude/skills/email-skill-pack/outreach/GUIDE.md first: every references/ and scripts/ path below is in that outreach folder. Find and save leads only: write and send no emails.

1. Find leads: follow references/find-leads.md. Find leads_per_day new leads (default 100, the rule of 100), whatever the send cap; if today's adds already reach it, skip the search. Countries in send_countries first. For a hiring signal, save the role and 2 to 4 tasks from the job ad (role, role_tasks). Search the web and open pages only through Obscura: LinkedIn's public job search first (scripts/linkedin_jobs.py, logged out, never an account, stop at a sign-in wall), then scripts/web_search.py; built-in web search and fetch only if Obscura fails, and say so.
2. Save in batches of about 20 with scripts/add_leads.py, and commit and push each batch to <branch> (git pull --rebase first), so a run that's cut short keeps what it found.
3. Report: leads added vs leads_per_day (or why the search was skipped), the unsent backlog, sources that ran dry, anything that needs the owner.
```

## <Business> first emails (daily 10:31, prospects' time)
```
Run the first-emails stage of the email-skill-pack skill's outreach part in the repo <owner/repo>, branch <branch>. Read .claude/skills/email-skill-pack/outreach/GUIDE.md first: every references/ and scripts/ path below is in that outreach folder. Don't search for leads: the find-leads task does that.

1. First emails: follow references/first-emails.md for hot and warm leads with status new. scripts/plan_today.py gives the free slots and which leads fill them, in order; use its numbers and never leave a slot empty while a sendable lead exists. Open a lead's signal_url only to fill an empty role_tasks. Alternate the two variants and save the letter in `variant`.
2. Send only as leads/sending.md allows: status on, only from <sending address> through its Gmail connector, countries in send_countries, today's first-email cap from its Ramp minus today's first emails (never more; follow-ups don't count). Set other countries to hold. If the connector is missing, send nothing and say so. On a Gmail error, or when the bounce rule under Stop rules in references/sending-rules.md is hit, set status off and stop.
3. Commit changes to leads/ (nothing secret) and push to <branch>.
4. Report: first emails sent vs today's cap and to whom, results so far by variant, the unsent backlog, leads on hold, anything that needs the owner.
```
