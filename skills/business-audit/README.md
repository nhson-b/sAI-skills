# business-audit

One map of your whole business, from finding customers to getting paid. It shows what AI does, what you do, where it gets stuck, and what to fix first.

## Set it up

Open your project in Claude Code (web, desktop or terminal) and paste this:

```
Set this up: https://github.com/nhson-b/sAI-skills/tree/main/skills/business-audit
```

One short message from you, and Claude makes the map.

**Have these ready**
- A **private** GitHub repo for the project. The map shows how your business really runs.
- Your website, or a few lines on how you work.

**Good to know**
- Nothing runs on its own. Say "audit my business" when you want a new map.
- It only reads and draws. It doesn't send or change anything outside the project.

---

## Setup steps for Claude

You were given this link, or asked to set this skill up. Do all of it, in this order.

### 1. Install
1. The project is a private git repo on GitHub. None: help them make one. Public: stop and say why.
2. `.claude/skills/business-audit/` isn't there: clone `https://github.com/nhson-b/sAI-skills` into a temporary folder, copy `skills/business-audit` to `.claude/skills/business-audit`, remove the temporary folder. It's there: keep it.
3. Read `SKILL.md`.

### 2. One message
Skip it when the project already answers both:
1. Your website.
2. How does a customer go from first contact to paid, in a few lines? What takes most of your time?

### 3. Run the first audit
Follow `SKILL.md` from start to finish. Don't stop for gaps: mark them and put the questions in the report. Commit and push.

### 4. Finish
Show the map, the share of steps on AI, the bottlenecks in fix order, and your open questions in one list. End with: "Tell me what's wrong and I'll fix the map. Say 'audit my business' for a new one."
