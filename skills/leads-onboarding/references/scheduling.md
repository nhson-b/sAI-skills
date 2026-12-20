# Scheduled task prompt

Fill in the `<...>` parts. The prompt must stand alone: a scheduled run starts fresh.

```
Run the leads-onboarding skill in the repo <owner/repo>, branch <branch>.

1. Handle leads per references/handle-leads.md: rows handed over by email-outbound, new inquiries matching inbox_query in leads/profile.md, and new messages from every open lead in its own mailbox and thread. Use only these connectors: <inquiry inbox>, <outbound sending mailbox, if any>, Google Calendar.
2. Qualify, reply and follow up per reply_mode in leads/profile.md. Pricing, complaints and anything unusual are drafts only.
3. Book calls per references/booking.md: ask each interested lead when they're free for a 30-minute or 1-hour call; when they give a time, check the calendar has nothing there, create the event with a Google Meet link and invite them (a clash, or draft mode: report it instead).
4. Commit changes to leads/ and push to <branch>.
5. Report only if something happened: calls booked first (with prep notes), then hot leads waiting, then drafts for a person.
```
