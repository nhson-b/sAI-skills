# Close

Two ways a lead ends well: a call in the calendar, or a payment. Pick by the profile's "Which path". Unsure: offer both in one line.

## Call

### booking_method: link
1. Send the `booking_link` with one line on what the call covers and its length. "Here's my calendar, grab any time that suits: <link>. It's a <call_length> call to <purpose>."
2. `status: time_asked`, `path: call`, `step=0`.
3. On each run, find bookings: search the profile's calendar (Google Calendar connector) for events since the link went out where the lead's email is a guest, or the title has their name. Many booking tools also email the business a confirmation: search Gmail for it if the calendar search finds nothing.
4. Found: `status: call_booked`, `call_date` (ISO start), `event_id`. Add the prep note (below) to the event description if the connector can edit it, and reply with a one-line "see you then" only if the booking tool didn't already confirm.

### booking_method: ask
Never offer times from the calendar. Ask for theirs.
1. Ask in one line: "What days and times work for you in the next week or so? It's a <call_length> call." Their time zone if it isn't clear.
2. `status: time_asked`, `path: call`.
3. When they give a time:
   - Read the calendar for that slot. Free: book it. Busy: reply asking for another time, and flag it in the report. Vague ("next week"): ask for one or two exact times.
   - Create the event: title `<business> x <their company or name>: intro call`, their time zone, `call_length`, the lead as guest, `meeting_link` (Google Meet by default), the prep note in the description, invitations sent.
   - Reply: confirm the time in their time zone, say the invite is on its way.
   - `status: call_booked`, `call_date`, `event_id`.
4. `reply_mode: draft`: don't create the event. Set `draft` (e.g. `2027-01-12 booking Tue 10:00 -> call_booked`) and put "ready to book" with the slot at the top of the report.
No calendar connector: draft the confirmation and list the slot in the report for the owner to add.

### Prep note
Who, company, website, channel, what they want (their words), score and fit reason, questions they asked, 3 questions to ask on the call. Goes in the event description and the report.

### Changes
Reschedule: update the same event (never a second one). Cancel: cancel the event, `status: lost` or back to `replied` if they want another time.

## Sale
Only with the money rules in `guardrails.md` section 3.
1. Match their need to one package by its "Fits when". Two could fit, or none fits exactly: don't send a link. Ask one question to decide, or offer a call.
2. Send: the package name, what's included (one line), the exact price, the exact link, and what happens after they pay (from the profile or FAQ, e.g. "you'll get an onboarding form within a day"). Nothing on what happens after: "<Owner> will be in touch as soon as it comes through."
3. `status: link_sent`, `path: buy`, `package`, `link_sent_date`, `step=0`, `--log "payment link: <package>"`.

### Paid
- A payment email matches them by email (`channels/gmail.md`, Payments), or the owner says so. Never on a name match alone.
- `status: won`, `paid_date`. Reply with a short thank you and the next step from the profile. Put it at the top of the report.
- They say they paid but no payment email shows up: thank them, say <owner> will confirm, and flag it in the report. Don't mark `won` on their word alone if the business has payment emails coming in.

### Problems
Link doesn't work, checkout error, wants an invoice, wants to pay another way, asks for a discount: escalate (`guardrails.md` section 4).
