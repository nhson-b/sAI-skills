# Find leads

Goal: add companies that fit the ideal client and show a hot signal now to `data/leads/leads.csv`.

## Run size: the rule of 100
Volume wins: find `leads_per_day` new leads every day (`data/leads/profile.md`, Lead volume; 100 if it's missing), whatever today's send cap is. Sending stays capped by the Ramp (`sending-rules.md`). Leads past today's cap wait as status `new` and go out on later days, freshest signal first.
- Count today's adds first (`date_found` = today) and find the rest. Already at the target: skip the search and say so.
- Save in batches of about 20 with `scripts/add_leads.py` as you go, so a run that's cut short keeps what it found.
- Run by hand with no number given: `leads_per_day`.
- Countries in `send_countries` first. Other ideal-client markets only to fill the run (they go on `hold`).
- Search budget spent and still short: save what you have, report the gap and which sources ran dry.

## 1. Search
Read only public pages and official APIs. Never log in to LinkedIn or use an account there. Its public, logged-out job search (`scripts/linkedin_jobs.py`, through Obscura, capped) is the first source for hiring signals; a sign-in wall means skip it for the run. If a site blocks bots, note it and move on.

### Web search and opening pages
Use whichever web tool fits. Blocked, a captcha, an empty page or thin results: switch to Obscura right away (https://github.com/h4ckf0r0day/obscura, a headless browser, default build):
```
python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/web_search.py 'hiring "data analyst" Leeds' --max 10
OB=$(python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/web_search.py --print-obscura)   # path to the binary; downloads it on first use
$OB fetch <url> --wait-until networkidle0 --timeout 40 --dump text    # open a result
```
- `web_search.py` renders Brave Search, then Bing, and prints one JSON line per query (title, url, snippet). Exit 4: every query failed, so use the built-in web search.
- Obscura runs the page's JavaScript, so it sees job lists, team pages and contact details that a plain fetch misses.
- Default build only. Never `--stealth` or a proxy to get past a bot check. Obscura is blocked too: note it and use another source.

### Job boards (for hiring signals, no account needed)
1. LinkedIn first, every run (public job search, logged out):
   ```
   python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/linkedin_jobs.py --query "<role>" --query "<role>" --location "<country>" --days 30 > /tmp/linkedin.json
   ```
   Roles from the hiring signal in `data/leads/profile.md`, locations from `send_countries` first. About 60 jobs a page, at most `--max-pages` loads a run (default 15), `--pause` seconds apart (default 6). Output: one object per company with its roles, dates and job URLs (the job URL is the `signal_url`). No company website on the cards: find it from the company name. A sign-in wall or block stops it for the run; go on with the sources below. Exit 4: nothing found.
2. Workable: `https://jobs.workable.com/search?query=<role or business type>&location=<country>`.
3. Greenhouse, Lever, Ashby: find a company's board with web search (`site:job-boards.greenhouse.io <business type> <role>`, `site:jobs.lever.co ...`, `site:jobs.ashbyhq.com ...`), then read its public API for every open role with dates:
   - Greenhouse: `https://boards-api.greenhouse.io/v1/boards/<company>/jobs`
   - Lever: `https://api.lever.co/v0/postings/<company>?mode=json`
   - Ashby: `https://api.ashbyhq.com/posting-api/job-board/<company>`
   Several open roles at once is a stronger signal.
- Skip recruitment agencies and ads "on behalf of a client". The hiring company must be named.

### Web search
Use each signal's queries from `data/leads/profile.md`. Swap in each sub-type and market from the ideal client.
Also good: indexed public LinkedIn posts, trade press (client wins, acquisitions, new offices), directories, company careers pages.

Prefer signals from the last 30 days. Older than 90 days: drop.

## 2. Verify
Keep a lead only if all are true:
- It fits the ideal client (type, size, market).
- You opened the source page and it says what you claim. Its URL goes in `signal_url`.
- The company website exists.
- It has a published email we can write to (rules below). Check this early, before the size and the decision maker: no email, not a lead, so don't save it and don't count it toward `leads_per_day`.
- While the job ad is open, save the job title in `role` and 2 to 4 repeatable tasks from it in `role_tasks`, close to the ad's own words, separated by `; `. The first email and the teardown are built on these, and ads get taken down.
- Size checked (LinkedIn size band, team page, job ads). Note the source in `notes`. Can't find it: `unknown`.

**Find the emails with the shared script, never a crawler of your own.** Run it on every candidate, with the job ad's URL in `signal_url`:
```
python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/find_emails.py candidates.json --out emails.jsonl
```
It reads the whole site (careers, terms and privacy pages too, not only contact and about) and the job ad, drops inboxes that aren't for outreach, and checks the domain receives mail.
- Read each email's `context` before using it: it says what the inbox is for.
- `site_ok: false`: the saved domain is probably wrong, or the site blocks us. Search for the company's real website and run the script on that before dropping the lead.
- No email with `site_ok: true`: drop the lead.
- Cut short: run it again with the same `--out`.

Then find the decision maker (title from the profile) on the company site or by public search.
- Never guess names or emails. No decision maker found: leave the name fields empty. No email found: drop the lead.
- **Look for a named person's address first**: the job ad's contact, team page, press page, then the founder's name plus the domain in web search. A shared inbox (hello@, info@) is the fallback, and careers@ or jobs@ the last resort. Named addresses are emailed first.
- Record only an email published on the company's own site or in its own job ad. Put that page in `email_source`.
- **Where the inbox is counts, not where the job is.** A foreign company with one local job ad often has only a head-office inbox abroad. Outside `send_countries`: save the lead with `status: hold` and say why in `notes`.
- Not for outreach: privacy, legal, complaints, customer support and press inboxes. Only one of those published counts as no email: drop the lead.
- A licensed data tool the user has (Hunter, Apollo and the like) is fine too. Name it in `email_source`.

Then look for a public WhatsApp number (first) or phone number, for calls and WhatsApp messages. A minute or two per lead, no more.
- Optional, not a filter. No number found: leave it empty and keep the lead. Never drop or down-score a lead for it.
- Where to look: contact page, footer, a "Chat on WhatsApp" button or `wa.me/` / `api.whatsapp.com/send?phone=` link, Google Business Profile, the company's public Facebook or Instagram page.
- `contact_whatsapp`: only a number clearly on WhatsApp (wa.me link, WhatsApp button or icon, or the page says so). The decision maker's own number first, company number as fallback.
- `contact_phone`: a published business number not marked as WhatsApp. Skip it if it's the same as `contact_whatsapp`.
- International format, no spaces: `+447700900123`. The page goes in `phone_source`.
- Never guess a number or take one from a data broker or leaked list. A licensed data tool the user has is fine; name it in `phone_source`.

## 3. Score
Deeper scoring and signal advice: `prospecting/GUIDE.md` (Phase 3 and 4) and `prospecting/references/`.
- `hot`: fits + signal from the last 30 days + decision maker found.
- `warm`: fits + older or softer signal, or no decision maker yet.
- `cold`: loose fit or weak signal. Save only if the run is short.
- Skip: outside the ideal client, closed, or the signal can't be confirmed.

`confidence`: `high` = two independent sources, `medium` = one credible source, `low` = unclear.

## 4. Save
Write a JSON array to a scratch file, one object per lead:

```json
{
  "score": "hot",
  "confidence": "medium",
  "company": "Example Digital",
  "website": "https://exampledigital.com",
  "service_type": "SEO",
  "company_size": "11-50",
  "country": "UK",
  "signal_type": "hiring",
  "signal": "Hiring an automation specialist to speed up client reporting",
  "signal_url": "https://...",
  "signal_date": "2027-01-10",
  "role": "Automation Specialist",
  "role_tasks": "pull weekly numbers from 6 ad accounts into client reports; chase account managers for updates; keep the CRM clean",
  "contact_name": "",
  "contact_title": "",
  "contact_linkedin": "",
  "contact_email": "hello@exampledigital.com",
  "email_source": "https://exampledigital.com/contact",
  "contact_whatsapp": "",
  "contact_phone": "",
  "phone_source": "",
  "notes": ""
}
```

Required: `score`, `company`, `website`, `signal_type`, `signal`, `signal_url`, `contact_email`, `email_source`. `signal_type` must be a slug from `data/leads/profile.md`. `contact_whatsapp` or `contact_phone` needs `phone_source`.

```
python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/add_leads.py <file.json>
```
It dedupes by website domain, sets `date_found` and `status: new`, and appends to `data/leads/leads.csv`.

## 5. Report
- The script's summary line.
- Top 3 hot leads, one line each on why to contact them first.
- How many companies were dropped for having no email.
- How many leads got a WhatsApp number and how many a phone number.
- Signal types that found nothing, so the queries can improve.

## Status values
`new` > `drafted` > `contacted` > `replied` (any reply) or `interested` (wants to talk) > `time_asked` > `call_booked` > `won` / `lost` / `not_a_fit` / `do_not_contact`.
`interested`, `time_asked` and `call_booked` are handled by `interested-leads.md` and `booking.md`, in this same table. `origin` is `outbound` here, `inbound` for leads who emailed first.
`hold`: drafted but not sendable yet (country not in `send_countries`).
