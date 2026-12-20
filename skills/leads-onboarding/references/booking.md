# Booking the call

Goal: the lead picks a time, and the call is in both calendars with a meeting link. This is the last step.

Needs the Google Calendar connector for the calendar in `leads/profile.md`. Without it: write `[two times]` in a draft and tell the user to connect the calendar. Never send a booking link: the lead talks to a person, not a scheduling page.

## 1. Find free times
- Look in the profile's calendar for free slots of `call_length` (plus `buffer`), inside `call_hours`, from `min_notice` ahead up to `days_ahead`.
- Use the calendar tool's free-time suggestion if it has one; otherwise list events and find the gaps.
- Pick two slots on different days, at sensible hours in the lead's time zone (guess it from their country or signature; say which zone in the email).
- Don't hold slots on the calendar. Re-check before booking instead.

## 2. Offer them
In the reply: the two times, written in the lead's time zone, for example "Tue 14 Jan, 10:00 or Thu 16 Jan, 14:30 (UK time)". Then ask for their view: "Does either work, or is there a time that suits you better?" Their answer decides the next step (section 3).
Set `status` = `times_offered`, `times_offered` = both slots in ISO format (`2027-01-14T10:00+00:00; 2027-01-16T14:30+00:00`).

## 3. Book when they pick
When the lead picks one of the times, or proposes their own:
1. Check the calendar again. Still free: book it. Taken: apologise, offer two new times.
2. Their own time outside `call_hours` or too soon: offer the two nearest free slots instead.
3. Create the event in the profile's calendar:
   - Title: `<business> x <company>: intro call`
   - Time: the picked slot, `call_length` long.
   - Guests: the lead's email (plus anyone they named). Our side: the profile's call owner.
   - Video link: Google Meet (or the profile's `meeting_link`).
   - Description: one-line summary of what they want, and the prep notes below.
   - Send invitations to guests.
4. Reply in the thread: confirm the time in their time zone, say an invite is on its way, one line on what the call covers.
5. Update the row: `status` = `call_booked`, `call_date` = the start (ISO), `event_id` = the event's id, `last_contacted` = today.

`reply_mode: draft`: don't create the event yet. Put "ready to book" at the top of the report with the slot, the guest and the draft confirmation. Book it when the user says go.

## 4. Prep note (in the report, and the event description)
Who, company, origin (inbound or outbound signal), what they want, what we know, 3 questions to ask.

## Changes
- They ask to move it: find two new free times, offer them, then update the same event (don't create a second one).
- They cancel: cancel the event, `status` = `nurture` or `lost` with the reason in `notes`.
- The call is tomorrow: the prep note goes in the report. The calendar sends reminders; no extra email.
