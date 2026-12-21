# Notes and workflow map

## 1. Notes schema (`notes.md`)
Every pain, number and quote ends with its timestamp, like `[12:40]`. Not said: `unknown`.

```markdown
# Notes: <Company>, <YYYY-MM-DD>
source: <Drive link or file name>

## Business
- What they sell, to whom, price range:
- Team size and roles:
- Revenue model (retainer, project, product):
- Goal for the next 6 to 12 months, in their words:

## Tools
| Tool | Used for | Who uses it |

## Workflow, step by step
| # | Stage | Step | Who | Tool | Volume / time | Pain | Said at |
Stages: get leads, sell, onboard, deliver, report, get paid, retain and upsell, internal ops (hiring, admin).

## Bottlenecks
| # | Bottleneck | Cost (hours a week, money, lost deals) | Their words | Said at |

## Already tried
- Tools, hires or agencies that didn't work, and why.

## Buying signals
- Budget, timeline, decision maker, urgency.

## Next step agreed
- What, who, by when.

## Open questions
- What the proposal needs that the call didn't answer.
```

## 2. Map rules
- Draw how work flows today, not how it should flow. The fix lives in the blueprint.
- Cover the whole journey they described, left to right: get leads → sell → onboard → deliver → report → get paid → retain. Skip stages they didn't mention; don't invent them.
- One box per step: verb first, short ("Write monthly report"). Add who and the tool on a second line when known: `<br/><small>AM, Google Slides</small>`.
- Decisions are diamonds. Hand-offs between people get a labelled arrow.
- Group stages with `subgraph`. Keep it to about 25 boxes; merge minor steps.
- Number each bottleneck box (`B1`, `B2`) so the blueprint can point to it.

## 3. Colors (Mermaid `classDef`)
| Class | Means | Style |
|---|---|---|
| `pain` | a bottleneck from the call | `fill:#e76f51,stroke:#a4442b,color:#fff` |
| `manual` | manual and repetitive, no pain said | `fill:#f4d35e,stroke:#b59a1c,color:#000` |
| `owner` | needs the founder or owner personally | `fill:#8ecae6,stroke:#3a86a8,color:#000` |
| `goal` | the outcome (paid client, renewal) | `fill:#f4a259,stroke:#c4761f,color:#000` |

Add a legend line under the title in `map.mmd` as a comment, and a one-line legend under the image in the blueprint.

Example:
```mermaid
flowchart LR
  subgraph L["Get leads"]
    A["Referrals and inbound form"] --> B["B1: Owner replies by hand<br/><small>Owner, Gmail</small>"]
  end
  subgraph D["Deliver"]
    C["Collect client data"] --> E["B2: Build monthly report<br/><small>AM, Sheets + Slides, 3 h each</small>"]
  end
  B --> F{"Signs?"} -- "yes" --> C
  E --> G(["Client renews"])
  classDef pain fill:#e76f51,stroke:#a4442b,color:#fff
  classDef owner fill:#8ecae6,stroke:#3a86a8,color:#000
  classDef goal fill:#f4a259,stroke:#c4761f,color:#000
  class B,E pain
  class G goal
```

## 4. Map page (artifact)
The main way the owner sees the map. Write `items.json` in a temp folder: one card per bottleneck, biggest cost first.

```json
[{"tag": "B4", "title": "Monthly reports by hand", "detail": "3 h per client, 40 clients: 120 hours a month. Fix: client-reporting (new skill).", "at": "said at 01:53"}]
```

```bash
python3 .claude/skills/automation-build/scripts/map_page.py --mmd data/calls/<folder>/map.mmd \
  --title "<Company>: <the biggest finding>" --summary "<2 lines: what leaks, fix order>" \
  --note "Discovery call <YYYY-MM-DD>" --items <tmp>/items.json --items-title "Bottlenecks and fixes" \
  -o data/calls/<folder>/map.html
```

- Title is the finding ("reports eat 120 hours a month"), not just the company name.
- If artifact tools are available (`publish_files`), create the artifact from `map.html` (served as `index.html`), title `<Company> workflow map`. It starts private to the owner. Save the link in `notes.md` under `source:`. Republish to the same artifact when the map changes.
- The page loads Mermaid from a CDN, offers across or down layout and fit to screen, and lists the cards under the map. Phones open it laid out down.

## 5. PNG
For files, email and README use:
```bash
echo '{"args":["--no-sandbox"]}' > /tmp/pptr.json
npx -y -p @mermaid-js/mermaid-cli mmdc -i data/calls/<folder>/map.mmd -o data/calls/<folder>/map.png -s 2 -b white -p /tmp/pptr.json
```
If Chrome isn't found, add `"executablePath":"<path to chromium>"` to the JSON. If rendering fails, keep `map.mmd` (GitHub renders Mermaid on desktop) and say so in the report. Open the PNG and check it's readable before you report.
