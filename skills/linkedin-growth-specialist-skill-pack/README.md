# linkedin-growth-specialist-skill-pack

Stop hunting for people, writing DMs and thinking up posts: every day you get who to connect with, what to send, who to follow up and who answered, and your posts schedule themselves. You tap Connect and Send.

## Set it up

Open your project in Claude Code (web, desktop or terminal) and paste this:

```
Set this up: https://github.com/nhson-b/sAI-skills/tree/main/skills/linkedin-growth-specialist-skill-pack
```

Two short messages from you, and Claude does the rest. Want one half only? Add "posts only" or "leads only".

**Have these ready**
Nothing is required up front: Claude makes the project and the Slack channel. These make it better, and Claude tells you where to click if one is missing:
- Slack connected: the lists arrive there.
- The Gmail that gets LinkedIn's notification emails (Settings > Connectors): accepts and messages get spotted. In LinkedIn, keep email notifications on.
- Buffer connected, with your LinkedIn profile in it: posts publish themselves. Without it they come to Slack to paste.

**Good to know**
- It never logs in to LinkedIn and never sends anything there. LinkedIn bans automated messaging, so the two taps stay yours.
- Say "pause" to stop it, "no schedule" to run it by hand.
- It reads only LinkedIn's emails in your mailbox.

## What runs after setup

| Task | When | What it does |
|---|---|---|
| `<Business> LinkedIn lead list` | daily, 9:16 | posts your list (LinkedIn link, the job they're hiring for, a ready first DM) and who to follow up, and schedules your posts |
| `<Business> LinkedIn check` | 4 times a day | spots accepts and messages in LinkedIn's emails, reads your replies, drafts answers |

You answer in the same Slack channel: `sent 1-20`, `dm Name`, `fu Name`, `replied Name`.

---

## The posts
Two kinds a day by default: a problem your client knows, with a fix they set up once, and "about to hire a <job>?" with the part to put on autopilot. Real client results come first when you have them. Every post must pass a five-question stranger test. Rules: [posts/GUIDE.md](posts/GUIDE.md).

---

## Setup steps for Claude

You were given this link, or asked to set this skill up. Do all of it, in this order. The owner answers two messages and clicks what only they can click.

### 1. Install
1. The project is a private git repo on GitHub. None: create a private one (say `linkedin`) and use it. Public: stop and say why.
2. `.claude/skills/linkedin-growth-specialist-skill-pack/` isn't there: clone `https://github.com/nhson-b/sAI-skills` into a temporary folder, copy `skills/linkedin-growth-specialist-skill-pack` to `.claude/skills/linkedin-growth-specialist-skill-pack`, remove the temporary folder. It's there: keep it, and keep their files in `data/`.
3. Already set up: don't start over, do only what's missing.
4. Read `SKILL.md`.

### 2. First message: the basics
Say in two lines what will run on its own, that they press Connect and Send themselves, and that **their answers are the OK to create the scheduled tasks**. Then ask only:
1. Who do you want as clients? (suggest from their website)
2. Your website and first name. Skip what the project already says.
Asked for "posts only" or "leads only": set the other part off (`leads_per_day: 0` and `list_per_day: 0`, or `posts: off`).

### 3. Work out the rest yourself
Read the project, the website and the connected tools. Find which Gmail holds `from:linkedin.com` mail. Fill every setting in `assets/profile.md`, defaults where needed. Never invent a fact, result or price.

### 4. Second message: one page to approve
All settings in one short list, marked "found" or "my suggestion". Ask only what you couldn't find, each with a suggested answer. Posts on: show one sample post of each kind and say they publish with no draft check (`posts: auto`) unless they pick `review`. End with: "Say ok, or tell me what to change."

### 5. Set it up
1. No list channel yet and Slack is connected: create a private `#linkedin-leads` and use it (can't create: their DM).
   Save `data/linkedin/profile.md` (`status: on`, `list_channel` set) and `data/linkedin/leads.csv`. An email lead list exists: `li.py import <that csv>`.
2. Missing connector: say exactly where to click, go on with the rest.
3. Commit and push to the main branch.
4. Create the tasks in `references/scheduling.md` without asking again, unless they said "no schedule". List existing tasks first; update one that does the same job, never a second. Save the exact prompts in `data/linkedin/scheduled-tasks.md`.
   - A task comes back without the repo or the connectors: delete it, create one session on the project's repo (title `<Business> LinkedIn`), check it has the connectors, and bind the task to that session.

### 6. Check, then finish
- Each task exists once, is on, with the right time, repo and connectors.
- Run the check once now and show the result: the list, the follow-ups and the scheduled posts.
- End with: what's running, what runs next, what still needs them, and "say 'pause' to stop it".
