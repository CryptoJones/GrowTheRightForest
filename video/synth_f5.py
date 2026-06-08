#!/usr/bin/env python3
"""
Synthesize per-slide narration in Aaron's cloned voice with F5-TTS.  GPU step.

Runs on the CUDA box (pluto, 12 GB) inside the F5 venv. Mirrors the AKC-Neuromancer
render recipe exactly: f5_tts.api.F5TTS().infer(ref_file, ref_text, gen_text, ...).

Usage (on the GPU box, repo synced there):
    /path/to/.f5/bin/python video/synth_f5.py --deck full  --ref /path/aaron_ref.wav
    /path/to/.f5/bin/python video/synth_f5.py --deck 5min  --ref /path/aaron_ref.wav

Reads : video/narration/<deck>/slide_NN.txt
Writes: video/audio/<deck>/slide_NN.wav   (24 kHz mono, silence-trimmed)
"""
import argparse
import glob
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--deck", required=True, choices=["full", "5min"])
    ap.add_argument("--ref", required=True, help="path to aaron_ref.wav")
    ap.add_argument("--ref-text", default=None,
                    help="reference transcript (defaults to <ref>.txt sibling)")
    args = ap.parse_args()

    ref_text_path = args.ref_text or os.path.splitext(args.ref)[0] + ".txt"
    ref_text = open(ref_text_path).read().strip()

    in_dir = os.path.join(HERE, "narration", args.deck)
    out_dir = os.path.join(HERE, "audio", args.deck)
    os.makedirs(out_dir, exist_ok=True)

    slides = sorted(glob.glob(os.path.join(in_dir, "slide_*.txt")))
    if not slides:
        raise SystemExit(f"no narration in {in_dir} — run build_narration.py first")

    print("loading F5-TTS model...", flush=True)
    from f5_tts.api import F5TTS
    f5 = F5TTS()
    print("model loaded", flush=True)

    for txt in slides:
        gen = open(txt).read().strip()
        name = os.path.splitext(os.path.basename(txt))[0]
        out_path = os.path.join(out_dir, f"{name}.wav")
        if not gen:
            print(f"SKIP {name} (empty narration → silent hold)", flush=True)
            continue
        print(f"render {name}: {len(gen)} chars ...", flush=True)
        # Pinned for consistency across slides: same ref, default seed/speed.
        f5.infer(ref_file=args.ref, ref_text=ref_text, gen_text=gen,
                 file_wave=out_path, remove_silence=True)
        print(f"  -> {out_path}", flush=True)

    print("ALL_DONE", flush=True)


if __name__ == "__main__":
    main()
