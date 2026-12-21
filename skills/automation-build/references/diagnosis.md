# Diagnosis draft (client-facing)

The owner's offer goes discovery call → diagnosis → build. This is the diagnosis. Claude drafts it, the owner reviews it, Claude sends it once the owner approves.

## Rules
- The owner's voice from `CLAUDE.md`. Short, plain, no jargon, no tool internals ("skills", "scheduled tasks", "Claude"): say what happens for them.
- Their words: quote them on each pain, with no timestamps.
- Only promises the owner can keep. No invented results, prices, timelines or case studies. Leave `[timeline]` for the owner.
- Price: follow the owner's pricing in `context/offer/`. Priced after the build (value-based): no price in the diagnosis. Otherwise leave `[price]` for the owner.
- One page. They read it on their phone.

## Shape
```markdown
Subject: What we heard, and where AI can help <Company>

Hi <Name>,

Thanks for the time on <day>. Here's what we heard and what we'd fix first.

**How work flows today**
<3 to 5 bullets, lead to delivery. Attach map.png.>

**Where time and money leak**
1. <Bottleneck>: "<their words>". <Cost, in their numbers.>
2. ...
3. ...

**What we'd automate, in order**
1. <Outcome for them>, <what changes day to day>. First results in <timeline>.
2. ...
3. ...

**What we still need to know**
- <Open questions from notes.md>

**How we work**
<From the owner's offer and pricing in `context/offer/`, 2 to 3 lines: what we build first, when and how it's handed over, how and when the price is set, payment terms if the offer sets them. Leave out what the offer doesn't say. Example for value-based pricing after the build: "We build first and hand it over on a call. On that call we agree the price together, based on the value it creates for you.">

**Next step**
<What was agreed on the call, or propose one: a 30-minute call to go through this.>

<Owner>
```

## Gmail draft
After writing `diagnosis-draft.md`:
- Mailbox: the one the project sends client email from (for example `from_account` and its connector in the lead-generation `sending.md`). Never another account. No Gmail connector: skip this, the owner sends it by hand.
- To: the client contact on the call (the calendar event guest or the leads table). Not sure who: leave `to` empty and say so in the report.
- In their thread when there is one (the lead's `thread` id), else a new email with the draft's subject.
- Attach `map.png` (inline is fine). Plain, short HTML; no Markdown.
- Write the draft id and link in `notes.md` under `diagnosis:`, with `status: waiting for owner`.

## Review and send
- The owner reviews in Gmail (edits there) or in chat. Changes asked in chat: make a new Gmail draft with them (an update drops the attachment), delete the old one, update `notes.md`.
- Send only when the owner says so for this client ("send the <Company> diagnosis", "approved, send it").
- Before sending, read the draft (`get_draft`): if `[timeline]`, `[price]` or any `[...]` is left, or `to` is empty, don't send. Tell the owner what's missing.
- Send the draft by its id, as the owner left it. Don't rewrite it. Then start the build.
- Not approved: the owner adds automations or bottlenecks instead. Add them to `notes.md`, the map, `blueprint.md`, skill briefs and the backlog (mark them `owner, not from the call`). Rewrite the diagnosis with them: a new Gmail draft with `map.png` (an update drops the attachment), delete the old one. Send it with the same checks, then start the build.
- After: `notes.md` `diagnosis: sent <YYYY-MM-DD>`, add the date to the lead's `notes` in the leads table, commit.
