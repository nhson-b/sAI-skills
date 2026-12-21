# Automation ideas

Goal: for every bottleneck, the best automation for the client. Existing skill if one fits; a new skill if not.

## 1. Match each bottleneck
For each `B#` on the map:
1. **Their own tools first.** Does a tool they already pay for do it (Xero payment reminders, HubSpot sequences, Calendly)? Then it's setup, not a skill: put it under "Not automating" with the setup step. Cheapest win.
2. Read the descriptions of the skills in the catalog (installed skills, plus the skills repo catalog if named in `CLAUDE.md`).
3. **Ready now**: a skill covers it as is, or with setup only. Name the skill and the setup it needs (mailbox, forms, calendar).
4. **Extend**: a skill covers most of it. Name what's missing.
5. **New skill**: nothing covers it. Name it (lowercase, hyphens, generic, not the client's name) and write a brief (`assets/skill-brief.md`).
6. **Don't automate**: needs judgment, relationships or taste the client wants to keep, or the volume is too small. Say why. Suggest AI assist (a draft for a human) instead when it helps.

When a new skill needs data another one already pulls (health alerts on top of reporting data), order it after that one and say so.

Also look past the bottlenecks they named: yellow `manual` boxes are often the biggest win.

## 2. Score
| Field | How |
|---|---|
| Value | Hours a week saved × who's time (owner time counts double), plus revenue effects (faster replies, fewer lost leads, more upsells). Use their numbers. Fill gaps with a labelled `estimate`. |
| Effort | S (setup of a ready skill, under a day), M (extend, or a new skill on known APIs, 2 to 5 days), L (new integrations, unclear data, over a week). |
| Confidence | high (they gave numbers and tools), medium, low (guessing at the process). |
| Dependencies | Access needed: tools, APIs, logins, data. |

Order: quick wins first (high value, S or M effort, high confidence), then the biggest value. The first item should show results in the first 2 weeks.

## 3. Common automations for digital service businesses
Use these as a starting list, not a limit.

| Stage | Bottleneck heard | Automation |
|---|---|---|
| Get leads | "Pipeline is all referrals", "feast or famine" | Outbound on buying signals, cold email, follow-ups |
| Get leads | "We reply to leads days later", "leads slip" | Inbound catch, reply within the hour, qualify, book calls |
| Sell | "Proposals take me a whole day" | Proposal from call notes and a pricing table; discovery call to proposal draft |
| Sell | "No-shows", "chasing for a time" | Booking, reminders, prep notes |
| Onboard | "Onboarding is a mess of emails" | Intake form, kickoff pack, access checklist, welcome sequence, project set up in the PM tool |
| Deliver | "Briefs are unclear" | Brief from the call or form, in the team's template |
| Deliver | "Content takes forever" | First drafts in the client's voice, repurposing one asset into many |
| Deliver | "QA misses things" | Checklists run by AI before hand-off (SEO checks, ad policy, links, brand rules) |
| Report | "Monthly reports eat days" | Pull data from GA4, ads, Search Console; write the commentary; build the deck |
| Get paid | "Chasing invoices" | Invoice reminders, overdue escalation |
| Retain | "We don't know a client is unhappy until they leave" | Health score from email tone, report results and response times; alert the account manager |
| Retain | "We forget to upsell" | Upsell prompts from results and the service menu |
| Ops | "Hiring takes my time" | Job post, CV screening, interview scheduling |
| Ops | "Knowledge is in people's heads" | SOPs from screen recordings or call transcripts; internal Q&A over docs |
| Ops | "I'm the bottleneck on approvals" | Draft-for-approval flows: AI drafts, owner taps approve |

## 4. Blueprint
Fill `assets/blueprint.md`. Every automation points to its `B#` and its evidence timestamp.
