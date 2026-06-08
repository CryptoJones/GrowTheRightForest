"""
Build slides_5min.pptx — the tight 5-minute cut of "Grow the Right Forest".

Reuses the shared theme + helpers from build_slides.py (palette, content_slide,
mono panels, closing slide). Seven slides from talks/grow_the_right_forest_5min.md.
"""

from pptx.util import Inches
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN

from build_slides import (
    new_presentation, blank_slide, content_slide, build_closing,
    add_textbox, set_slide_alt, add_speaker_notes,
    ACCENT_GREEN, ACCENT_CYAN, WARN_ORANGE, TEXT_WHITE, MUTED_GREY,
)


def build_title_5min(prs):
    s = blank_slide(prs)
    add_textbox(s, Inches(0.5), Inches(1.9), Inches(12.3), Inches(1.6),
                "GROW THE RIGHT FOREST", font_size=66, bold=True,
                color=ACCENT_GREEN, align=PP_ALIGN.CENTER)
    add_textbox(s, Inches(0.5), Inches(3.4), Inches(12.3), Inches(1.0),
                "Minding the trees so you don't grow the wrong forest",
                font_size=30, bold=True, color=TEXT_WHITE, align=PP_ALIGN.CENTER)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.667),
                             Inches(4.55), Inches(2.0), Inches(0.08))
    bar.line.fill.background()
    bar.fill.solid()
    bar.fill.fore_color.rgb = ACCENT_CYAN
    add_textbox(s, Inches(0.5), Inches(4.8), Inches(12.3), Inches(0.6),
                "The 5-minute cut  —  staging gates for generative-AI pipelines",
                font_size=24, color=ACCENT_CYAN, align=PP_ALIGN.CENTER)
    add_textbox(s, Inches(0.5), Inches(5.6), Inches(12.3), Inches(0.5),
                "CryptoJones (Aaron K. Clark)  +  The Dixie Flatline Construct",
                font_size=22, color=MUTED_GREY, align=PP_ALIGN.CENTER)
    set_slide_alt(s, "Title slide: Grow the Right Forest — the 5-minute cut.")
    add_speaker_notes(s,
        "I built Neuromancer as a nine-hour AI audiobook at home, for free, on one gaming "
        "GPU. It worked. And I was so in love with the finished forest that I stopped "
        "looking at the trees while they were still growing. Five minutes on what that "
        "cost me.")
    return s


