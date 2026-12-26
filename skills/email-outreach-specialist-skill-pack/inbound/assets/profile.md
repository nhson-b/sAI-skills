# Inbound profile

Filled in during setup. Every step reads this file. The skill answers leads only from what's written here and on the website.

## Business
- Name: {{business name}}
- What we do, for whom: {{one line}}
- Website: {{url}}
- Owner: {{name}}, {{email for escalations}}
- Signs messages as: {{e.g. "Anna, Acme Studio" or "The Acme team"}}
- Business hours: {{e.g. Mon to Fri 9:00 to 18:00}}, time zone {{IANA zone, e.g. Europe/London}}
- Days off: {{e.g. sat,sun}}
- Same-day cutoff: {{e.g. 16:00: after this, holding replies promise the next business day}}

## Packages
Only these can be sold by message. Price and link are copied exactly, never changed.

| Package | What's included | Price | Payment link | Fits when |
|---|---|---|---|---|
| {{name}} | {{scope in one line}} | {{exact price and currency}} | {{https://buy.stripe.com/...}} | {{who it suits, e.g. "single-page site, has copy ready"}} |

Anything else they offer (custom work, retainers): {{"call only" or a line on how it's quoted}}

## Which path
- Push to a call when: {{e.g. custom scope, budget over X, more than one service, they ask for a call}}
- Send the payment link when: {{e.g. they want exactly one package and ask how to start or how to pay}}
- Unsure: offer both in one line ("happy to jump on a quick call, or if <package> is what you need you can start here").

## Calls
- booking_method: {{link or ask}} (link: send the booking page; ask: ask for their times and book in Google Calendar)
- booking_link: {{Calendly / Cal.com / Google booking page URL, or "none"}}
- calendar: {{calendar id or owner's email}} (connector: {{Google Calendar connector name, or "not connected"}})
- call_length: {{30 minutes}}
- meeting_link: {{Google Meet, or a fixed Zoom link}}
- Calls are with: {{who takes them}}

## Fit
- Good fit: {{type of client, size, budget, location}}
- Instant no: {{what's never a fit, e.g. budget under X, services we don't do}}
- Qualifying questions (ask at most 2, only what you can't tell from their message):
  1. {{e.g. What's your timeline?}}
  2. {{e.g. Roughly what budget do you have in mind?}}

## FAQ
Approved answers. Use them as written; reword only for flow.

- Q: {{e.g. How long does a website take?}}
  A: {{e.g. 3 to 4 weeks from kickoff for most sites.}}

## Always escalate
On top of the built-in list in the skill's guardrails:
- {{e.g. anything about an existing project, partnership or reseller requests}}

## Voice
- {{e.g. friendly, short sentences, no em dashes, no hype, first names}}
- Languages: {{e.g. English; reply in the lead's language if it's one of these, else English}}
