# Intake: get the call

Look in this order. Stop at the first hit. Ask the owner only if none work.

## 1. What the owner gave you
- A file path or an upload: use it. Video is fine (Zoom or Meet `.mp4`, screen recordings). Big video files: a Drive link works better than a chat upload.
- A Google Drive link: read it with the Drive connector. A Doc is a transcript: read its text. An audio or video file: download it (`download_file_content`) to a temp folder outside the repo.
- Pasted text: that's the transcript.

## 2. Files waiting in the calls folder
- Any audio or video in `data/calls/` or `data/calls/inbox/` that has no call folder yet (`.mp3 .m4a .wav .mp4 .mov .webm .ogg`).
- Any `.txt`, `.vtt`, `.srt`, `.docx` or `.md` there that isn't inside a call folder.

## 3. Google Drive (if connected)
- Google Meet saves recordings to the `Meet Recordings` folder and transcripts or Gemini notes as Docs next to them. Search Drive for files modified in the last 7 days with names like `Meet Recordings`, `Transcript`, `Notes by Gemini`, or the company name.
- Prefer the Meet transcript Doc: it already has speaker names. Use the recording only if there's no transcript.

## 4. Other tools
- Zoom: cloud recordings come with a `.vtt` transcript. Ask the owner to export it or drop it in `data/calls/`.
- Fathom, Otter, Fireflies, tl;dv: ask for the transcript export or the share link.

## 5. Which call is it
Match by date and name with Google Calendar (the event on that day with an outside guest) and `data/leads/leads.csv` (a row with that `call_date` or company). That gives the company, the people and their titles.

## The call folder
`data/calls/<YYYY-MM-DD>-<company-slug>/`, date of the call, company in lowercase with hyphens. Write a short `source:` line at the top of `notes.md`: where the recording lives (Drive link or file name), never the audio itself.

Add to the project's `.gitignore` if missing:
```
data/calls/**/*.mp3
data/calls/**/*.m4a
data/calls/**/*.wav
data/calls/**/*.mp4
data/calls/**/*.mov
data/calls/**/*.webm
data/calls/**/*.ogg
```

## Consent
Recording laws differ by country. If nothing shows the client knew the call was recorded (no mention in the transcript, no recording notice in the tool), tell the owner once in the report. Don't block the work.
