# Calls

Claude doesn't answer the phone. It does everything after.

Input: a recording, transcript or rough notes in `data/support/calls/`, or pasted. A recording it can't open: ask for the transcript.

Write:
1. Who, when, what they wanted.
2. What was done or said.
3. Every promise, with owner and date.
4. Anything said that no card supports: flag it.
5. A follow-up message draft, under 120 words.

Log the case with `scripts/cases.py`, with the promise date as `--due`. Move the file to `data/support/calls/done/`.
Recordings need the caller to be told, per local law. Remind the owner once, at setup.
