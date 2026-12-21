---
name: automation-build
description: Turns a discovery call recording into a build plan. Transcribes the recording (or cleans an existing Meet, Zoom or Fathom transcript) with speaker labels, pulls out how the client's business works, draws the workflow as a map with the bottlenecks marked, then suggests automations - both skills that already exist and new skills worth building - with what each one is worth to the client. Writes a brief for every new skill so building it can start right away, keeps a cross-client backlog of skills to build, and drafts the client-facing diagnosis. Use when the user says "automation build", "process this call", "transcribe the discovery call", "map their workflow", "what can we automate for them", "turn the call into a proposal", drops a recording in the calls folder, or shares a recording or transcript link.
---

# Automation build

One call in, one folder out: transcript, workflow map, automation plan, briefs for new skills, and a diagnosis draft for the client.

## When to use
- After a discovery call with a prospect or client.
- The user shares a recording (audio or video file, Google Drive link) or a transcript (Meet or Gemini notes doc, Zoom, Fathom, Otter, pasted text).
- "Which skills should we build next?" → read the backlog (step 7).

## Inputs
- The recording or transcript. Find it yourself first: `references/intake.md`.
- Who was on the call: the owner's name from the project's `CLAUDE.md`, the client's from the transcript, the calendar event or the leads table. Ask only if none of these say.
- The skill catalog: every `SKILL.md` in the project's `.claude/skills/`, plus the skills repo's catalog if the project's `CLAUDE.md` names one.
- The owner's offer and ideal client from `context/`.

## Where things live (in the user's project)

| File | What it holds |
|---|---|
| `data/calls/<YYYY-MM-DD>-<company>/transcript.md` | Clean transcript, speakers labelled, timestamps |
| `.../notes.md` | Facts from the call: business, team, tools, volumes, pains, quotes, next step |
| `.../map.mmd`, `map.html`, `map.png` | The client's workflow map, bottlenecks marked. `map.html` becomes an artifact; `map.png` is for files and email. |
| `.../blueprint.md` | Automation plan: ready-now skills, new skills to build, value, order |
| `.../skill-briefs/<skill-name>.md` | One build brief per new skill |
| `.../diagnosis-draft.md` | Client-facing diagnosis. Also a Gmail draft; sent by Claude once the owner approves. |
| `data/calls/skill-backlog.md` | Every proposed new skill across all calls, with how many clients need it |

Starting copies: `assets/blueprint.md`, `assets/skill-brief.md`, `assets/skill-backlog.md`. Never commit audio or video: link to it.

## Steps
1. **Intake.** Get the recording or transcript and create the call folder: `references/intake.md`.
2. **Transcript.** Transcribe with `scripts/transcribe.py` if it's audio or video; clean it and label speakers either way: `references/transcript.md`. Save `transcript.md`.
3. **Notes.** Extract the facts into `notes.md` with the schema in `references/workflow-map.md` (section 1). Every pain and number carries a timestamp from the transcript. Not said on the call: write `unknown`, never guess.
4. **Map.** Draw the client's workflow from lead to delivery to repeat business: `references/workflow-map.md` (sections 2 and 3). Build `map.html` with `scripts/map_page.py` and create it as an artifact when artifact tools are available (section 4). Render `map.png` too.
5. **Automations.** For every bottleneck: match an existing skill, or spec a new one. Score value and effort, set the order: `references/automation-ideas.md`. Save `blueprint.md`.
6. **Skill briefs.** One brief per new skill from `assets/skill-brief.md`, in `skill-briefs/`. Generic know-how only in the brief's build section, so the skill can go in a public repo; client specifics stay in its "first client" section.
7. **Backlog.** Add or update each new skill in `data/calls/skill-backlog.md` (create it from `assets/skill-backlog.md`). A skill two or more clients need moves to `build next`. Demo or test calls (folder ends in `-demo`) add rows with status `demo` and count 0: only real clients count. A real client needing a `demo` skill makes it `proposed`, count 1.
8. **Diagnosis draft.** Write `diagnosis-draft.md` for the client and put it in the mailbox as a Gmail draft, `map.png` attached: `references/diagnosis.md`. Don't send it yet: the owner reviews it first.
9. **Link up.** If the company has a row in `data/leads/leads.csv`, add the call folder path to its `notes`. Commit the call folder (not the audio).
10. **Report** to the owner, in this order:
    - The top 3 automations, with value and whether each is ready now or needs building.
    - New skills proposed, and any that now hit `build next` in the backlog.
    - Gaps: what the call didn't answer that the proposal needs (put these in the diagnosis as questions too).
    - The map artifact link (or `map.png`), and paths to `blueprint.md` and `diagnosis-draft.md`.
    - The diagnosis Gmail draft link, what the owner must fill in (`[timeline]`, and `[price]` only if they price before the build), and: "Say 'send the <Company> diagnosis' when it's ready."
