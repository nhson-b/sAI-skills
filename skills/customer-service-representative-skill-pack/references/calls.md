# Calls

This is everything after a call, whether a person or a voice agent (`phone.md`) took it.

Input: a recording, transcript or rough notes in `data/support/calls/`, or pasted. A recording it can't open: ask for the transcript.

Write:
1. Who, when, what they wanted.
2. What was done or said.
3. Every promise, with owner and date.
4. Anything said that no card supports: flag it.
5. A follow-up message, under 120 words. Send it when `mode: send` and it only repeats what was agreed on the call; a money change or complaint stays a draft.

Log the case with `python .claude/skills/customer-service-representative-skill-pack/scripts/cases.py log` (`--thread` = the file name, `--channel phone`), with the promise date as `--due`. Move the file to `data/support/calls/done/`.
Recordings need the caller to be told, per local law. Remind the owner once, at setup.
