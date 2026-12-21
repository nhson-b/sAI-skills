# Where each placeholder comes from

Short sentences, owner's voice, no em dashes. Text inside the script's single-quoted strings: escape `'` as `\'`.

## Head and nav
| Placeholder | Source |
|---|---|
| `{{BRAND}}` | business name (`context/business/`) |
| `{{SEARCH_DESCRIPTION}}` | 2 to 4 plain sentences: what the page is, what visitors do on it, how it looks. Under 600 characters, no personal details |
| `{{SERVICES_NAV}}`, `{{SERVICES_TITLE}}`, `{{SERVICES_SUB}}` | what the business sells or builds ("Skills", "Services", "What we build") |
| `{{CTA}}`, `{{CTA_SHORT}}` | the first step in the offer ("Book a discovery call" / "Book a call") |

## Hero
| Placeholder | Source |
|---|---|
| `{{EYEBROW}}` | who it's for, in a few words |
| `{{HEADLINE}}` | the promise, one sentence, from the offer. Plain text, no colored words |
| `{{LEAD}}` | ideal client and how the work goes, 1 to 2 sentences |
| `{{HERO_ROW_1..4}}`, `{{WHEN_1..4}}` | green steps from the audit map that a client would care about, with their timing (a time of day, "after call", "daily") |
| `{{HERO_ROW_HUMAN}}`, `{{WHEN_HUMAN}}` | one blue step (the human part) |

## Process tabs
`steps` in the script, 3 to 5 tabs, from the audit map's stages as the client lives them. Per tab: tab label, headline, one-sentence text, who's involved, 3 items tagged `ai` or `you` (shown as AI and Human). `{{PROCESS_SUB}}`: one line on how the engagement works, including how pricing works if the offer says.

## Proof (share on AI)
From the audit map: count step boxes by class (decisions and the goal don't count).
| Placeholder | Value |
|---|---|
| `{{AI_STEPS}}`, `{{HUMAN_STEPS}}`, `{{GAP_STEPS}}`, `{{ALL_STEPS}}` | counts |
| `{{AI_SHARE}}` | AI ÷ all, rounded |
| `{{AI_PCT}}`, `{{HUMAN_PCT}}`, `{{GAP_PCT}}` | exact percentages for the bar widths (they add to 100) |
| `{{MAP_STEPS}}` | every green and blue step as `['ai','Send first emails'],['you','Discovery call']`, green first |
| `{{PROOF_HEADLINE}}`, `{{PROOF_SUB}}` | "We run <brand> on the AI we sell." and what's left for humans |

Red (bottleneck) steps count as AI or human by who does them now; say so in the sub line if it matters.

## Testimonials and proof
| Placeholder | Source |
|---|---|
| `{{TESTIMONIALS_SUB}}` | one line; until the first testimonial, say what the proof card shows |
| `{{PROOF_CARD_*}}`, `{{TAG_n}}`, `{{POINT_n}}` | a real result, or a demo run labelled "demo" in the label and the note. Add or remove `<li>` rows |
| Instagram buttons (`#ig`, `#ig2`) | handle known: `<a class="btn sec" href="https://instagram.com/<handle>">Instagram</a>`. Unknown: leave "coming soon". Other networks the same way |

## Services
3 cards (or 6): name, one sentence, a small tag, a link (repo folder, page or anchor). No link: change `<a class="card ...">` to `<div class="card ...">`.

## Contact
`{{EMAIL}}` (only with the owner's OK), `{{EMAIL_SUBJECT}}` (URL-encoded, e.g. `Discovery%20call`), `{{OWNER}}` (first name), `{{CONTACT_SUB}}` (what the first call is), `{{FOOTER_LINE}}` (where and who they work with).
