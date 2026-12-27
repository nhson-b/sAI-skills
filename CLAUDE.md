# sAI-skills

Public repo of every skill sAI builds. One folder per skill in `skills/`.

- Public: never write client names, client data, leads, pricing, email accounts or credentials here.
- Setup must be super easy: every skill has a `README.md` built from `template/README.md` and follows "The setup standard" in the main `README.md` (paste one link, two messages, tasks created automatically). Changed how a skill runs: update its README in the same commit.
- New skill: start from `template/`. Folder and `name` in lowercase with hyphens. Keep `SKILL.md` under 500 lines; put detail in `references/`.
- When adding or renaming a skill, update the tables in `README.md` and `skills/README.md`.
- Writing style: short sentences, bullets over paragraphs, no em dashes.
- Skills copied from other repos keep their LICENSE and get a `SOURCE.md` (link, license, date copied).
- Web: skills use whichever web tool fits. Blocked, a captcha, an empty page or thin results: switch to Obscura (https://github.com/h4ckf0r0day/obscura, default build). Search with `skills/email-outreach-specialist-skill-pack/outreach/scripts/web_search.py` (Brave, then Bing; copy it into the skill's `scripts/` if the skill must stand alone). Obscura is blocked too: use another source. Never solve a captcha, never `--stealth` or a proxy. LinkedIn is allowed and first for hiring signals, through its public, logged-out job search (`skills/email-outreach-specialist-skill-pack/outreach/scripts/linkedin_jobs.py`, capped); never log in or use an account.
- Set and forget: every skill works towards being set up once, then running on scheduled tasks without the owner, never in a chat. It checks its own triggers and takes the next step. Where that isn't fully possible, it covers as much of the job that way as it can.
