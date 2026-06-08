#!/usr/bin/env python3
"""
Extract per-slide narration text for the "Grow the Right Forest" talk videos.

Narration source = the **Say:** lines from the talk markdown (purpose-written to be
read aloud). The rendered decks have a few slides the script doesn't (title card,
about-me, Q&A), so those get short authored lines here. Output maps 1:1 to the
RENDERED slide order in build_slides.py / build_slides_5min.py.

Writes:  video/narration/full/slide_NN.txt   (15 slides)
         video/narration/5min/slide_NN.txt   ( 7 slides)

These .txt files are the gen_text fed to F5-TTS on the GPU box (see synth_f5.py).
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)

FULL_MD = os.path.join(REPO, "talks", "grow_the_right_forest.md")
MIN_MD  = os.path.join(REPO, "talks", "grow_the_right_forest_5min.md")

# --- spoken text for deck-only slides (not in the script) ---------------------
TITLE_FULL = ("Grow the right forest: minding the trees so you don't grow the "
              "wrong forest. Staging gates for generative A.I. pipelines.")
ABOUT_FULL = ("Quick whoami. I'm Aaron Clark, CryptoJones online. Principal "
              "software architect and machine-learning engineer, twenty-five years "
              "across backend, A.I.-agent infrastructure, cloud, and security, and a "
              "Marine Corps veteran. I build security-hardened tooling and fine-tuned "
              "expert-system models for high-stakes domains. And I'm a Nebraska-based "
              "volunteer firefighter, which is relevant only in that I think a lot "
              "about checklists, and about not burning things down.")
QA_SHORT   = "That's the talk. Keep the human in the loop. Thanks for watching."

# --- read-aloud normalization (code-ish tokens → speakable) -------------------
SUBS = [
    (r"\bF5-TTS\b", "F5 text-to-speech"),
    (r"\bSTITCH_FINAL\b", "stitch-final"),
    (r"\bOODA\b", "OO-DA"),
    (r"\bQC\b", "Q.C."),
    (r"\bAAC\b", "A.A.C."),
    (r"\bGPU\b", "G.P.U."),
    (r"\bASCII\b", "ask-ee"),
    (r"\bANSI\b", "an-see"),
    (r"\bAI\b", "A.I."),
    (r"~", "about "),
]


def clean(text: str) -> str:
    """Strip markdown + stage directions, collapse to one speakable paragraph."""
    text = text.replace("*", "").replace("`", "")
    text = re.sub(r"\[(.+?)\]\(.+?\)", r"\1", text)      # md links → label
    text = text.replace('"', "").replace("“", "").replace("”", "")  # drop quotes
    text = text.replace("—", ", ").replace("–", "-")
    text = re.sub(r"\s+", " ", text).strip()
    for pat, rep in SUBS:
        text = re.sub(pat, rep, text)
    text = re.sub(r"\s+([,.;:!?])", r"\1", text)         # tidy punctuation spacing
    text = re.sub(r"\s+", " ", text).strip()
    return text


def parse_say(md_path: str) -> dict:
    """Return {slide_number: say_text} for every '## Slide N' that has a Say block."""
    with open(md_path) as f:
        body = f.read()
    out = {}
    sections = re.split(r"^## Slide (\d+)", body, flags=re.M)
    # sections = [preamble, '1', sec1, '2', sec2, ...]
    for i in range(1, len(sections), 2):
        num = int(sections[i])
        sec = sections[i + 1]
        m = re.search(r"\*\*Say:\*\*(.*?)(?=\n\*\*[A-Z]|\n---|\Z)", sec, flags=re.S)
        if m:
            out[num] = clean(m.group(1))
    return out


def write_slides(subdir: str, ordered_texts: list):
    out_dir = os.path.join(HERE, "narration", subdir)
    os.makedirs(out_dir, exist_ok=True)
    for i, text in enumerate(ordered_texts, start=1):
        path = os.path.join(out_dir, f"slide_{i:02d}.txt")
        with open(path, "w") as f:
            f.write((text or "").strip() + "\n")
    return out_dir


def build():
    full = parse_say(FULL_MD)   # md slides 1..12 (beats 1..11 + closer)
    mins = parse_say(MIN_MD)    # md slides 1..7

    # ---- 15-min deck: 15 rendered slides -------------------------------------
    # title, about, beats 1..11 (= md 1..11), closing (= md 12), Q&A
    full_order = [TITLE_FULL, ABOUT_FULL] + [full[k] for k in range(1, 12)] \
                 + [full[12], QA_SHORT]
    assert len(full_order) == 15, len(full_order)
    write_slides("full", full_order)

    # ---- 5-min deck: 7 rendered slides (maps 1:1 to md 1..7) -----------------
    min_order = [mins[k] for k in range(1, 8)]
    assert len(min_order) == 7, len(min_order)
    write_slides("5min", min_order)

    # ---- summary -------------------------------------------------------------
    def wc(s): return len((s or "").split())
    print("full deck (15 slides):")
    for i, t in enumerate(full_order, 1):
        print(f"  {i:02d}  {wc(t):3d}w  {t[:70]}")
    print(f"  total words: {sum(wc(t) for t in full_order)} "
          f"(~{sum(wc(t) for t in full_order)/140:.1f} min @140wpm)")
    print("5-min deck (7 slides):")
    for i, t in enumerate(min_order, 1):
        print(f"  {i:02d}  {wc(t):3d}w  {t[:70]}")
    print(f"  total words: {sum(wc(t) for t in min_order)} "
          f"(~{sum(wc(t) for t in min_order)/140:.1f} min @140wpm)")


if __name__ == "__main__":
    build()
