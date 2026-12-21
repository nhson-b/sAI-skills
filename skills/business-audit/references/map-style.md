# Map style

## Mermaid rules
- `flowchart LR`. One `subgraph` per stage. About 25 boxes at most.
- Box text: verb first, short ("Send first emails"). Second line in `<br/><small>who, tool, timing</small>`.
- Decisions are diamonds `{"Pays?"}`; the goal is a stadium `(["Paid client<br/><small>goal: 2 by Mar 31</small>"])`.
- Bottleneck boxes start with their number: `"B1: Send first emails<br/><small>1 mailbox, 10 a day</small>"`.
- Labelled arrows for yes/no and hand-offs. Dotted arrows (`-.->`) for side paths and loops (proof back into outreach).
- No `→` inside labels (renders badly in the PNG): write "then" or "to".
- First two lines are comments: the title with the date, then the legend.

## Colors
```
  classDef ai fill:#90be6d,stroke:#5a8a3a,color:#000
  classDef owner fill:#8ecae6,stroke:#3a86a8,color:#000
  classDef pain fill:#e76f51,stroke:#a4442b,color:#fff
  classDef gap fill:#eeeeee,stroke:#888,color:#333,stroke-dasharray:5 4
  classDef goal fill:#f4a259,stroke:#c4761f,color:#000
```
Legend comment: `%% Green: runs on AI. Blue: needs a human. Red: bottleneck. Grey dashed: not set up yet. Orange: goal.`

## Example
```mermaid
flowchart LR
  subgraph L["Get customers"]
    A1["Find leads<br/><small>AI, daily</small>"] --> A2["B1: Send first emails<br/><small>AI, 1 mailbox, 10 a day</small>"]
  end
  subgraph S["Sell"]
    S1{"Replies yes?"} -- "yes" --> S2["Sales call<br/><small>Owner</small>"]
  end
  subgraph P["Get paid"]
    P1["Invoice<br/><small>not set up</small>"] --> G1(["Paid client"])
  end
  A2 --> S1
  S2 --> P1
  classDef ai fill:#90be6d,stroke:#5a8a3a,color:#000
  classDef owner fill:#8ecae6,stroke:#3a86a8,color:#000
  classDef pain fill:#e76f51,stroke:#a4442b,color:#fff
  classDef gap fill:#eeeeee,stroke:#888,color:#333,stroke-dasharray:5 4
  classDef goal fill:#f4a259,stroke:#c4761f,color:#000
  class A1 ai
  class A2 pain
  class S2 owner
  class P1 gap
  class G1 goal
```

## Map page
`items.json` in a temp folder, one card per bottleneck, biggest first:
```json
[{"tag": "B1", "title": "One mailbox caps the quarter", "detail": "Cost, in numbers. Fix: ...", "at": "estimate: sending limits + benchmarks"}]
```
```bash
python3 <skill>/scripts/map_page.py --mmd context/business/workflow-map.mmd \
  --title "<Business>: <the main finding>" --summary "<what runs on AI, what the owner does, what leaks, fix order>" \
  --note "<Business> workflow, <YYYY-MM-DD>" --items <tmp>/items.json --items-title "Bottlenecks and fixes" \
  -o context/business/workflow-map.html
```
Keep `items.json` up to date between rounds of corrections (save it beside the `.mmd` if the session may end).

## PNG
```bash
echo '{"args":["--no-sandbox"]}' > <tmp>/pptr.json
npx -y -p @mermaid-js/mermaid-cli mmdc -i context/business/workflow-map.mmd -o context/business/workflow-map.png -s 2 -b white -p <tmp>/pptr.json
```
If Chrome isn't found, add `"executablePath":"<path to chromium>"` to the JSON. Open the PNG and check it reads before reporting.
