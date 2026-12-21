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
- For a client's business seen through a discovery call recording, use `automation-build` instead: it maps from the call and also plans the build.

## Inputs
Read first, ask only for what's missing:
- The project's `CLAUDE.md` and `context/` (business, offer, ideal client, priorities). The current quarter's goal goes on the map.
- What already runs on AI: skills in `.claude/skills/`, scheduled tasks (any `scheduled-tasks.md` or schedule table), automation folders, connectors in use.
- Data that shows the real state: pipelines, lead tables, call folders, invoices.
- An existing map (`context/business/workflow-map.mmd`): update it, don't start over.
- Gaps: ask the owner in plain words, a few at a time ("After a client says yes, what happens next?"). Never invent a step.

## Steps
1. **Collect.** Read the inputs. List every step from the first touch with a customer to getting paid and repeat business: `references/audit.md` (stages and questions).
2. **Classify each step**, one class only: `ai` (runs without a person), `owner` (needs a human), `pain` (a bottleneck: costs time, money or deals), `gap` (not defined or not set up). Decisions are diamonds; the goal is the end. Rules: `references/audit.md`.
3. **Draw** `context/business/workflow-map.mmd` (Mermaid, left to right, one subgraph per stage, about 25 boxes at most). Style and colors: `references/map-style.md`.
4. **Bottleneck cards.** One per `pain` or important `gap`, biggest cost first: what's wrong, the cost in numbers (labelled `estimate` with the reasoning when it's yours), and the fix. Save them as `context/business/workflow-map-items.json`.
5. **Build the page** with `scripts/map_page.py` (command in `references/map-style.md`). Title = the main finding, not the company name. Summary = what runs on AI, what the owner does, what leaks, fix order.
6. **Render** `workflow-map.png` and look at it before reporting (`references/map-style.md`).
7. **Publish** the page as an artifact when artifact tools exist (title `<Business> workflow map`), private to the owner. Later changes republish to the same artifact. Save the link in `context/README.md` next to the map.
8. **Walk the owner through it** and take corrections. They know their business: when they say a box is wrong, a duplicate, or should be theirs (blue) or AI's (green), change it, rebuild, republish. Keep going until they say it's right.
9. **Write the result into the business context**: `context/business/workflow.md` (format in `references/audit.md`, section "Context file"). It's the text version other skills and sessions read: stages and steps with who does each, share on AI, bottlenecks in fix order, decisions the owner made during the audit. Update `context/README.md` so `business/` lists the workflow files and the map link. Rewrite both after every round of corrections.
10. **Commit** everything in `context/business/` and `context/README.md`.

## Output
All in the business context, `context/business/`:
- `workflow.md`: the audit in text, read by every later session.
- `workflow-map.mmd`, `.html`, `.png`, `workflow-map-items.json`.
- The map artifact link.
- In the chat: the share of steps on AI (`ai` boxes / all step boxes, decisions and the goal not counted), the human steps, and the bottlenecks in fix order.

## Quality check
- [ ] Every box is a real step the owner confirmed or the files show. Nothing invented.
- [ ] Every step has exactly one class, and the legend matches the colors.
- [ ] Bottleneck numbers trace to a file or the owner's words, or say `estimate` with the reasoning.
- [ ] The share on AI is counted the same way every time.
- [ ] The PNG is readable.
- [ ] `context/business/workflow.md` matches the map, and `context/README.md` points to it.
- [ ] No passwords, keys or client data in a public repo.

## References
- `references/audit.md`: stages, questions to ask, how to classify, counting the share on AI.
- `references/map-style.md`: Mermaid style, colors, map page and PNG commands.
- `scripts/map_page.py` with `assets/map.html`: the map as an interactive page (across or down, fit to screen, bottleneck cards).
