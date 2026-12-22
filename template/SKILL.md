---
name: skill-name
description: What the skill does and when to use it, in one or two sentences. Name the words a user would say ("onboard a new client", "audit our lead flow") so Claude knows when to load it.
---

# Skill name

One line on the outcome this skill delivers.

## When to use
- The situation or request that calls for it.

## Inputs
- What Claude needs before starting (files, answers from the user, connectors).
- Ask only for what's missing.

## Web (only if the skill searches or opens web pages)
- Search with Obscura: `python scripts/web_search.py "<query>"` (copy it from `skills/email-skill-pack/outreach/scripts/`). Open pages with `obscura fetch <url> --dump text`.
- Built-in web search and fetch are fallbacks only. A bot check means move on: never `--stealth` or a proxy.
- Delete this section if the skill doesn't use the web.

## Steps
1. First step.
2. Second step.
3. Check the result against the Quality check below.

## Output
- What the skill hands back, and where it saves it.

## Quality check
- [ ] The result does what "Output" says.
- [ ] No client data or secrets written anywhere public.

## References
- `references/<file>.md`: longer guides this skill reads when needed.
