# Onboarding

Goal: a new client knows what happens next, gives you everything you need in the first week, and sees progress in 30 days.

## 1. Start (when a lead is won)
```
python .claude/skills/client-onboarding/scripts/new_client.py "<Client name>" --service "<service>"
```
It creates `clients/<client>/` from `assets/client/` and sets the lead to `won` in `clients/inbound.csv`.
Then fill each file from what's already known: the inquiry, call notes, the profile's onboarding steps for that service. Never ask the client for something you already have.

## 2. The pack
- **`welcome.md`**: the welcome email. Thanks, what happens in the next 7 days with dates, what you need from them (link the intake questions), who their contact is. Draft for a person to send, unless `reply_mode: send` and the profile says welcome emails can go out.
- **`intake.md`**: only the questions still open. Group by topic, max 10. Each question says why you need it.
- **`access.md`**: the accounts and assets you need for this service (see Access by service), how to grant each one safely, and a status column.
- **`kickoff.md`**: the kickoff call agenda (45 to 60 minutes): goals and how success is measured, what was learned so far, gaps from intake, the 30-day plan, who does what, next meeting.
- **`plan-30-days.md`**: week by week. Week 1 setup and access, week 2 audit or first deliverable, weeks 3 and 4 first results and a check-in. Real dates.
- **`onboarding.md`**: the checklist with an owner and a due date per item. The single place to see where things stand. Write each due date as `YYYY-MM-DD` (a note after it is fine) so `scripts/due.py` can track it.

## 3. Track (every run, for each open client)
- Run `scripts/due.py` for overdue items, then read `onboarding.md`. Check the inbox for the client's answers and access confirmations. Tick what arrived, note what's still open.
- Nudge what's overdue: one friendly email per client listing what's still open, at most every 2 business days. Draft or send per `reply_mode`.
- Kickoff in the next 2 days: a prep note in the report (agenda, open items, what to decide).
- Everything ticked: `Status: onboarded` at the top of `onboarding.md`, and say so in the report.
- Stuck more than 7 days on the same item: flag it for a person, don't nudge again.

## Safe access
- Never ask for passwords by email or chat. Never write a password into any file.
- Ask the client to add your business account as a user, partner or manager (most ad, analytics, social and website platforms support this).
- Where a platform has no user roles, use a password manager share (1Password, Bitwarden) and say so in `access.md`.

## Access by service (starting lists; the profile overrides)
- **Paid ads**: Google Ads (manager account link), Meta Business Manager (partner access), LinkedIn Campaign Manager, Google Analytics, Google Tag Manager, landing page CMS.
- **SEO**: Google Search Console, Google Analytics, CMS (editor role), domain DNS for verification, any rank tracker.
- **Social media**: Meta Business Suite (partner), LinkedIn page admin, TikTok Business Center, brand assets and guidelines, content approval contact.
- **Web design and development**: domain registrar or DNS, hosting, CMS admin, code repository, brand assets, copy, analytics.
- **Email marketing**: email platform (user seat), domain DNS for SPF, DKIM and DMARC, lists and consent source, brand assets.
- **Content and PR**: brand voice, past content, approvers, media list, spokesperson details, embargo rules.
- **Branding and creative**: current brand assets, competitors they like and dislike, decision maker, file formats needed.
- **AI and automation**: tool list and logins via user seats, one real example of each process to automate, data owner, security or compliance rules.

## Report
Per open client: status, what arrived, what's missing, the next action and date.
