# Talk videos — narrated in Aaron's cloned voice (F5-TTS)

Builds a narrated MP4 of each deck: every slide is shown for exactly the length of
its narration, spoken in Aaron's voice via **F5-TTS** voice cloning, with soft
`.srt` subtitles. Same method used for the *Databases for Hackers* videos; same
mastering chain as `AKC-Neuromancer` (`loudnorm=I=-16:TP=-1.5:LRA=11`).

The work splits across two machines:

- **GPU box (pluto, 12 GB CUDA)** — F5-TTS synthesis (`synth_f5.py`).
- **Any box with ffmpeg + poppler (the Mac)** — narration extraction, slide render,
  video assembly (`build_narration.py`, `build_video.sh`).

The cloned voice = `aaron_ref.wav` (+ `aaron_ref.txt` transcript). The voice sample
is **deliberately not committed** to this public repo — copy it to the GPU box
directly (it currently lives on ronin28 at
`~/Source/repos/AKC-Neuromancer/reference/aaron_ref.{wav,txt}`).

## Pipeline

```
talks/*.md ──build_narration.py──▶ narration/<deck>/slide_NN.txt   (Mac)
                                          │
                          synth_f5.py (F5-TTS, aaron_ref.wav)      (pluto/GPU)
                                          ▼
                                  audio/<deck>/slide_NN.wav
                                          │
slides*.pdf ───────────build_video.sh (+ make_srt.py)─────────────▶ out/<deck>.mp4 + .srt  (Mac)
```

`<deck>` is `full` (15 slides, from `slides.pdf`) or `5min` (7 slides, from `slides_5min.pdf`).

## Run it

**1. Extract narration (Mac):**
```bash
python3 video/build_narration.py        # writes video/narration/{full,5min}/slide_NN.txt
```

**2. Synthesize on the GPU box (pluto):**
```bash
# one-time:
video/setup_pluto.sh ~/.f5               # creates the F5 venv, smoke-tests CUDA
# copy the voice sample over (from ronin28), then sync this repo to pluto, then:
~/.f5/bin/python video/synth_f5.py --deck full --ref ~/aaron_ref.wav
~/.f5/bin/python video/synth_f5.py --deck 5min --ref ~/aaron_ref.wav
# copy video/audio/ back to the Mac
```

**3. Assemble the videos (Mac):**
```bash
video/build_video.sh full slides.pdf      video/out/slides.mp4
video/build_video.sh 5min slides_5min.pdf video/out/slides_5min.mp4
```

Outputs: `video/out/slides.mp4`, `video/out/slides_5min.mp4`, plus sidecar `.srt`.

## Notes

- Title / Q&A slides have no narration → shown as a fixed 3-second hold.
- `build_narration.py` normalizes read-aloud tokens (e.g. `F5-TTS` → "F5 text-to-speech",
  `STITCH_FINAL` → "stitch-final", `OODA` → "OO-DA").
- Audio (`audio/`), intermediates (`work/`), and finished MP4s (`out/`) are gitignored;
  the narration text (`narration/`) is committed.
