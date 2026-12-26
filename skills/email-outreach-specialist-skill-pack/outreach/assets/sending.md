# Sending settings

Rules: `.claude/skills/email-outreach-specialist-skill-pack/outreach/references/sending-rules.md`.

status: on
mailbox_type: {{gmail or domain}}
domain: {{sending domain, empty for gmail}}
from_account: {{dedicated sending address}}
gmail_connector: {{connector name and tool prefix}}
sender_name: {{first name}}, {{business name}}
postal_address:
send_countries: {{countries}}
opt_out_line: Not relevant? Reply "unsubscribe" and I won't email again.
warmup_start: {{YYYY-MM-DD, the first send day}}
max_step: 2

## Schedule
{{filled in by setup step 8: the 4 tasks with their times, or "run by hand (asked <date>)"}}
