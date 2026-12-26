# Sending from your own domain

For users who chose option B in setup: they own a domain (or will buy one) and send from a mailbox on it.

## Which domain
- Use a secondary domain, never the main business domain. If cold email gets flagged, the main domain's normal mail stays safe.
- Pick a close variant of the brand: `get<brand>.com`, `<brand>hq.com`, `try<brand>.com`. Point its website at the main site.
- A domain bought today is new to mail servers. It warms up like a new mailbox (see `sending-rules.md`, Ramp).

## The mailbox
The sending mailbox must be one Claude can send from through a connector:
- **Google Workspace** on the domain: connects as a normal Gmail connector. Recommended.
- **Microsoft 365**: works only if an Outlook or Microsoft 365 connector that can send mail is connected. If not, suggest Google Workspace for the sending domain.
- Any other host (cPanel mail, Zoho and so on): no connector here can send through it. Suggest Google Workspace for the sending domain.

## DNS records
Ask where the domain is managed (the registrar or DNS host: Namecheap, GoDaddy, Cloudflare and so on). Give exact steps for that host if asked.

| Record | Where | What it does |
|---|---|---|
| MX | the domain | Lets it receive mail, so replies and bounces arrive. Set by the mail provider. |
| SPF | TXT on the domain | Says which servers may send for the domain. Google: `v=spf1 include:_spf.google.com ~all`. One SPF record only. |
| DKIM | TXT at `<selector>._domainkey` | Signs each email. Generate it in the provider's admin (Google Admin: Apps, Gmail, Authenticate email), add the record, then click "Start authentication". |
| DMARC | TXT at `_dmarc` | Tells receivers what to do with failures. Start with `v=DMARC1; p=none; rua=mailto:<an inbox you read>`. |

Records can take up to a few hours to show up.

## Check it
```
python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/check_domain.py <domain>
```
- Every line must say OK before sending. The script reads public DNS, so it needs web access.
- DKIM uses selector `google` by default (Workspace), and `selector1`/`selector2` (Microsoft 365). Pass `--selector <name>` for others.
- No script access? Check the same four records with a public tool such as MXToolbox and read the results to the user.

## Then
- Connect the mailbox as a connector, fill `from_account`, `gmail_connector` and `domain` in `data/leads/sending.md`.
- `warmup_start` = the first send day. Same ramp as any new mailbox.
- More volume later: add more mailboxes on the same domain, each with its own ramp, rather than pushing one past 10 a day.