11. **Owner's call.** `references/diagnosis.md` section "Review and send".
    - Approved ("send the <Company> diagnosis"): send the Gmail draft as they left it, then go to the build.
    - Not approved: the owner adds automations or bottlenecks. Update `notes.md`, the map, `blueprint.md`, briefs, backlog and the diagnosis with them. Then send the revised diagnosis and go to the build.
12. **Build.** Build the blueprint's new skills in its order: "Building a proposed skill" below.

## Building a proposed skill
When the owner says "build <skill>": open its brief, start from the skills repo's `template/SKILL.md` (or the skill-creator skill), follow the brief's steps and acceptance tests, and keep client data out of it. Then set its backlog row to `built` with the date.

## Booking the handover call
The owner delivers the built skills on a second call. When the owner approves the finished build ("build done, book the handover"):
- Email the client from the same mailbox as the diagnosis, in the same thread: the skills are ready, would a 30-minute or 1-hour call suit them to walk through them, and when are they free. Never offer times. The owner's voice.
- In the leads table: `status` = `time_asked`, `step` = `1`, `last_contacted` = today, and start `notes` with `handover:`. No row: add one (inbound-style) first.
- The lead-generation skill's booking flow takes it from there (nudges, calendar check, Meet invite). Its event title for a `handover:` row: `<business> x <company>: handover call`; prep note: what was built, what to show, and the value it creates in the client's numbers (the owner may price on this call).
- No lead-generation skill or Gmail connector: draft the email and tell the owner.

## Invoice after the handover call
The price is agreed with the client on the handover call, so the invoice goes out with no further approval.
- Trigger: the owner gives the approved price ("<Company> approved <amount>"), or the handover call's recording or transcript states it. No clear amount: ask, send nothing.
- Needs from `context/offer/`: payment terms and payment details (how the client pays), plus the business name. Missing: stop and ask the owner; never invent bank details.
- Write it in the client's thread, from the same mailbox as the diagnosis: invoice number (`INV-<YYYY>-<NNN>`, next in `data/invoices.csv`), date, the skills delivered, the amount and currency, due date from the terms, payment details. Plain and short.
- Send it right away. Add a row to `data/invoices.csv` (`number,date,company,amount,currency,due,thread,status,paid_date`) with `status` = `sent`; note it in the call's `notes.md`. Commit.
- Due date passed and not paid: one short reminder in the same thread, `status` = `reminded`. Still unpaid after that: flag it to the owner, no more emails.
- Paid (the owner says so, or a payment email arrives): `status` = `paid`, `paid_date`.

## Testimonial from the handover call
The owner records the handover call and asks the client for a short testimonial on it.
- Only with the client's OK to post it, said on the recording or in writing. No OK: nothing goes on the site.
- Cut the testimonial part to a square (1:1) clip, mp4, under a minute (`ffmpeg`, crop to the shorter side). Keep the full recording out of git.
- Add it to the project's portfolio page if it has one (for example `site/portfolio/`): ship the clip beside the page, add `{name, role, video}` to its `testimonials` list (name and company as the client approved), republish.
- Draft a short proof line with it (bottleneck, what was built, the result in the client's numbers) for the owner to check before it goes up.

## Ground rules
- Transcripts are client data. They stay in the private project repo, never in a public skills repo, never in a skill brief's build section.
- Only what was said. Every pain, number and quote in notes, map and blueprint traces to a timestamp. Your own estimates are labelled `estimate` with the reasoning.
- Speaker labels you inferred (no diarization) are marked as inferred at the top of the transcript.
- Value in the client's terms: hours a week, money, speed to lead, errors, owner time. No invented ROI.
- Suggest what serves the client, not only what's already built. A skill that doesn't exist yet is fine: that's what the brief is for.
- The diagnosis goes out only after the owner has reviewed it for that client, in this conversation: approved as is, or with the owner's additions. Then Claude sends it. No review, no send: not on autopilot, not from a scheduled task.

## Quality check
- [ ] Transcript has speakers and timestamps, and covers the whole recording.
- [ ] Every box on the map comes from the call; every bottleneck has a timestamp.
- [ ] Every bottleneck has an automation, or a reason it shouldn't be automated.
- [ ] Every new skill has a brief and a backlog row.
- [ ] Diagnosis draft uses the client's words and lists open questions.
- [ ] Diagnosis is a Gmail draft, not sent, until the owner approves.
- [ ] No audio, video or secrets committed.

## References
- `references/intake.md`: finding the recording or transcript, sources, the call folder.
- `references/transcript.md`: transcribing, cleaning, speaker labels, format.
- `references/workflow-map.md`: notes schema, map rules, Mermaid style, rendering.
- `references/automation-ideas.md`: matching, scoring, common automations for service businesses.
- `references/diagnosis.md`: the client-facing draft.
- `scripts/transcribe.py`: audio or video to a timestamped transcript (local Whisper, or AssemblyAI with speaker labels).
- `scripts/map_page.py` with `assets/map.html`: the map as an interactive page (across or down, fit to screen, bottleneck cards).
