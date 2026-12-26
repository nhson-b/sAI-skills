# Sending rules

Every stage that sends follows these. `data/leads/sending.md` holds the settings.

## The switch
Send only if `status: on` and these are filled: `from_account`, `gmail_connector`, `sender_name`, `send_countries`, `opt_out_line`, `warmup_start`. `postal_address` may be empty (see Countries).
With `mailbox_type: domain`, `scripts/check_domain.py <domain>` must also pass (all OK). Run it before the first send and whenever bounces rise.
Otherwise: draft, don't send, and say what's missing.

## Ramp (warm-up)
The ramp caps first emails: the new companies emailed per day. Follow-ups are outside it: each company gets at most `max_step` emails, and every follow-up goes out the day it's due. Today's cap comes from days since `warmup_start`:

| Step | Days since `warmup_start` | First emails per day |
|---|---|---|
| 1 | 0 to 13 | 2 |
| 2 | 14 to 20 | 5 |
| 3 | 21 and later | 10 |

- The owner chose other dates: a `ramp` line in `data/leads/sending.md` (`YYYY-MM-DD=cap, ...`) replaces this table for that mailbox. Only the owner's clear yes changes it.
- Count today's first emails: outbound leads with `step` = `1` and `last_contacted` = today. Follow-ups and replies to interested leads (`interested-leads.md`) don't count.
- `scripts/plan_today.py` does this count and picks the new leads for the free slots. Trust its numbers over a count by hand.
- Follow-ups never use a slot. With `max_step: 2` a mailbox sends about twice the ramp in total (4, then 10, then 20 a day), so watch bounces and Gmail warnings when a step starts.
- On the first day of a new step, check before sending: search the mailbox for bounces (`from:mailer-daemon newer_than:7d`) and Gmail warnings. No stop rule hit (below) and no warning: move up. Otherwise stay on the previous cap, report it, recheck tomorrow.
- 10 first emails a day is the ceiling per mailbox. More volume means more mailboxes on a secondary domain, each with its own ramp.

## Every send
- Only from `from_account`, through `gmail_connector`. Never any other connected mailbox.
- Plain text. No links, images or attachments. No open or click tracking.
- At least 2 minutes between sends.
- One contact per company. Never the same step twice.
- Ends with `sender_name` (two lines), `opt_out_line`, and `postal_address` if set.
- After each send, update the lead row and log `Sent:` under the draft.

## Never send to
- A lead whose `country` isn't in `send_countries`.
- Status `hold`, `replied`, `interested`, `time_asked`, `call_booked`, `do_not_contact`, `not_a_fit`, `lost`, `spam` or `won`. (`interested` onwards are handled by `interested-leads.md`. This is about cold emails: answering a message they sent us follows `follow-ups.md`.)
- Countries that need prior consent for B2B email (for example Germany, Italy).
- UK sole traders and partnerships (they count as individuals).

## Countries
- US (CAN-SPAM) and Canada (CASL) need a postal address in every email. Canada also needs consent or a clear business reason.
- UK, Australia, New Zealand: B2B to a company address is fine with a clear sender and a working opt-out.
- EU: check the country first. Some allow B2B with an opt-out, some need consent.
- Not legal advice. When unsure about a country, leave it out of `send_countries`.

## Stop rules
- Gmail error, a Gmail warning, or bounces above 2%: stop sending, set `status: off`, report.
- Bounces are measured over the last 50 sends. At low volume one bounce already reads as more than 2%, so with fewer than 100 sends in total the limit is 2 bounces in the last 50. A single bounce: close that lead, report it, keep sending.
- Opt-out requests are honored at once: `do_not_contact`, forever.

## Deliverability basics
More depth: `cold-email/references/deliverability.md` and `sending-ops.md`. Compliance detail: `prospecting/references/compliance.md`.
- Dedicated mailbox, never a personal or main business inbox.
- Free Gmail is fine to start. A secondary domain with SPF, DKIM and DMARC (`domain-setup.md`) is safer and scales to more mailboxes.
- Send only to emails published by the company or from a licensed tool. Guessed addresses bounce.
- Change volume slowly. Sudden jumps get flagged.
