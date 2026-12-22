# sAI-skills

Public repo of every skill sAI builds. One folder per skill in `skills/`.

- Public: never write client names, client data, leads, pricing, email accounts or credentials here.
- New skill: start from `template/SKILL.md`. Folder and `name` in lowercase with hyphens. Keep `SKILL.md` under 500 lines; put detail in `references/`.
- When adding or renaming a skill, update the tables in `README.md` and `skills/README.md`.
- Writing style: short sentences, bullets over paragraphs, no em dashes.
- Skills copied from other repos keep their LICENSE and get a `SOURCE.md` (link, license, date copied).
- Web: any skill that searches the web or opens web pages uses Obscura (https://github.com/h4ckf0r0day/obscura, default build, never stealth). Search with `skills/email-skill-pack/outreach/scripts/web_search.py` (Brave, then Bing; copy it into the skill's `scripts/` if the skill must stand alone). Built-in web search and fetch are fallbacks only. A bot check means move on: never `--stealth` or a proxy. LinkedIn is allowed and first for hiring signals, through its public, logged-out job search (`skills/email-skill-pack/outreach/scripts/linkedin_jobs.py`, capped); never log in or use an account.
