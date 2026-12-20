# Scheduled task prompts

Fill in the `<...>` parts. Each prompt must stand alone: a scheduled run starts fresh.

## Inbound check (every 1 or 2 hours, business hours, weekdays)

```
Run the client-onboarding skill's inbound stage in the repo <owner/repo>, branch <branch>.

1. Follow the skill's references/inbound.md. Using only the connector for <inquiry inbox>, find new inquiries matching inbox_query in clients/profile.md since the last run, plus replies from leads in clients/inbound.csv.
2. Qualify, then reply per reply_mode in clients/profile.md. Pricing, complaints and anything unusual are drafts only.
3. Send due follow-ups (scripts/due.py).
4. Commit changes to clients/ and push to <branch>.
5. Report only if something happened: hot leads first, booked calls with a prep note, drafts waiting for a person.
```

## Onboarding check (daily, start of the business day)

```
Run the client-onboarding skill's onboarding tracking in the repo <owner/repo>, branch <branch>.

1. For every folder in clients/ whose onboarding.md is not "Status: onboarded", follow references/onboarding.md step 3: check the inbox (<inquiry inbox> connector only) for answers and access, tick what arrived, nudge what's overdue per reply_mode.
2. Prep notes for kickoffs in the next 2 days.
3. Commit changes to clients/ and push to <branch>.
4. Report per client: status, missing items, next action. Flag anything stuck over 7 days.
```
