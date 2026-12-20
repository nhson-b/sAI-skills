# sAI-skills

The skills sAI builds to remove bottlenecks in digital service businesses with AI.
One folder per skill. Every skill works with Claude (Claude Code, Claude apps, the Agent SDK).

## What's inside

| Skill | What it does |
|---|---|
| [email-leads-generation](skills/email-leads-generation/) | B2B lead generation end to end: finds leads with a buying signal, sends cold emails and follow-ups on a warm-up ramp, replies to every yes, asks when they're free, books the call in Google Calendar. |
| [inbound-leads-management](skills/inbound-leads-management/) | For businesses with more inbound leads than they can handle: catches leads from Gmail, website forms (Typeform, Tally, Google Forms) and WhatsApp (Twilio), replies within the hour on autopilot, qualifies, follows up, and ends each lead with a booked call or a payment-link sale. Escalates anything off-script to the owner. |

The full list lives in [`skills/README.md`](skills/README.md).

## Use a skill

Copy the skill's folder into your project's `.claude/skills/` folder:

```bash
git clone https://github.com/nhson-b/sAI-skills.git
cp -r sAI-skills/skills/<skill-name> your-project/.claude/skills/
```

Claude picks it up in the next session. Ask for the task in your own words, or type `/<skill-name>`.

## Structure

```
skills/
  <skill-name>/
    SKILL.md        # what the skill does and the steps Claude follows
    references/     # optional: longer guides, checklists, examples
    scripts/        # optional: helper scripts the skill runs
template/
  SKILL.md          # starting point for a new skill
```

## Add a skill

1. Copy `template/` to `skills/<skill-name>/` (lowercase, hyphens).
2. Fill in `SKILL.md`. Keep it under 500 lines; move detail into `references/`.
3. Add a row to the table above and to `skills/README.md`.

## Rules

- This repo is public. No client names, client data, leads, pricing, accounts or credentials. Those stay in private repos.
- Skills are generic know-how: steps, checklists, prompts, scripts. Business-specific settings go in the project that uses the skill.
- Skills copied from other repos keep their license and a `SOURCE.md` with the link and date.

## License

MIT. See [LICENSE](LICENSE). `email-leads-generation` bundles two MIT guides from [marketingskills](https://github.com/coreyhaines31/marketingskills) (cold-email, prospecting), each with its own LICENSE and SOURCE.md.
