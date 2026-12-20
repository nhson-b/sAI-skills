# Gmail

The business inbox leads write to, and where most form tools send their notifications. Uses the Gmail connector named in `inbound/switch.md` (`gmail_connector`). Never any other Gmail account.

## Catch
1. Search threads with `inquiry_query`, limited to messages since the run's start point (add `after:<unix seconds>` or `newer_than:2d` and filter by date yourself).
2. If `form_notification_query` isn't "none", search it the same way. A form notification is sent by the form tool, not by the lead: take the lead's name, email, phone and message from the email body. Their address is in the body, not in From. Reply-To often holds it too.
3. For known open leads, also read each lead's own `thread` for new messages since `last_inbound`. A reply in an existing thread may not match `inquiry_query`.
4. Skip messages sent by the business itself (`from:me`, the owner, team addresses).

## Reply
- Reply in the same thread with the connector's reply tool, so it lands in their conversation.
- Form notifications: don't reply to the notification. Send a new email to the lead's address, subject `Re: your enquiry to <business>` (or what they wrote about), and save that thread id in `thread`.
- Plain text, no images or tracking.
- `reply_mode: draft` or a guardrail says draft: create a Gmail draft in the thread instead, and list it in the report.

## Owner alert
The escalation email goes from this account to `owner_notify` (`guardrails.md` section 4).

## Payments
If the payment provider emails the business on each payment (Stripe "Payment received", PayPal "You've got money"), search for those since the last run and match them to `link_sent` rows by the buyer's email or name. Matched: `won` (`close.md`).
