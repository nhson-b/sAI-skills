# Transcript

## 1. Transcribe (audio or video only)
Works the same for video (`.mp4 .mov .webm`): the audio is pulled out with ffmpeg. Run from the project root:

```bash
python3 .claude/skills/discovery-call-blueprint/scripts/transcribe.py <file> -o data/calls/<folder>/raw-transcript.md
```

- Default engine: `local` (faster-whisper on this machine, free, no upload). Model `small` by default; `--model medium` is more accurate and slower. Needs `pip install faster-whisper` and ffmpeg.
- `--engine assemblyai`: real speaker labels (diarization). Uploads the audio to AssemblyAI. Needs an AssemblyAI API key, saved as a credential for `api.assemblyai.com` or in `ASSEMBLYAI_API_KEY`. Use it when the owner has set it up; otherwise local.
- `--language vi` (or `en`, ...) forces a language; default detects it.
- Speed: a 3.5-minute call took about 40 seconds on CPU with `small`, so a 1-hour call takes roughly 10 to 20 minutes. Run it in the background and keep going.

Delete `raw-transcript.md` once `transcript.md` is written.

## 2. Clean
From the raw transcript (or a Meet, Zoom or pasted transcript):
- Keep every word of substance. Cut only filler ("um", "you know"), false starts and repeated words.
- Fix obvious mishearings from context: company names, tool names (HubSpot, ClickUp, Slack, GoHighLevel), people's names from the calendar invite. If unsure, keep the word and add `[?]`.
- Never summarize inside the transcript. Summaries go in `notes.md`.
- Keep the language spoken on the call. Notes, map and blueprint are in the owner's working language.

## 3. Speakers
- Use real names: the owner's from `CLAUDE.md`, the client's from the invite or the call ("Hi, I'm Anna").
- Meet, Zoom and AssemblyAI give speaker labels: map them to names.
- Local Whisper has no speaker labels. Its raw output is one timestamped line per segment, with a blank line after each pause. Infer speakers: the owner asks the questions and explains the offer; the client describes their business. A turn can start mid-line ("...one of them signed elsewhere. Ouch! Who handles..."): split there and give the new turn the timestamp of its line, or the next line's if it starts near the end. Then put this line at the top: `Speaker labels inferred from content. Check any line marked [speaker?].`

## 4. Format
```markdown
# Discovery call: <Company>, <YYYY-MM-DD>

- People: <Owner> (<owner company>), <Name> (<title>, <company>)
- Length: <mm> min
- Source: <Drive link or file name>
- Speaker labels: <from Meet | from AssemblyAI | inferred>

---

**[00:00] <Owner>:** ...

**[00:42] <Name>:** ...
```

One paragraph per turn. Timestamp at the start of each turn, `[mm:ss]` or `[h:mm:ss]`.
