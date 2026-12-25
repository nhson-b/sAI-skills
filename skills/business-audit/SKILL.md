---
name: business-audit
description: Maps how a whole business runs today, from getting customers to getting paid, as one workflow map. Every step is marked as run by AI, done by a human, a bottleneck, or not set up yet, with the share of steps on AI and a card per bottleneck with its fix. Works for any kind of business. Use when the user says "business audit", "audit my business", "map my business", "map our workflow", "how much of my business runs on AI", "where are my bottlenecks", or wants to update an existing business map.
---

# Business audit

One map of the whole business, step by step, that shows who does each step (AI or human), what's broken, and what to fix first.

## When to use
- The owner wants to see how their own business runs, end to end.
- The owner asks how much of the business runs on AI, or where the bottlenecks are.
- An existing map needs an update after a process changed.

## Inputs
Read first. Finish the whole audit from what's there, then ask about what's missing:
- The project's `CLAUDE.md` and `context/` (business, offer, ideal client, priorities). The current quarter's goal goes on the map.
- What already runs on AI: skills in `.claude/skills/`, scheduled tasks (any `scheduled-tasks.md` or schedule table), automation folders, connectors in use.
- Data that shows the real state: pipelines, lead tables, call folders, invoices.
- Earlier audits in `context/audit/` (newest date folder): start from its map and update it, don't start over.
- Gaps: don't stop for them. Leave the step out or mark it `gap`, and put the questions together in the report, in plain words ("After a client says yes, what happens next?"). Never invent a step.

## Steps
0. **Folder.** Each audit is its own dated folder: `context/audit/<YYYY-MM-DD>/` (today's date). Rounds of corrections on the same day stay in that folder. A run on a new day makes a new folder, starting from a copy of the latest one; older folders stay as history.
1. **Collect.** Read the inputs. List every step from the first touch with a customer to getting paid and repeat business: `references/audit.md` (stages and questions).
2. **Classify each step**, one class only: `ai` (runs without a person), `owner` (needs a human), `pain` (a bottleneck: costs time, money or deals), `gap` (not defined or not set up). Decisions are diamonds; the goal is the end. Rules: `references/audit.md`.
3. **Draw** `workflow-map.mmd` in the audit folder (Mermaid, left to right, one subgraph per stage, about 25 boxes at most). Style and colors: `references/map-style.md`.
4. **Bottleneck cards.** One per `pain` or important `gap`, biggest cost first: what's wrong, the cost in numbers (labelled `estimate` with the reasoning when it's yours), and the fix. Save them as `workflow-map-items.json` in the audit folder.
5. **Build the page** with `scripts/map_page.py` (command in `references/map-style.md`). Title = the main finding, not the company name. Summary = what runs on AI, what the owner does, what leaks, fix order.
6. **Render** `workflow-map.png` and look at it before reporting (`references/map-style.md`).
7. **Publish** the page as an artifact when artifact tools exist (title `<Business> workflow map`), private to the owner. Later changes republish to the same artifact. Save the link in the audit's `workflow.md` and in `context/audit/README.md`.
8. **Take corrections whenever they come.** Don't wait for them: go on to steps 9 and 10 and report. The owner knows the business: when they say a box is wrong, a duplicate, or should be theirs (blue) or AI's (green), change it, rebuild, republish.
9. **Write the result into the business context**: `workflow.md` in the audit folder (format in `references/audit.md`, section "Context file"). It's the text version other skills and sessions read: stages and steps with who does each, share on AI, bottlenecks in fix order, decisions the owner made during the audit. Add the audit to `context/audit/README.md` (newest first: date, share on AI, open bottlenecks, map link; create it if missing) and make sure `context/README.md` lists `audit/`. Rewrite both after every round of corrections.
10. **Commit** the audit folder, `context/audit/README.md` and `context/README.md`.

## Output
All in the business context, one folder per audit, `context/audit/<YYYY-MM-DD>/`:
- `workflow.md`: the audit in text, read by every later session.
- `workflow-map.mmd`, `.html`, `.png`, `workflow-map-items.json`.
- The map artifact link.
- In the chat: the share of steps on AI (`ai` boxes / all step boxes, decisions and the goal not counted), the human steps, the bottlenecks in fix order, and your open questions in one list.

## Quality check
- [ ] Every box is a real step the files show or the owner confirmed. Nothing invented.
- [ ] Every step has exactly one class, and the legend matches the colors.
- [ ] Bottleneck numbers trace to a file or the owner's words, or say `estimate` with the reasoning.
- [ ] The share on AI is counted the same way every time.
- [ ] The PNG is readable.
- [ ] The audit folder is dated, its `workflow.md` matches the map, and `context/audit/README.md` lists it at the top.
- [ ] No passwords, keys or client data in a public repo.

## References
- `references/audit.md`: stages, questions to ask, how to classify, counting the share on AI.
- `references/map-style.md`: Mermaid style, colors, map page and PNG commands.
- `scripts/map_page.py` with `assets/map.html`: the map as an interactive page (across or down, fit to screen, bottleneck cards).
