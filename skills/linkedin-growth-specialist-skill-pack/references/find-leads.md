# Find leads

A lead here is a company with a signal and a buyer to message. No email needed.

1. Count today's adds (`date_found` = today). At `leads_per_day`: stop.
2. LinkedIn's public job search, the only job source:
   `python .claude/skills/linkedin-growth-specialist-skill-pack/scripts/linkedin_jobs.py --query "<role>" --location "<country>" --days 30`
   - Queries and countries from the profile. Rotate: a different set of roles and cities each day, or the same companies come back. Capped by the script. A sign-in wall or block: stop for this run.
3. Keep companies that fit the ideal client. Skip recruiters and ads "on behalf of a client".
4. Name the buyer: the company's own site (team, about, footer), or its public LinkedIn company page.
5. Their profile URL, in this order:
   - a `linkedin.com/in/` link on the company's own team, about or footer (most reliable);
   - the company's public LinkedIn page, logged out: `li.py profiles` reads it with Obscura and saves the link that matches the name.
   - Never open the profile page. Not found (common): keep the lead, leave `profile_url` empty, the list links to a people search.
6. No buyer named: keep the company with `name` empty. The sheet links to its people page for the owner to pick the founder.
7. While the ad is open, note 2 or 3 repeatable tasks from it in `role_tasks`.
8. Save: a JSON array with `company, website, country, name, title, profile_url, company_linkedin, signal, signal_url, role_tasks`, then
   `python .claude/skills/linkedin-growth-specialist-skill-pack/scripts/li.py add <file.json>`

Blocked, a captcha or thin results: switch tools (Obscura, default build). Never `--stealth`, never a proxy, never solve a captcha.

## Research the picks
Do this for the day's list only, not the whole queue. `li.py picks --date <today>` shows who the next sheet takes. For each one with something missing:
1. `name`, `title`: the founder or owner, from the company's own site or its LinkedIn company page. `company_linkedin`: the link on their site.
2. Save them in one JSON array with `li.py add <file.json>` (same `company` spelling; it fills only what's empty).
3. `li.py profiles --date <today>`: profile links from their site and their LinkedIn company page (Obscura, logged out). No search engines.

Not found: leave it empty. Never guess. Profile links are often not findable this way: the sheet then links to the company's people page filtered by the name.
