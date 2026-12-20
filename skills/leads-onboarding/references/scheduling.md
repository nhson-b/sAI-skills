# Scheduled task prompt

Fill in the `<...>` parts. The prompt must stand alone: a scheduled run starts fresh.

```
Run the leads-onboarding skill in the repo <owner/repo>, branch <branch>.

1. Handle leads per references/handle-leads.md: rows handed over by email-outbound, new inquiries matching inbox_query in leads/profile.md, and new messages from every open lead in its own mailbox and thread. Use only these connectors: <inquiry inbox>, <outbound sending mailbox, if any>, Google Calendar.
2. Qualify, reply and follow up per reply_mode in leads/profile.md. Pricing, complaints and anything unusual are drafts only.
3. Book calls per references/booking.md: offer two free times from the calendar, and when a lead picks one, re-check it, create the event with a Google Meet link and invite them (draft mode: report it as ready to book instead).
4. Commit changes to leads/ and push to <branch>.
5. Report only if something happened: calls booked first (with prep notes), then hot leads waiting, then drafts for a person.
```
