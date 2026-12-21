---
name: portfolio-builder
description: Builds a one-page portfolio site for a service business, in a crisp design-engineering style (Emil Kowalski's principles): hero that shows what the business sells and why to trust it, how-we-work tabs, proof of its own system on AI (high level, no internal process), a sideways video testimonial reel that opens wide on click, a free repo section, contact, and a light and dark switch. Fills it from the business's own files and its business-audit map, then keeps it updated as testimonials come in. Use when the user says "build my portfolio", "portfolio site", "make a website for my business", "add a testimonial to the site", or "update the portfolio".
---

# Portfolio builder

A one-page portfolio that sells the business with proof, not claims, and grows as client testimonials come in.

## When to use
- The owner wants a portfolio or one-page site for their business.
- A new testimonial, proof point or service should go on the site.
- The owner asks for a change to the site's look or wording.

## Inputs
Read first, ask only for what's missing:
- `CLAUDE.md` and `context/` (business, offer, ideal client, voice).
- The latest business audit (newest folder in `context/audit/`, its `workflow.md` and `workflow-map.mmd`): the AI share and the broad areas in the proof section come from it. Its steps never go on the page one by one. No map: run the `business-audit` skill first, or ask the owner to skip the proof section.
- Public contact details the owner wants shown (email, social handles). Ask before putting an email address on a page.
- The business's public repo, if it has one, for the Free repo section (only skills in that repo, never internal ones).
- Testimonials: only those the client said yes to posting.

## Steps
1. **Copy** `assets/portfolio.html` to `site/portfolio/index.html` (or the folder the owner names).
2. **Fill every `{{...}}`** from the inputs: `references/content.md` says where each one comes from, and its rule: sell the offer, don't leak the process. Owner's voice from `CLAUDE.md`. No invented clients, numbers, quotes or results.
3. **Sections the business can't fill yet** stay honest: a demo labelled as a demo, "coming soon" for a testimonial or social link, or remove the section. Never fake proof.
4. **Check** no `{{` is left, then open the page in a browser at desktop and phone width, in light and dark mode: no errors, nothing cut off, tabs, reel, video view and theme switch all work. Fix what's off. Design rules: `references/design.md`.
5. **Publish** as an artifact when artifact tools exist (title `<Brand> portfolio`), private to the owner until they share it. Republish to the same artifact on every change. For a public web address, offer GitHub Pages or any static host (one HTML file plus video files).
6. **Commit** the site folder.
7. **Report**: the link, what's filled, what's still a placeholder (missing handle, no testimonials yet), and that a shared page shows the contact details publicly.

## Adding a testimonial
- Only with the client's OK to post, said on the recording or in writing.
- Square (1:1) mp4 under a minute, next to the page (`site/portfolio/videos/<client>.mp4`). Cut from a call recording with `ffmpeg`, cropped to the shorter side.
- Add `{name, role, video}` to the `testimonials` list in the page's script (name and company exactly as the client approved). The placeholders disappear once the list has an entry.
- Optional proof line in the proof card: bottleneck, what was built, the result in the client's numbers. The owner checks it before it goes up.
- Republish with the video files included.

## Output
- `site/portfolio/index.html` (plus `videos/` when there are testimonials).
- The portfolio artifact link.

## Quality check
- [ ] No `{{` left; the page runs with no script errors.
- [ ] Every number and claim traces to the business's files, the audit map or the owner's words.
- [ ] The first screen says what the business sells and why to trust it. No internal process steps anywhere on the page.
- [ ] Testimonials only with the client's OK; demos labelled as demos.
- [ ] Works at phone width, in light and dark, with reduced motion.
- [ ] No passwords, keys or private client data on the page.

## References
- `references/content.md`: where each placeholder comes from.
- `references/design.md`: the design and motion rules the page follows.
- `assets/portfolio.html`: the page template.
