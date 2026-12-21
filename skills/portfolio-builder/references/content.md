# Where each placeholder comes from

Short sentences, owner's voice, no em dashes. Text inside the script's single-quoted strings: escape `'` as `\'`.

## Rule: sell the offer, don't leak the process
The page is for leads. In the first screen they must see what the business sells and why to trust it.
- Show what the client gets, as outcomes. Never the business's own internal steps.
- Proof of the business's own system stays high level: a share on AI and 4 to 6 broad areas. No numbered step list, no internal steps (price handling, review loops, "what the AI missed"), no "not set up yet".
- No times of day, tool names or internal file names from the audit map.

## Head and nav
| Placeholder | Source |
|---|---|
| `{{BRAND}}` | business name (`context/business/`) |
| `{{META_DESCRIPTION}}` | 1 to 2 sentences: what the business sells, for whom, and the first step |
| `{{SEARCH_DESCRIPTION}}` | 2 to 4 plain sentences: what the page is, what visitors do on it, how it looks. Under 600 characters, no personal details |
| `{{CTA}}` | the first step in the offer, with "free" if it is free ("Book a free discovery call"). Used in the nav, hero, contact heading and contact button |

## Hero
| Placeholder | Source |
|---|---|
| `{{EYEBROW}}` | what the business sells, for whom, in a few words |
| `{{HEADLINE}}` | the promise, one sentence, naming the product the client buys (from the offer). Plain text, no colored words |
| `{{LEAD}}` | what it does for the client, then the ideal client, 1 to 2 sentences |
| `{{OFFER_NAME}}` | the product as the client owns it ("Your AIOS", "Your new site") |
| `{{OFFER_CARD_RIGHT}}` | a short label ("what it can run", "what you get") |
| `{{OFFER_ROW_1..4}}`, `{{OFFER_AREA_1..4}}` | what the product does for the client, one outcome per row, and the area it covers ("sales", "delivery", "admin"). From the offer and the services the business builds, not from its own audit map |
| `{{TRUST_1}}`, `{{TRUST_2}}` | the two strongest reasons to trust: a guarantee, how pricing works, no new tools to learn |
| `{{TRUST_3}}` | one line on running the business on its own product ("We run <brand> on our own AIOS."). It links to the proof section with the AI share |

## Process tabs
`steps` in the script, 3 to 5 tabs: the engagement as the client lives it (first call, diagnosis, build, handover), not the business's internal workflow. Per tab: tab label, headline, one-sentence text, who's involved, 3 items tagged `ai` or `you` (shown as AI and Human). `{{PROCESS_SUB}}`: one line on how the engagement works, including how pricing works if the offer says.

## Our own system (proof)
From the latest audit map: count step boxes by class (decisions and the goal don't count). Red (bottleneck) and gray (not set up) steps count as human: someone does them now.
| Placeholder | Value |
|---|---|
| `{{AI_STEPS}}`, `{{ALL_STEPS}}` | counts |
| `{{AI_SHARE}}` | AI ÷ all, rounded |
| `{{AI_PCT}}`, `{{HUMAN_PCT}}` | exact percentages for the bar widths (they add to 100) |
| `{{AREA_AI_1..4}}`, `{{AREA_HUMAN_1..2}}` | broad areas of the business, 2 to 4 words each ("Lead finding", "Discovery calls"). Group the map's steps, don't list them. Add or remove `<li>` rows, keep an even number |
| `{{PROOF_HEADLINE}}`, `{{PROOF_SUB}}` | "We run <brand> on our own <product>." and one line on what's left for humans |
| `{{WHY_1..4_TITLE}}`, `{{WHY_1..4_TEXT}}` | 4 reasons to trust, a short title and one sentence each: pricing or guarantee, tools, the human in the loop, open work they can check |

## Testimonials and proof
| Placeholder | Source |
|---|---|
| `{{TESTIMONIALS_SUB}}` | one line; until the first testimonial, say what the proof card shows |
| `{{PROOF_CARD_*}}`, `{{TAG_n}}`, `{{POINT_n}}` | a real result, or a demo run labelled "demo" in the label and the note. Add or remove `<li>` rows |
| Instagram buttons (`#ig`, `#ig2`) | handle known: `<a class="btn sec" href="https://instagram.com/<handle>">Instagram</a>`. Unknown: leave "coming soon". Other networks the same way |

## Free repo
The business's public skills or code repo, as a free sample of its work.
| Placeholder | Source |
|---|---|
| `{{REPO_NAME}}`, `{{REPO_URL}}`, `{{REPO_LICENSE}}` | `owner/repo`, its GitHub link, "Open source, MIT license" |
| `{{REPO_SUB}}` | one line: what's in it and that it's free to use |
| `{{SKILL_n}}`, `{{SKILL_n_TEXT}}` | one row per public skill (folder name, one sentence on what it does for the reader). Only skills in the public repo; never internal ones. Add or remove `<li>` rows |

No public repo: remove the section and its nav link.

## Contact
`{{EMAIL}}` (only with the owner's OK), `{{EMAIL_SUBJECT}}` (URL-encoded, e.g. `Free%20discovery%20call`), `{{OWNER}}` (first name), `{{CONTACT_SUB}}` (what the first call is, and that it's free if it is), `{{FOOTER_LINE}}` (where and who they work with).
