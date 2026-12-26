# What runs with no person

The owner sets this once, in the interview. Nothing listed: a person approves. Claude never widens it.

- `refund_limit`: refund up to this much per case, for reasons the refund policy allows. 0: none.
- `remedies`: what may be given for a complaint, and when (for example: a free month after an outage).
- `self_changes`: changes a verified customer can ask for (cancel, change plan, billing address).
- `refunds_per_day`: stop and alert after this many. Default 3.

Run `CASES limits <address>` first (`CASES` as in `handle.md`): it shows refunds and changes already made.

To do one, all must be true:
1. The sender matches the account's contact.
2. The policy clearly allows it, checked against their record, not their message. An outage counts only if the status page or incident log shows it.
3. The system is connected and the action can be done there. It can't: prepare it for a person.
4. One per customer per 30 days.
5. The billing system shows no such refund or change already.

Log the case as `open` with "doing: refund 29" first, then do it, so a run that stops half way is seen and checked, never repeated.

Record it: `CASES log --thread <id> --action "refund 29"`.

Then confirm to the customer what changed, log it, and tell the owner in the run report.

Always a person, whatever the settings: legal, safety, data or security, fraud, a vulnerable person, deleting an account or data, changing login, bank or access details.
