# <skill-name>

<One or two lines: what the owner no longer has to do.>

## Set it up

Open your project in Claude Code (web, desktop or terminal) and paste this:

```
Set this up: https://github.com/nhson-b/sAI-skills/tree/main/skills/<skill-name>
```

Two short messages from you, and Claude does the rest.

**Have these ready**
- A **private** GitHub repo for the project.
- <Each connector or account it needs, and what for. Only the ones it can't work without.>

**Good to know**
- <What it does on its own after setup, in one line: what it sends, posts or changes.>
- Say "pause" to stop it<, "drafts only" to check first>, "no schedule" to run it by hand.
- <What it never does.>

## What runs after setup

| Task | When | What it does |
|---|---|---|
| `<Business> <job>` | <time> | <one line> |

<No scheduled task? Delete the table and write: "Nothing runs on its own. Say '<words>' when you want it.">

---

## Setup steps for Claude

You were given this link, or asked to set this skill up. Do all of it, in this order. The owner answers two messages and clicks what only they can click. You do the rest, scheduled tasks included.

### 1. Install
1. The project is a private git repo on GitHub. None: help them make one. Public: stop and say why.
2. `.claude/skills/<skill-name>/` isn't there: clone `https://github.com/nhson-b/sAI-skills` into a temporary folder, copy `skills/<skill-name>` to `.claude/skills/<skill-name>`, remove the temporary folder. It's there: keep it.
3. Already set up: don't start over, do only what's missing.
4. Read `SKILL.md`.

### 2. First message: the basics
Tell them in two lines what will run on its own, and that **their answers are the OK to create the scheduled tasks and let it run**. Then ask only:
1. <What they want from it, with a suggested choice.>
2. Their website, unless the project already says.

### 3. Work out the rest yourself
Read the project (`CLAUDE.md`, `context/`), the website and the connected tools. Fill in every setting you can, and use a sensible default for the rest. Never invent a fact, price, result or address.

### 4. Second message: one page to approve
Show all the settings in one short list, marked "found" or "my suggestion". Below it, ask only what you couldn't find, each with a suggested answer. End with: "Say ok, or tell me what to change."

### 5. Set it up
1. Save the settings in the project: <files>.
2. Missing connector: say exactly where to click, and go on with the rest.
3. Commit and push to the main branch.
4. Create the scheduled tasks without asking again, unless they said "no schedule". List the existing tasks first: update one that does the same job, never make a second. Prompts: `references/scheduling.md`, filled in. Save the exact prompts in the project.
5. Can't create a task or attach a connector: give them the filled prompt, the time and where to click, one line each.

### 6. Check, then finish
- Each task exists once, is on, and has the right time, repo and connectors.
- Run it once now and look at the result.
- End with: what's running, what runs next and when, what still needs them, and "say 'pause' to stop it".

Say it's done only when the check passed. Otherwise say what's left.
