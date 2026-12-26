# Booking the call

Goal: the lead says when they're free, and the call is in both calendars with a meeting link. This is the last step.

Don't offer times from the calendar. Ask the lead for theirs.

## 1. Ask for their time
In the reply, ask in one or two lines, in plain words:
- Would a 30-minute or a 1-hour call suit them?
- Which days and times are they free in the next week or two? Their time zone, if it isn't clear.

For example: "Would a 30-minute or 1-hour call work better for you? Let me know a few days and times you're free in the next week or two, and I'll send an invite."

Set `status` = `time_asked`.

## 2. Book when they answer
When the lead gives a time (or a few):
1. Take the first time they gave, at the length they chose (no choice: `call_length` from the profile).
2. The profile has `free_hours`: the whole call must fit inside them, else follow what it says there.
   Then read the profile's calendar for that slot (needs the Google Calendar connector).
   - Nothing booked there: book it.
   - Something already there: try the next time they gave. None free: don't book. Reply asking for another time (per `reply_mode`), without saying what's in the calendar, and note it in the report.
   - A vague answer ("next week sometime"): reply asking for one or two specific times.
3. Create the event in the profile's calendar:
   - Title: `<business> x <company>: intro call`
   - Time: the slot they gave, in their time zone, at the length they chose.
   - Guests: the lead's email (plus anyone they named). Our side: the profile's call owner.
   - Video link: Google Meet (or the profile's `meeting_link`).
   - Description: one-line summary of what they want, and the prep notes below.
   - Send invitations to guests.
4. Reply in the thread: confirm the time in their time zone and say an invite is on its way.
5. Update the lead's row in `data/leads/leads.csv`: `status` = `call_booked`, `call_date` = the start (ISO), `event_id` = the event's id, `last_contacted` = today. Add what they wrote about times to `notes`.

`reply_mode: draft`: don't create the event yet. Put "ready to book" at the top of the report with the slot, the guest and the draft confirmation. Book it when the user says go.
No calendar connector: draft the confirmation, list the slot in the report, and ask the user to add it to their calendar or connect Google Calendar.

## 3. Prep note (in the report, and the event description)
Who, company, origin (inbound or outbound signal), what they want, what we know, 3 questions to ask.

## Changes
- They ask to move it: ask for their new time, then update the same event (don't create a second one).
- They cancel: cancel the event, `status` = `nurture` or `lost` with the reason in `notes`.
- The call is tomorrow: the prep note goes in the report. The calendar sends reminders; no extra email.
