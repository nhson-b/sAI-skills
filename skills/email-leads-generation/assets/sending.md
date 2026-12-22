# Sending settings

Rules: `.claude/skills/email-leads-generation/references/sending-rules.md`.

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
{{filled in by setup: task names and times, or "run by hand"}}