def build():
    prs = new_presentation()
    total = 7

    build_title_5min(prs)  # 1

    content_slide(prs, 2, total,
        "The forest, and the rows I didn't walk",
        ["Neuromancer as a multi-voice audiobook — local F5-TTS, one 8 GB GPU, free "
         "(was ~6 months + ~80k cloud credits).",
         "I was excited, and QC on 9 hours of audio is tedious. Excitement + laziness.",
         "So I walked out of my own loop — let the MACHINE run all of "
         "Observe → Orient → Decide → Act. The bug behind the bug."],
        "The project: Neuromancer as a multi-voice audiobook, every voice cloned locally "
        "with F5-TTS. The route that used to cost six months and eighty thousand credits, "
        "now overnight. I was excited, QC is tedious — excitement plus laziness, and I let "
        "the machine run the whole loop with no human in it.",
        "The lapse: excitement plus laziness pulled the human out of the OODA loop.",
        accent=WARN_ORANGE,
        mono="OBSERVE ─► ORIENT ─► DECIDE ─► ACT     ( human: ✗ OUT of the loop )",
        mono_h=0.9, mono_size=16)

    content_slide(prs, 3, total,
        "Trees with broken bases",
        ["A couple of chapters: the narrator and a character TRADED VOICES.",
         "Cause: Gibson's UNTAGGED dialogue — the model inferred the speaker, confidently wrong.",
         "Nothing errored. The render SUCCEEDED. Fluent · plausible · wrong · SILENT.",
         "Only detector = a human listening — exactly the inspection I'd skipped."],
        "In a couple of chapters the narrator and a character traded voices, because Gibson "
        "writes long stretches of untagged dialogue and the model guessed wrong. Nothing "
        "errored — the render succeeded. Generative bugs are fluent, plausible, wrong, and "
        "silent; the only detector is a human listening. You can't see a broken base from "
        "across the forest.",
        "Broken trees: voices swapped on untagged dialogue, and nothing errored.",
        mono="[NARRATOR]  ↔  [CASE]      ✗ voices swapped — render succeeded anyway",
        mono_h=0.9, mono_size=17)

    content_slide(prs, 4, total,
        "Catch it at the sapling, not the forest",
        ["Same bug: one cue upstream, or nine hours downstream. Only variable: WHERE you catch it.",
         "The gate: ship per-chapter videos for QC, REFUSE the full stitch until a human "
         "says go — one flag, STITCH_FINAL.",
         "A human DECIDES before the machine ACTS.",
         "“This is why we didn't burn the whole video.”"],
        "Same bug, two wildly different prices — a one-line fix upstream, or the whole "
        "irreversible stitch plus redelivery downstream. So gate the expensive step: ship "
        "per-chapter videos for review and refuse to stitch until a human says go. A human "
        "Decides before the machine Acts. That caught the swap.",
        "Cost asymmetry and the gate: STITCH_FINAL holds the stitch until a human approves.",
        accent=ACCENT_CYAN,
        mono="catch at the SAPLING:  edit one tag → re-render one cue     █\n"
             "catch after PLANTING:  re-render → re-concat 9h → re-encode "
             "███████████████",
        mono_h=1.1, mono_size=16)

    content_slide(prs, 5, total,
        "The real fix: orient on the seed",
        ["The gate CATCHES it; this PREVENTS it.",
         "Put the speaker tag ON the line, resolved once, VERBATIM from the novel — "
         "never the model's memory.",
         "And never a screenplay: every adaptation reassigns lines — the wrong oracle.",
         "A genuinely ambiguous line BLOCKS the render instead of guessing."],
        "The gate catches it; the fix prevents it. Stop asking the model who's talking at "
        "generation time — put the speaker tag on the line, resolved once, verbatim from "
        "the novel. Never from memory, and never from a screenplay, because adaptations "
        "reassign lines. An ambiguous line blocks the render instead of guessing.",
        "The real fix: source-verified per-line speaker tags; never the wrong oracle.",
        accent=ACCENT_CYAN,
        mono="[NARRATION] The Flatline began to chuckle, dry static.\n"
             "[DIXIE]     You want me to pull the goddam plug?\n"
             "[CASE]      No. I want you to walk me through it.",
        mono_h=1.4, mono_size=18)

    content_slide(prs, 6, total,
        "Recovery is a habit, not heroics",
        ["Mechanism: re-tag the broken chapters, re-grow those trees, re-stitch.",
         "Real fix is BEHAVIORAL: the gate PLUS the discipline to stay in the loop.",
         "Generalizes: generated emails, auto-refactors, synthetic data — same shape, same fix.",
         "Observe the output · Orient on ground truth · Decide at the gate · Act last."],
        "Recovery is two layers. Mechanism: re-tag the broken chapters against the book, "
        "re-grow those trees, re-stitch. The real fix is behavioral — the gate plus the "
        "discipline to stay in the loop, so excitement never again substitutes for "
        "inspection. None of it is Neuromancer-specific.",
        "Recovery as habit: repair the chapters, and build the gate plus the discipline.",
        accent=ACCENT_GREEN,
        mono="OBSERVE ─► ORIENT ─► DECIDE ─► ACT     ( human: ✓ back INSIDE the loop )",
        mono_h=0.9, mono_size=16)

    build_closing(prs, 7, total)  # 7

    prs.save("slides_5min.pptx")
    print(f"Wrote slides_5min.pptx ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
