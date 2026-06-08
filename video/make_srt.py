#!/usr/bin/env python3
"""
Build an .srt subtitle track from per-slide narration text + measured audio
durations. One slide's narration is split into sentence cues, and the slide's
audio duration is distributed across them proportionally by character count.

Usage:
    python video/make_srt.py --deck full --out video/out/slides.srt
    python video/make_srt.py --deck 5min --out video/out/slides_5min.srt

Requires the synthesized wavs in video/audio/<deck>/ (durations read via ffprobe).
Silent-hold slides (empty narration / no wav) contribute a fixed HOLD gap.
"""
import argparse
import glob
import os
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
HOLD = 3.0  # seconds for a silent title/Q&A hold


def wav_dur(path: str) -> float:
    if not os.path.exists(path):
        return HOLD
    out = subprocess.check_output(
        ["ffprobe", "-v", "quiet", "-of", "csv=p=0",
         "-show_entries", "format=duration", path])
    return float(out.strip())


def ts(t: float) -> str:
    h = int(t // 3600); t -= h * 3600
    m = int(t // 60); t -= m * 60
    s = int(t); ms = int(round((t - s) * 1000))
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def sentences(text: str):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p.strip() for p in parts if p.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--deck", required=True, choices=["full", "5min"])
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    narr_dir = os.path.join(HERE, "narration", args.deck)
    audio_dir = os.path.join(HERE, "audio", args.deck)
    slides = sorted(glob.glob(os.path.join(narr_dir, "slide_*.txt")))

    cues, idx, clock = [], 1, 0.0
    for txt in slides:
        name = os.path.splitext(os.path.basename(txt))[0]
        dur = wav_dur(os.path.join(audio_dir, f"{name}.wav"))
        body = open(txt).read().strip()
        segs = sentences(body)
        if not segs:                      # silent hold
            clock += dur
            continue
        total_chars = sum(len(s) for s in segs)
        t = clock
        for s in segs:
            seg_dur = dur * (len(s) / total_chars)
            cues.append((idx, t, t + seg_dur, s))
            t += seg_dur
            idx += 1
        clock += dur

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w") as f:
        for n, start, end, text in cues:
            f.write(f"{n}\n{ts(start)} --> {ts(end)}\n{text}\n\n")
    print(f"wrote {args.out} ({len(cues)} cues, {ts(clock)} total)")


if __name__ == "__main__":
    main()
