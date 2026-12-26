# Answering the phone

Claude can't pick up a call itself. An AI voice agent can, on the business's own number. It's a separate service the owner signs up and pays for. The pack is free; the phone service isn't.

## Set up (only if they take calls)
1. Ask: should AI answer calls: always, only out of hours, or only when nobody picks up? Suggest the last.
2. Find current voice agent services that work with their phone system or help desk. Check each one's own pages for what it does and costs. Suggest one.
3. The owner creates the account and pays. Never do either for them.
4. Write the agent's instructions from `data/support/cards.md`, `data/support/guide/` and the profile, with the rules below. Set it up with their connector or API, or hand them the text and where to paste it.
5. Test with 10 calls before real callers: easy, angry, unclear, a refund demand, "I want a person". It must transfer or take a message every time it should.
6. Transcripts go to `data/support/calls/` or are sent to the inbox, so `calls.md` picks them up.

No service yet: people keep answering, and Claude does the notes and follow-ups.

"Pause" or `status: off` also means switching the voice agent off (or to take messages only) in its own settings. Claude says so and does it if connected.

## Rules for the agent
- Say it's an AI assistant and that the call is recorded, as local law requires.
- Answer only from the cards and the product guide. Otherwise take a message and say when someone will call back.
- Transfer or take a message at once for: money, cancel, complaint, safety, a vulnerable caller, or "I want a person".
- Risk to someone's life: give the local emergency number first, then transfer.
- Never take card or bank numbers. Never promise what a card doesn't say.
- Refresh its instructions whenever the cards change (the daily run checks).
