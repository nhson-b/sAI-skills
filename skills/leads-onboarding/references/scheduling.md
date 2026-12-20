# Scheduled task prompt

Fill in the `<...>` parts. The prompt must stand alone: a scheduled run starts fresh.

```
Run the leads-onboarding skill in the repo <owner/repo>, branch <branch>.

1. Handle leads per references/handle-leads.md, working on the rows of outbound/leads.csv: rows email-outbound marked interested, new inquiries matching inbox_query in leads/profile.md (add them as interested rows), and new messages from every interested or time_asked lead in its own thread. Use only these connectors: <inquiry inbox>, <outbound sending mailbox, if any>, Google Calendar.
2. Reply per reply_mode in leads/profile.md, asking when they're free for a 30-minute or 1-hour call. Nudge quiet ones (scripts/due.py). Pricing, complaints and anything unusual are drafts only.
3. Book calls per references/booking.md: when a lead gives a time, check the calendar for a clash, create the event with a Google Meet link and invite them (a clash, or draft mode: report it instead).
4. Commit changes to outbound/leads.csv and leads/, and push to <branch>.
5. Report only if something happened: calls booked first (with prep notes), then interested leads waiting, then drafts for a person.
```
