# sAI-skills

The skills sAI builds to remove bottlenecks in digital service businesses with AI.
One folder per skill. Every skill works with Claude (Claude Code, Claude apps, the Agent SDK).

Built by sAI. Portfolio: https://saihq.vercel.app

## Set up a skill

Open your project in Claude Code and paste the skill's link:

```
Set this up: https://github.com/nhson-b/sAI-skills/tree/main/skills/email-outreach-specialist-skill-pack
```

Two short messages from you (a few more when a skill has to interview you). Claude installs it, works out the settings, and creates the scheduled tasks itself. For another skill, swap the name at the end of the link. What to have ready is in each skill's README: [email-outreach-specialist-skill-pack](skills/email-outreach-specialist-skill-pack/README.md), [business-audit](skills/business-audit/README.md), [linkedin-growth-specialist-skill-pack](skills/linkedin-growth-specialist-skill-pack/README.md), [customer-service-representative-skill-pack](skills/customer-service-representative-skill-pack/README.md).

Starting from nothing? [aios-template](https://github.com/nhson-b/aios-template) is a blank system that learns your business first. Then add the skills you need.

**For Claude:** given a link to this repo and asked to set it up, use the skill they name. None named: `email-outreach-specialist-skill-pack`. Follow "Setup steps for Claude" in its `README.md`.

## What's inside

| Skill | What it does |
|---|---|
| [email-outreach-specialist-skill-pack](skills/email-outreach-specialist-skill-pack/) | All of a business's email on autopilot, in three parts you can use alone or together. **Inbox**: team, clients, suppliers, invoices and newsletters, answered in the owner's own style, cloned from every email they've sent. **Outreach**: finds leads with a buying signal, sends cold emails and follow-ups on a warm-up ramp, replies to every yes, books the call in Google Calendar. **Inbound leads**: from Gmail, website forms (Typeform, Tally, Google Forms) and WhatsApp (Twilio), answered within the hour, to a booked call or a payment-link sale. The inbox part is new: not yet tested on a live inbox. |
| [linkedin-growth-specialist-skill-pack](skills/linkedin-growth-specialist-skill-pack/) | Clients through LinkedIn: finds companies with a signal and names the buyer, keeps a LinkedIn lead list, posts a daily numbered list (link, the job, a ready first DM) and who to follow up in Slack, writes and schedules your LinkedIn posts through Buffer, and watches LinkedIn's emails for accepts and messages. You press Connect and Send (LinkedIn bans automation). New: not yet run for a full week. |
| [customer-service-representative-skill-pack](skills/customer-service-representative-skill-pack/) | The customer service job, ready to plug in: answers from your own answer cards, call notes, complaints and changes prepared for a person, chasing, a case log and a weekly before-and-now number. Interviews you if there's nothing to read. New: not yet tested on a live inbox. |
| [business-audit](skills/business-audit/) | Maps how a whole business runs, from getting customers to getting paid: every step marked as AI, human, bottleneck or not set up, the share of steps on AI, and a card per bottleneck with its fix. Any kind of business. |

The full list lives in [`skills/README.md`](skills/README.md).

## How each skill works

Orange: the goal. Blue: the owner steps in. Everything else runs on its own.

### email-outreach-specialist-skill-pack, outreach: from hot signal to booked call

![Outreach workflow map](docs/maps/email-outreach-specialist-skill-pack-outreach.png)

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

After editing, re-render the image: `npx -p @mermaid-js/mermaid-cli mmdc -i map.mmd -o docs/maps/email-outreach-specialist-skill-pack-outreach.png -s 2 -b white`

</details>

Runs on its own as four scheduled tasks in total (five before, when the inbox had its own), which setup creates itself: find leads daily (100 a day by default), follow-ups daily, one email task every hour (check, sort, act: reply, nudge and book, then report, with the everyday inbox in the same run), first emails daily on the warm-up ramp.

### email-outreach-specialist-skill-pack, inbound leads: from inbound lead to booked call or sale

![Inbound leads workflow map](docs/maps/email-outreach-specialist-skill-pack-inbound.png)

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

After editing, re-render the image: `npx -p @mermaid-js/mermaid-cli mmdc -i map.mmd -o docs/maps/email-outreach-specialist-skill-pack-inbound.png -s 2 -b white`

</details>

Runs on its own as one scheduled task, hourly in business hours, one run at a time. Safety: kill switch (`status: off`), draft mode for the first weeks, a cap on sends per run, prices and links only from the Packages table.

## Install by hand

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
    README.md       # the whole setup, from a pasted link
    references/     # optional: longer guides, checklists, examples
    scripts/        # optional: helper scripts the skill runs
template/
  SKILL.md          # starting point for a new skill
  README.md         # starting point for its setup
```

## Add a skill

1. Copy `template/` to `skills/<skill-name>/` (lowercase, hyphens).
2. Fill in `SKILL.md`. Keep it under 500 lines; move detail into `references/`.
3. Fill in `README.md`: replace every `<...>`, delete what doesn't apply.
4. Add a row to the table above and to `skills/README.md`, and the README link under "Set up a skill".
5. Test it: paste the link in an empty private project.

### The setup standard

Every skill sets itself up from a pasted link. `template/README.md` is the base.

The concept: **set and forget.** Set up once, then it runs on scheduled tasks without the owner, never inside a chat. It checks its own triggers and takes the next step itself. The owner is asked only for what a person has to do.

- **One line to start**: "Set this up: <link>". The skill's `README.md` holds the whole setup.
- **Two messages from the owner, no more** (job skill packs may interview in short rounds when there's no context). First: what they want, and their website. Second: they approve one list of settings that Claude worked out, and answer only what couldn't be found.
- **Look before asking.** Project files, website, connected tools. A suggested answer for every question, a sensible default for the rest.
- **Scheduled tasks are created automatically.** Say up front that the answers are the OK for it. As few tasks as possible, never two for the same job.
- **Nothing to edit by hand.** Settings live in the project, never in the skill.
- **Check before "done"**: tasks are on, one real run worked, and what's left is one line each with where to click.
- **Job skill packs prove themselves**: record the job's number before starting, report it weekly, and ask (default no) to share before and after with sAI, numbers only.
- **Always easy to stop**: "pause", "no schedule", and "drafts only" when it sends something.

## Rules

- This repo is public. No client names, client data, leads, pricing, accounts or credentials. Those stay in private repos.
- Web: skills use whichever web tool fits. Blocked, a captcha or thin results: switch to [Obscura](https://github.com/h4ckf0r0day/obscura) (default build, never stealth). LinkedIn job search (public, logged out, capped) is the first hiring-signal source.
- Skills are generic know-how: steps, checklists, prompts, scripts. Business-specific settings go in the project that uses the skill.
- Skills copied from other repos keep their license and a `SOURCE.md` with the link and date.

## License

MIT. See [LICENSE](LICENSE). `email-outreach-specialist-skill-pack` bundles two MIT guides from [marketingskills](https://github.com/coreyhaines31/marketingskills) (cold-email, prospecting), each with its own LICENSE and SOURCE.md.
