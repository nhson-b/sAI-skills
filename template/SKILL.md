---
name: skill-name
description: What the skill does and when to use it, in one or two sentences. Name the words a user would say ("onboard a new client", "audit our lead flow") so Claude knows when to load it.
---

# Skill name

One line on the outcome this skill delivers.

Not set up yet, or they pasted this skill's link ("set this up"): follow `README.md`, "Setup steps for Claude".

## When to use
- The situation or request that calls for it.

## Inputs
- What Claude needs before starting (files, answers from the user, connectors).
- Ask only for what's missing.

## Web (only if the skill searches or opens web pages)
- Use whichever web tool fits. Blocked, a captcha or thin results: switch to Obscura, `python scripts/web_search.py "<query>"` (copy it from `skills/email-outreach-specialist-skill-pack/outreach/scripts/`) and `obscura fetch <url> --dump text`.
- Obscura is blocked too: use another source. Never solve a captcha, never `--stealth` or a proxy.
- Delete this section if the skill doesn't use the web.

## Steps
1. First step.
2. Second step.
3. Check the result against the Quality check below.

## Output
- What the skill hands back, and where it saves it.

## Quality check
- [ ] The result does what "Output" says.
- [ ] Set up from a clean project by pasting the link: two messages from the owner, no code to edit.
- [ ] No client data or secrets written anywhere public.

## References
- `references/<file>.md`: longer guides this skill reads when needed.
