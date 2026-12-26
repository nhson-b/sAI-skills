# Gmail

The business inbox leads write to, and where most form tools send their notifications. Uses the Gmail connector named in `inbound/switch.md` (`gmail_connector`). Never any other Gmail account.

## Catch
1. Search threads with `inquiry_query`, limited to messages since the run's start point (add `after:<unix seconds>` or `newer_than:2d` and filter by date yourself).
2. If `form_notification_query` isn't "none", search it the same way. A form notification is sent by the form tool, not by the lead: take the lead's name, email, phone and message from the email body. Their address is in the body, not in From. Reply-To often holds it too.
3. For known open leads, also read each lead's own `thread` for new messages since the run's start point, from them and from the business. A reply in an existing thread may not match `inquiry_query`.
4. Messages sent by the business itself (`from:me`, the owner, team addresses) are not leads. But in a known lead's thread they matter:
   - Row has a pending `draft`: a message from the business after the draft date means the owner sent it (or wrote their own). Update the row (`respond.md` section 4).
   - Row is `escalated`: a message from the business after the holding reply means the owner answered. Leave `escalated` (`guardrails.md` section 4).
   - Any other open row: a message from the business that the skill didn't send (not in `inbound/sent-log.csv`) means the owner replied by hand. Set `last_outbound` to its time, and the status that matches what they said.
5. Email from co-workers, employees, suppliers or anyone else in the company is not a lead: don't add it, answer it or draft for it. `data/email/profile.md` exists: the inbox part of this skill handles that mail, and everyone in its People table marked `team`, `client` or `supplier` is skipped here.

## Reply
- Reply in the same thread with the connector's reply tool, so it lands in their conversation.
- Form notifications: don't reply to the notification. Send a new email to the lead's address, subject `Re: your enquiry to <business>` (or what they wrote about), and save that thread id in `thread`.
- Plain text, no images or tracking.
- `reply_mode: draft` or a guardrail says draft: create a Gmail draft in the thread instead, and list it in the report.

## Owner alert
The escalation email goes from this account to `owner_notify` (`guardrails.md` section 4).

## Payments
If `payment_query` in `inbound/switch.md` isn't "none" (e.g. `from:notifications@stripe.com subject:"Payment"`), search it since the last run. For each payment email:
- The buyer's email in it matches a `link_sent` row's `email`, and the amount matches that row's package price (when the email shows one): `won` (`close.md`, Paid).
- Only the name matches, or the amount differs, or the email matches no row: don't mark anything. List it in the report as "possible payment, please confirm" with the buyer details.
