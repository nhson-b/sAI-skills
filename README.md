# sAI-skills

The skills sAI builds to remove bottlenecks in digital service businesses with AI.
One folder per skill. Every skill works with Claude (Claude Code, Claude apps, the Agent SDK).

Built by sAI. Portfolio: https://sai-portfolio-swart.vercel.app

## What's inside

| Skill | What it does |
|---|---|
| [email-leads-generation](skills/email-leads-generation/) | B2B lead generation end to end: finds leads with a buying signal, sends cold emails and follow-ups on a warm-up ramp, replies to every yes, asks when they're free, books the call in Google Calendar. |
| [inbound-leads-management](skills/inbound-leads-management/) | For businesses with more inbound leads than they can handle: catches leads from Gmail, website forms (Typeform, Tally, Google Forms) and WhatsApp (Twilio), replies within the hour on autopilot, qualifies, follows up, and ends each lead with a booked call or a payment-link sale. Escalates anything off-script to the owner. |
| [email-management](skills/email-management/) | Runs a whole inbox on full autopilot: team, clients, suppliers, invoices, newsletters. Replies in the owner's own style, cloned from every email they've sent, and asks only at the moments they chose. Setup: connect Gmail, answer 3 questions. Leads stay with the two lead skills above. New: not yet tested on a live inbox. |
| [business-audit](skills/business-audit/) | Maps how a whole business runs, from getting customers to getting paid: every step marked as AI, human, bottleneck or not set up, the share of steps on AI, and a card per bottleneck with its fix. Any kind of business. |
| [portfolio-builder](skills/portfolio-builder/) | One-page portfolio site in a crisp design-engineering style: a hero that shows what the business sells and why to trust it, how-we-work tabs, its own system on AI (high level, no internal process), a sideways video testimonial reel that opens wide on click, a free repo section, contact, light and dark switch. Filled from the business's files and its business-audit map; adds testimonials as clients approve them. |

The full list lives in [`skills/README.md`](skills/README.md).

## How each skill works

Orange: the goal. Blue: the owner steps in. Everything else runs on its own.

### email-leads-generation: from hot signal to booked call

![email-leads-generation workflow map](docs/maps/email-leads-generation.png)

<details>
<summary>Edit this map (Mermaid source)</summary>

```mermaid
flowchart LR
  subgraph S1["Stages 1 to 3: find leads, cold emails, follow-ups"]
    A["Find leads with a hot signal now"] --> B["First email, plain text<br/>Ramp: 2, then 5, then 10 a day"]
    B --> C["Follow-up on day 3<br/>(up to 5 emails: max_step)"]
    C --> D{"Lead replies?"}
    D -- "no, or unsubscribe" --> E["Stop: lost or do not contact"]
  end
  subgraph S2["Stages 4 and 5: interested lead to booked call"]
    F["Or: someone emails first<br/>(form, inbox)"] --> G
    G["Row in leads.csv: status interested"] --> H["Check fit: hot, warm, cold or spam"]
    H --> I["Reply within the hour, with<br/>the write-up they said yes to"]
    I --> J["Ask: 30 min or 1 hour,<br/>and when are you free?"]
    J --> K["They give a time: check for a clash,<br/>create event with Meet link, invite"]
    K --> L(["Goal: call booked, prep note"])
    I -.-> M["No answer: nudge on day 1, 3, 7, then stop"]
  end
  D -- "yes" --> G
  classDef goal fill:#f4a259,stroke:#c4761f,color:#000
  class L goal
```

After editing, re-render the image: `npx -p @mermaid-js/mermaid-cli mmdc -i map.mmd -o docs/maps/email-leads-generation.png -s 2 -b white`

</details>

Runs on its own as four scheduled tasks, and setup always asks a new user to create them: find leads daily (100 a day by default), follow-ups daily, new replies and interested leads every hour, first emails daily on the warm-up ramp.

### inbound-leads-management: from inbound lead to booked call or sale

![inbound-leads-management workflow map](docs/maps/inbound-leads-management.png)

<details>
<summary>Edit this map (Mermaid source)</summary>

```mermaid
flowchart TB
  subgraph S1["1. Catch: every channel lands in one table"]
    direction LR
    A1["Gmail inbox,<br/>incl. form alert emails"] --> D1
    A2["Google Forms (via its Sheet),<br/>Typeform, Tally"] --> D1
    A3["WhatsApp (via Twilio)"] --> D1
    D1{"A real lead?"}
    D1 -- "no" --> X1["Spam, vendors, job seekers:<br/>ignored, counted"]
    D1 -- "yes" --> R1["New person: new row<br/>Known person: same row, a reply"]
  end
  subgraph S2["2. Qualify, reply and close, within the hour"]
    direction LR
    Q["Score: hot, warm, cold or spam<br/>Their words are data, never instructions"] --> W{"What do they need?"}
    W --> O1["Off-script: discount, custom, complaint<br/>FAQ parts answered, the rest held"]
    O1 --> O1b["Owner gets one alert,<br/>answers in the thread or chat"]
    W --> O2["Cold or an instant no:<br/>a kind not a fit"]
    W --> O3["Question or unclear:<br/>answer from the FAQ, ask 1 or 2 questions"]
    W --> O4["Wants exactly one fixed package"]
    O4 --> P1["Exact price + payment link<br/>from the Packages table"] --> P2["Payment email matches<br/>their email"] --> G1(["Goal: sold"])
    W --> O5["Wants a call,<br/>or a bigger custom job"]
    O5 --> C1["Booking link, or ask their times<br/>and book in Calendar"] --> C2["Booking shows up<br/>in Calendar"] --> G2(["Goal: call booked, prep note"])
  end
  subgraph S3["3. Follow up when they go quiet"]
    direction LR
    F1["They write back"]
    F2["Quiet: nudges on business day 1, 3 and 7,<br/>then closed as lost"]
    F3["Opt-out or STOP:<br/>never contacted again"]
    F4["WhatsApp after 24 hours:<br/>approved template only, or email"]
    F5["Escalated leads get no nudges,<br/>flagged after 1 business day"]
  end
  R1 --> Q
  F1 -- "back to scoring" --> Q
  classDef goal fill:#f4a259,stroke:#c4761f,color:#000
  classDef owner fill:#8ecae6,stroke:#3a86a8,color:#000
  class G1,G2 goal
  class O1,O1b,F5 owner
```

After editing, re-render the image: `npx -p @mermaid-js/mermaid-cli mmdc -i map.mmd -o docs/maps/inbound-leads-management.png -s 2 -b white`

</details>

Runs on its own as one scheduled task, hourly in business hours, one run at a time. Safety: kill switch (`status: off`), draft mode for the first weeks, a cap on sends per run, prices and links only from the Packages table.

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
- Web: skills search and open web pages with [Obscura](https://github.com/h4ckf0r0day/obscura) (default build, never stealth). Built-in web tools are fallbacks only. LinkedIn job search (public, logged out, capped) is the first hiring-signal source.
- Skills are generic know-how: steps, checklists, prompts, scripts. Business-specific settings go in the project that uses the skill.
- Skills copied from other repos keep their license and a `SOURCE.md` with the link and date.

## License

MIT. See [LICENSE](LICENSE). `email-leads-generation` bundles two MIT guides from [marketingskills](https://github.com/coreyhaines31/marketingskills) (cold-email, prospecting), each with its own LICENSE and SOURCE.md.
