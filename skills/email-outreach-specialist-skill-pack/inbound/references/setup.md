# Setup

Goal: interview the business, fill `inbound/profile.md` and `inbound/switch.md`, connect the channels, test them, then put it on a schedule.
Whoever is in the chat may be the business owner or someone setting it up for them. Ask on the owner's behalf either way.

## Rules
- Before asking, read what the project already has (`CLAUDE.md`, a `context/` folder, a README, the website). Prefill from it and ask only to confirm or fill gaps. Never ask twice for something written down.
- As few messages as possible: `README.md` in the skill's main folder, steps 2 to 4. The "Ask" lists below are what the files need. Fill them from the project and the website first, suggest the rest, and ask only what's left, all together.
- Write each file as soon as its answers are in.
- "Not sure" and "none yet" are fine. Write them as such. Never invent prices, links, FAQ answers or results.
- Autopilot is the default: `status: on`, `reply_mode: send`. Say so clearly, and that `status: off` pauses everything and `reply_mode: draft` makes every reply wait for approval.

## 1. Create the folder
Copy from this part's `assets/` into `inbound/`: `profile.md`, `switch.md`, `leads.csv`, `sent-log.csv`. Create `inbound/drafts/`.

## 2. The business
Ask: business name, what you do and for whom (one line), website, owner name and the email for "needs you" alerts, how messages should be signed, business hours, days off and time zone, and the latest time the owner can still answer an escalation the same day (default 2 hours before closing).
Write Business, and `owner_notify` in the switch.

## 3. Where leads come from
Ask: "Where do new leads reach you today? Email, a website form, WhatsApp, DMs, calls?" And: "Roughly how many a week, and what happens to them now?" (this is the before-picture for the report later).
- Email: which inbox? Turn `gmail: on`.
- Website form: which tool? Typeform or Tally: offer the direct API (`channels/forms.md`). Google Forms: the linked Sheet route (`channels/forms.md`, Google Forms), since its email alerts have no answers in them. Anything else: does it email the inbox on each submission, with the answers in the email? Then it goes through Gmail with `form_notification_query`. If it doesn't email anyone, ask them to turn notifications on in the form tool.
- WhatsApp: explain the Twilio route and its approval time and costs (`channels/whatsapp.md`). Set it to `off` until the sender is approved; Gmail and forms can go live today.
- Social DMs (Instagram, Facebook, LinkedIn): not in this version. Tell them so. If those DMs matter, suggest an auto-reply there pointing to the form or WhatsApp.
- Phone calls: not handled. Same suggestion.

## 4. What they sell
Ask:
- "Which services can someone buy straight away, at a fixed price, without a call?" For each: name, what's included in one line, exact price with currency, payment link (Stripe Payment Link, PayPal, Lemon Squeezy, any checkout URL), and who it suits.
  Check each link opens: open it with Obscura (`obscura fetch <url> --dump text`; https://github.com/h4ckf0r0day/obscura, default build), the built-in fetch only as fallback. A 200 or a checkout page is fine. A broken link is never written.
  None: fine. Packages stays empty and every buyer goes to a call. Say so.
- "What's custom or quoted only after a call?"
- "When should someone go to a call rather than buy?" (budget, scope, number of services). Write "Which path".
- "When someone pays, what happens next?" (onboarding form, kickoff email). Add to FAQ.
- "Does the payment provider email you on each payment?" If yes, write a Gmail search for those emails to `payment_query` (e.g. `from:notifications@stripe.com subject:"Payment"`) and test it on the last few payments. No: `payment_query: none`; `won` then comes only from the owner.

## 5. Calls
Ask: do you have a booking page (Calendly, Cal.com, Google appointment schedule)? Yes: `booking_method: link`, the URL. No: `booking_method: ask`, and calls are booked in Google Calendar from the times the lead gives.
Either way: connect the Google Calendar connector for the calendar calls go in (needed to see bookings or create them), call length, video link, who takes the calls.

## 6. Fit
Ask: who's a great client (type, size, budget, location)? What's an instant no? The 1 or 2 questions you always ask before quoting?

## 7. FAQ
Ask for the 5 to 10 questions leads ask most, with the answer they'd give. Offer to draft them from the website, then have the owner approve each one before it's written. Common ones: timeline, process, what's included, revisions, where they're based, who they've worked with (only real ones).

## 8. Escalations and voice
- Show the built-in escalation list (`guardrails.md` section 4). Ask: "Anything else that should always come to you?"
- Voice: how should replies sound? Words to avoid? Languages? Default: friendly, short sentences, no em dashes, no hype.

## 9. Connect and test
For each channel that's on:
- **Gmail**: connect the business inbox as a Gmail connector. Write `gmail_account`, `gmail_connector`. Build `inquiry_query` with the owner: run it, show the last 10 matches, adjust until it finds enquiries and nothing else. Same for `form_notification_query`.
- **Forms**: Typeform or Tally: save the token as a network secret for the host (or env `FORMS_TOKEN`), then run `fetch_forms.py` with a `--since` a week back. Google Forms: link the Sheet, connect Google Drive, find `sheet_id`, then run the download and `sheet_rows.py --after-row 0`. Show what it found.
- **WhatsApp** (once approved): save the Twilio credential, run `whatsapp.py inbox` for the last day, and send one test message to the owner's own WhatsApp after they message the number first.
- **Calendar**: list next week's events to check the connector works.

Recommend `reply_mode: draft` for the first week or two: the owner sees every reply before it goes, then switches to `send`. It's their call; autopilot from day 1 is supported.

Then a dry run: set `status: off`, run the full run (`run.md`) on the last 3 days of leads. Everything is drafted, nothing sent. Show the owner the drafts. Fix the profile where a draft is wrong. Then set `status: on`.
The dry run catches the last 3 days' leads into the table. Old ones the owner already handled: mark `skip` before going live, so autopilot doesn't reply to them twice.

## 10. Scheduled task (automatic)
Setup creates it itself, once the dry run in step 9 looks right to the owner. Say so at the start of the questions; "no schedule" skips it. Speed is the point. A lead answered in an hour is far more likely to book than one answered tomorrow.

| Task | When | What |
|---|---|---|
| Inbound run | hourly, business hours, at a minute off the hour (e.g. :07). Plus one run at the start of the day to catch the night. | the full run (`run.md`) |

- One task only, so runs never overlap (they all write the table). Hourly is usually the shortest interval a scheduler allows.
- Weekends: ask in step 2, with the business hours. Leads come in on weekends too; replying then is an edge.

Create it:
1. The project must be a private git repo with this skill committed at `.claude/skills/email-outreach-specialist-skill-pack/`. Each run clones it, works, commits `inbound/` and pushes. Check first.
2. Create the task with the scheduling tool this environment offers (a scheduled-task or trigger tool, or the `/schedule` command), using the prompt in `scheduling.md`, filled in. Only a tool whose tasks survive the session counts.
3. Connectors for the task: the business Gmail and Google Calendar, plus Google Drive for a Google Forms sheet. Credentials for Twilio and the form tool must be on the task's cloud environment as network secrets.
4. If Claude can't attach connectors or the environment to the task, tell the owner exactly what to add.
5. No suitable scheduling tool: give the filled prompt and times to paste into their scheduler, and save them to `inbound/schedule-prompt.md`.
6. Write the schedule into `inbound/switch.md` under "Schedule".

They said no: write "Schedule: run by hand". They can say "schedule inbound leads management" later.

## 11. Wrap up
Show the filled files for a quick check. List what's still missing (connectors, the WhatsApp approval, packages without links) and when the first live run is.
