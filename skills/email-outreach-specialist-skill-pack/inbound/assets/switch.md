# Inbound switch

Rules: `.claude/skills/email-outreach-specialist-skill-pack/inbound/references/guardrails.md`.

status: on
reply_mode: send
max_sends_per_run: 30
owner_notify: {{owner email for escalation alerts}}

## Gmail
gmail: {{on or off}}
gmail_account: {{the business inbox leads write to}}
gmail_connector: {{connector name and tool prefix}}
inquiry_query: {{Gmail search that finds new inquiries, e.g. to:hello@acme.com -from:me -category:promotions}}
payment_query: {{Gmail search for payment emails, e.g. from:notifications@stripe.com subject:"Payment", or "none"}}
form_notification_query: {{Gmail search for form notification emails, e.g. from:wordpress@acme.com subject:"New submission", or "none"}}

## Forms
forms: {{on or off}}
forms_provider: {{typeform, tally or gsheet}}
form_ids: {{typeform or tally: comma separated; gsheet: leave empty}}
forms_credential: {{"network secret for api.typeform.com" / "api.tally.so", or "env FORMS_TOKEN"; gsheet: the Google Drive connector name}}
sheet_id: {{gsheet only: Drive file id of the form's response sheet}}
sheet_last_row: {{gsheet only: last response row handled, set by every run; 0 at the start}}
sheet_date_order: {{gsheet only: dmy or mdy}}
sheet_timezone: {{gsheet only: e.g. Europe/London}}

## WhatsApp
whatsapp: {{on or off}}
whatsapp_provider: twilio
twilio_account_sid: {{AC...}}
whatsapp_from: {{whatsapp:+447700900000}}
whatsapp_followup_template: {{approved Twilio Content SID (HX...), or "none"}}
whatsapp_credential: {{"network secret for api.twilio.com" or "env TWILIO_AUTH_TOKEN"}}

## Last run
last_run: {{ISO timestamp, set by every run}}
run_lock:

## Schedule
{{filled in by setup: task name and times, or "run by hand"}}
