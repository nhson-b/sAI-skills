# Leads profile

Filled in during setup. Every stage reads this file.

## Business
- Name: {{business name}}
- What we do, for whom: {{one line}}
- Calls with leads: {{who takes them}}

## Offer
- First step with a new client: {{e.g. a free 20-minute audit call}}
- Services: {{service: typical price range, or "on request"}}
- Proof: {{real results or case studies, or "none yet"}}

## Ideal client
- Type: {{type of business}}
  - {{sub-type}}
- Size: {{e.g. 11 to 200 employees}}
- Markets: {{countries}}
- Decision maker: {{e.g. founder, CEO, managing director}}
- Instant no: {{what's never a fit}}

## Hot signals
One line per signal, format "- `slug`: what it looks like. Queries: ...". `scripts/add_leads.py` accepts only these slugs.

- `{{signal_slug}}`: {{what it looks like}}. Queries: {{2 or 3 search queries}}

## Lead volume
- leads_per_day: 100 (the rule of 100: new leads found every day, whatever the send cap; the backlog waits as status `new`)

## Voice
- {{e.g. casual but professional, short sentences, no em dashes, no hype}}

## Replies to interested leads
- reply_mode: send
- business hours: {{e.g. Mon to Fri 9:00 to 17:30}}, time zone {{zone}}
- public prices: {{prices that may be quoted, or "none"}}
- other_replies: draft (objections, referrals, "not now", price questions. `send`: answered without asking)
- price_answer: {{how pricing works, in the owner's words, or "none"}}
- inquiry inbox: {{address, or "none"}} (connector: {{name, or "not connected"}})
- inbox_query: {{Gmail search that finds inquiries, or "none"}}

## Calls
- calendar: {{calendar id or owner's email}} (connector: {{Google Calendar connector name, or "not connected"}})
- call_length: 30 minutes (default when the lead doesn't choose; they can pick 30 or 60)
- meeting_link: Google Meet
