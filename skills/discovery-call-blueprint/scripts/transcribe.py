#!/usr/bin/env python3
"""Turn a call recording (audio or video) into a timestamped markdown transcript.

Engines:
  local       faster-whisper on this machine. Free, nothing uploaded. No speaker labels.
  assemblyai  AssemblyAI API with speaker labels. Uploads the audio. Needs an API key
              (ASSEMBLYAI_API_KEY, or a credential the network proxy adds for api.assemblyai.com).

Usage:
  python3 transcribe.py call.m4a -o raw-transcript.md
  python3 transcribe.py call.mp4 --engine assemblyai --language en -o raw-transcript.md
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request


def ts(seconds):
    s = int(seconds)
    h, m, s = s // 3600, (s % 3600) // 60, s % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def to_wav(src, tmpdir):
    """Extract 16 kHz mono audio with ffmpeg (handles video files too)."""
    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg not found. Install it (apt-get install ffmpeg or brew install ffmpeg).")
    out = os.path.join(tmpdir, "audio.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", "16000", out], check=True)
    return out


def local(path, model, language):
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("faster-whisper not installed. Run: pip install faster-whisper")
    import numpy as np
    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg not found. Install it (apt-get install ffmpeg or brew install ffmpeg).")
    # Decode with ffmpeg ourselves: avoids PyAV version clashes inside faster-whisper.
    pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                         check=True, capture_output=True).stdout
    audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768.0
    m = WhisperModel(model, device="auto", compute_type="int8")
    segments, info = m.transcribe(audio, language=language, vad_filter=True, beam_size=5)
    print(f"Language: {info.language} ({info.language_probability:.0%}), length {ts(info.duration)}", file=sys.stderr)
    turns, last_end = [], 0.0
    for seg in segments:
        text = seg.text.strip()
        if not text:
            continue
        # One line per segment keeps a timestamp at every likely speaker change.
        # A pause of 1 s or more starts a new block.
        turns.append({"start": seg.start, "speaker": None, "text": text, "gap": bool(turns) and seg.start - last_end >= 1.0})
        last_end = seg.end
        print(f"\r  transcribed {ts(seg.end)} / {ts(info.duration)}", end="", file=sys.stderr)
    print(file=sys.stderr)
    return turns, info.duration, "none (local Whisper): one line per segment, infer speakers"


def _api(url, key, data=None, raw=None):
    headers = {"authorization": key}
    if raw is not None:
        body, headers["content-type"] = raw, "application/octet-stream"
    elif data is not None:
        body, headers["content-type"] = json.dumps(data).encode(), "application/json"
    else:
        body = None
    req = urllib.request.Request(url, data=body, headers=headers, method="POST" if body is not None else "GET")
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.load(r)


def assemblyai(path, language):
    # A placeholder lets the network proxy swap in the saved credential.
    key = os.environ.get("ASSEMBLYAI_API_KEY", "proxy-injected")
    base = "https://api.assemblyai.com/v2"
    with tempfile.TemporaryDirectory() as tmp:
        wav = to_wav(path, tmp)
        with open(wav, "rb") as f:
            upload = _api(f"{base}/upload", key, raw=f.read())
    req = {"audio_url": upload["upload_url"], "speaker_labels": True}
    if language:
        req["language_code"] = language
    else:
        req["language_detection"] = True
    job = _api(f"{base}/transcript", key, data=req)
    while job["status"] not in ("completed", "error"):
        time.sleep(5)
        job = _api(f"{base}/transcript/{job['id']}", key)
        print(f"\r  status: {job['status']}", end="", file=sys.stderr)
    print(file=sys.stderr)
    if job["status"] == "error":
        sys.exit(f"AssemblyAI error: {job.get('error')}")
    turns = [{"start": u["start"] / 1000, "speaker": f"Speaker {u['speaker']}", "text": u["text"]}
             for u in job.get("utterances") or []]
    return turns, job.get("audio_duration") or 0, "from AssemblyAI (map Speaker A/B to names)"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file", help="audio or video file")
    p.add_argument("-o", "--out", help="output markdown file (default: stdout)")
    p.add_argument("--engine", choices=["local", "assemblyai"], default="local")
    p.add_argument("--model", default="small", help="local Whisper model: tiny, base, small, medium, large-v3")
    p.add_argument("--language", help="language code, e.g. en, vi. Default: detect")
    a = p.parse_args()
    if not os.path.isfile(a.file):
        sys.exit(f"Not found: {a.file}")

    if a.engine == "local":
        turns, duration, labels = local(a.file, a.model, a.language)
    else:
        turns, duration, labels = assemblyai(a.file, a.language)

    lines = [f"# Raw transcript: {os.path.basename(a.file)}", "",
             f"- Length: {ts(duration)}", f"- Engine: {a.engine}", f"- Speaker labels: {labels}", "", "---", ""]
    for t in turns:
        if t["speaker"]:
            lines += [f"**[{ts(t['start'])}] {t['speaker']}:** {t['text']}", ""]
        else:
            if t.get("gap"):
                lines.append("")
            lines.append(f"[{ts(t['start'])}] {t['text']}")
    text = "\n".join(lines)
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"Wrote {a.out}: {len(turns)} paragraphs, {ts(duration)}", file=sys.stderr)
    else:
        print(text)


if __name__ == "__main__":
    main()
