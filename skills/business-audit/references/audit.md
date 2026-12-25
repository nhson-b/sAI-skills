# Audit: stages, questions, classes

## Stages
Left to right. Skip a stage the business doesn't have; never invent one.

| Stage | Typical steps |
|---|---|
| Get customers | find leads, outreach, follow-ups, inbound inquiries, ads, referrals |
| Sell | replies, qualify, price questions, book calls, sales call, proposal |
| Onboard | contract, welcome, access, kickoff |
| Deliver | the work itself, reviews, revisions, handover |
| Get paid | invoice, payment, reminders |
| Retain and grow | reporting, check-ins, upsell, case studies, testimonials |
| Internal ops | hiring, admin, bookkeeping (only if the owner raises it) |

Name each stage the way the business would. Merge small steps.

## Questions (what the audit needs to know)
- Where do new customers come from today? Who does it, with what tool?
- What happens when someone says yes? And after that?
- Who sets the price, and when? How do they pay?
- What takes the most hours each week? What do you redo by hand?
- What runs without you? What breaks when you're away?
- What's the goal this quarter?

Answer them from the files first. What's left goes in the report as one list, after the map is built. Take the owner's words over a file when they disagree, and update the file if it's the business's own context.

## Classes
| Class | Means | Test |
|---|---|---|
| `ai` | runs on AI or software with no person each time | a skill, scheduled task or tool does it end to end |
| `owner` | needs a human (owner or team) | someone has to be there, decide or talk |
| `pain` | a bottleneck | it costs hours, money or deals, or caps the goal |
| `gap` | not defined or not set up yet | nobody owns it, or it's planned but not built |

- A human step done on purpose (a sales call, pricing on value) is `owner`, not `pain`. Looks like the owner's own choice: class it `owner`, and raise it in the report if it costs them.
- An AI step that waits on a missing setting (no payment details, no connector) stays `ai`; list what it waits on in the report.
- Label the person in the box's small line: the owner's name inside the business, "Human" on anything client-facing.

## Bottleneck numbers
- Cost in the owner's terms: hours a week, money, deals lost, a goal it caps.
- Your own math is labelled `estimate` with the steps shown (for example: send cap × days ÷ emails per lead = leads reached; benchmark reply and meeting rates = calls).
- Number bottlenecks `B1`, `B2`... and keep a number when others are removed, unless the owner asks to renumber.

## Share on AI
`ai` boxes ÷ all step boxes, rounded. Decisions and the goal are not steps. Say the split (AI, human, not set up) and add that human steps are often the long ones, so time on AI is lower than the share of steps.

## Context file
`context/audit/<YYYY-MM-DD>/workflow.md`, short, owner's language, no em dashes:
```markdown
# How <Business> runs (<YYYY-MM-DD>)
Map: <artifact link> (source: `workflow-map.mmd`)

## Share on AI
<AI> of <all> steps on AI (<n>%), <human> human, <gap> not set up yet.

## Steps
### <Stage>
- AI: <step> (<tool or skill, timing>)
- Human: <step> (<who>)
- Not set up: <step>
- Bottleneck B<n>: <step>

## Bottlenecks, fix order
1. B<n>: <what>. Cost: <number or estimate>. Fix: <fix>.

## Decisions from the audit
- <What the owner decided, e.g. "price is agreed on the handover call", "goal lowered to 2 clients">, with the date.
```
Decisions that change the offer, pricing or goals also go in their own context files (`offer/`, `priorities/`), with the date.
