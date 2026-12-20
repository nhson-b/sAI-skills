# Scheduled task prompts

Fill in the `<...>` parts. Each prompt must stand alone: a scheduled run starts fresh, with no memory of earlier chats.

## Follow-ups (daily)

```
Run the email-outbound skill's follow-up stage in the repo <owner/repo>, branch <branch>.

1. Follow the skill's references/follow-ups.md. Using only the Gmail connector for <sending address>, check replies from every `contacted` lead since their `last_contacted`. Mark repliers and stop their sequence. Save a suggested answer as a Gmail draft for each reply. Never send replies to prospects.
2. Find due follow-ups with the skill's scripts/due_followups.py and draft them.
3. Send only as outbound/sending.md allows: status on, countries in send_countries, today's cap from its Ramp, follow-ups first. Never use any other Gmail account. If the connector is missing, send nothing and say so. On a Gmail error or bounces above 2%, set status off and stop.
4. Commit changes to outbound/ and push to <branch>.
5. Report: replies first (who, what they want), then follow-ups sent, then anything that needs the owner.
```

## Leads and first emails (weekdays)

```
Run the email-outbound skill's find-leads and first-emails stages in the repo <owner/repo>, branch <branch>.

1. Find leads: follow the skill's references/find-leads.md. Size the run by its top-up rule (2 days of sending, at most 20); if already there, skip the search. Countries in send_countries first. Save with scripts/add_leads.py.
2. First emails: follow references/first-emails.md for hot and warm leads with status new.
3. Send only as outbound/sending.md allows: status on, only from <sending address> through its Gmail connector, countries in send_countries, today's cap minus today's sends. Set other countries to hold. If the connector is missing, send nothing and say so. On a Gmail error or bounces above 2%, set status off and stop.
4. Commit changes to outbound/ (nothing secret) and push to <branch>.
5. Report: leads added (or why the search was skipped), emails sent and to whom, leads on hold, anything that needs the owner.
```
