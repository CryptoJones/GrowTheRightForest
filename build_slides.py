"""
Build slides.pptx for "Grow the Right Forest" (CryptoJones + The Dixie Flatline Construct).

Reuses the accessibility-first deck theme from the "Databases for Hackers" talk:
WCAG-AAA-contrast dark/terminal palette, 24pt+ text, alt text, speaker notes.
Content is the 12-beat lightning talk in talks/grow_the_right_forest.md, plus a
title slide, an about-me slide (bio from cryptojones.github.io/about.md), a closer,
and a Q&A slide.
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR


# ============================================================
# ACCESSIBILITY-FIRST COLOR PALETTE (WCAG AAA contrast)
# (identical to the Databases-for-Hackers theme)
# ============================================================
BG_DARK      = RGBColor(0x1A, 0x1A, 0x2E)  # very dark navy-blue
TEXT_WHITE   = RGBColor(0xFF, 0xFF, 0xFF)  # primary text
ACCENT_GREEN = RGBColor(0x00, 0xFF, 0x41)  # terminal green
ACCENT_CYAN  = RGBColor(0x00, 0xD4, 0xFF)  # cyan subheadings
WARN_ORANGE  = RGBColor(0xFF, 0x6B, 0x35)  # warnings / the confession
MUTED_GREY   = RGBColor(0xCC, 0xCC, 0xD6)  # footer / secondary

FONT      = "Calibri"
MONO      = "Consolas"
FOOTER_TEXT = "Grow the Right Forest  |  CryptoJones + The Dixie Flatline Construct"


# ============================================================
# SCAFFOLDING / HELPERS  (ported from the shared theme)
# ============================================================
def new_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs


def set_slide_bg(slide, color=BG_DARK):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def set_alt_text(shape, alt):
    cNvPr = shape._element.nvSpPr.cNvPr
    cNvPr.set("descr", alt)
    cNvPr.set("title", alt[:80])


def set_slide_alt(slide, alt):
    if slide.shapes:
        try:
            set_alt_text(slide.shapes[0], alt)
        except Exception:
            pass


def add_textbox(slide, left, top, width, height, text,
                font_size=28, bold=False, color=TEXT_WHITE,
                font_name=FONT, align=PP_ALIGN.LEFT,
                anchor=MSO_ANCHOR.TOP, line_spacing=None):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(0.1)
    tf.margin_right = Inches(0.1)
    tf.margin_top = Inches(0.05)
    tf.margin_bottom = Inches(0.05)
    lines = text.split("\n") if isinstance(text, str) else text
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if line_spacing:
            p.line_spacing = line_spacing
        run = p.add_run()
        run.text = line
        run.font.name = font_name
        run.font.size = Pt(font_size)
        run.font.bold = bold
        run.font.color.rgb = color
    return tb


def add_bullets(slide, left, top, width, height, items,
                font_size=26, color=TEXT_WHITE, bullet="▶ ",
                line_spacing=1.25):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.line_spacing = line_spacing
        p.space_after = Pt(6)
        r1 = p.add_run()
        r1.text = bullet
        r1.font.name = FONT
        r1.font.size = Pt(font_size)
        r1.font.bold = True
        r1.font.color.rgb = ACCENT_CYAN
        r2 = p.add_run()
        r2.text = item
        r2.font.name = FONT
        r2.font.size = Pt(font_size)
        r2.font.color.rgb = color
    return tb


def add_mono(slide, left, top, width, height, text,
             font_size=22, color=ACCENT_GREEN, align=PP_ALIGN.LEFT):
    """A terminal-style monospace block on a slightly inset dark panel."""
    panel = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    panel.line.color.rgb = ACCENT_CYAN
    panel.line.width = Pt(0.75)
    panel.fill.solid()
    panel.fill.fore_color.rgb = RGBColor(0x10, 0x10, 0x20)
    tb = add_textbox(slide, left + Inches(0.15), top + Inches(0.1),
                     width - Inches(0.3), height - Inches(0.2), text,
                     font_size=font_size, color=color, font_name=MONO,
                     align=align, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.1)
    return tb


def add_footer(slide):
    add_textbox(slide, Inches(0.4), Inches(7.05), Inches(10.5), Inches(0.35),
                FOOTER_TEXT, font_size=13, color=MUTED_GREY, align=PP_ALIGN.LEFT)


def add_slide_number(slide, n, total):
    add_textbox(slide, Inches(11.8), Inches(7.05), Inches(1.3), Inches(0.35),
                f"{n} / {total}", font_size=13, color=MUTED_GREY,
                align=PP_ALIGN.RIGHT)


def add_title(slide, text, color=ACCENT_GREEN, size=40, top=0.35):
    return add_textbox(slide, Inches(0.5), Inches(top), Inches(12.3),
                       Inches(1.1), text, font_size=size, bold=True, color=color)


def add_accent_bar(slide, top=1.4, color=ACCENT_GREEN, width=2.0):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5),
                                 Inches(top), Inches(width), Inches(0.06))
    bar.line.fill.background()
    bar.fill.solid()
    bar.fill.fore_color.rgb = color


def add_speaker_notes(slide, notes):
    slide.notes_slide.notes_text_frame.text = notes


def blank_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide)
    return slide


# ============================================================
# GENERIC CONTENT SLIDE
# ============================================================
def content_slide(prs, n, total, title, bullets, notes, alt,
                  accent=ACCENT_GREEN, mono=None, mono_h=1.3, mono_size=18,
                  bullets_top=2.9):
    s = blank_slide(prs)
    add_title(s, title, color=accent)
    add_accent_bar(s, color=accent)
    top = bullets_top
    if mono:
        add_mono(s, Inches(0.5), Inches(1.7), Inches(12.3), Inches(mono_h), mono,
                 font_size=mono_size)
        top = 1.7 + mono_h + 0.25
    add_bullets(s, Inches(0.6), Inches(top), Inches(12.1),
                Inches(6.9 - top), bullets)
    add_footer(s)
    add_slide_number(s, n, total)
    set_slide_alt(s, alt)
    add_speaker_notes(s, notes)
    return s


# ============================================================
# BESPOKE SLIDES
# ============================================================
def build_title_slide(prs):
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
                "Staging gates for generative-AI pipelines  —  a 15-minute lightning talk",
                font_size=24, color=ACCENT_CYAN, align=PP_ALIGN.CENTER)
    add_textbox(s, Inches(0.5), Inches(5.6), Inches(12.3), Inches(0.5),
                "CryptoJones (Aaron K. Clark)  +  The Dixie Flatline Construct",
                font_size=22, color=MUTED_GREY, align=PP_ALIGN.CENTER)
    set_slide_alt(s, "Title slide: Grow the Right Forest — staging gates for "
                     "generative-AI pipelines.")
    add_speaker_notes(s,
        "I built a thing at home that would've cost six months and eighty thousand "
        "cloud credits two years ago — nine hours of cloned AI voices reading "
        "Neuromancer over animated ASCII art, free, on one gaming GPU. It worked. And "
        "I was so in love with the finished forest that I stopped looking at the trees "
        "while they were still growing. That's the mistake this whole talk is about.")
    return s


def build_about_me(prs, n, total):
    s = blank_slide(prs)
    add_title(s, "whoami  —  Aaron K. Clark / CryptoJones", size=34)
    add_accent_bar(s, color=ACCENT_CYAN)
    add_bullets(s, Inches(0.6), Inches(1.7), Inches(12.1), Inches(4.6), [
        "Principal Software Architect & ML Engineer (contract) @ Ronin 48 — "
        "production AI agents, MCP servers, ML pipelines.",
        "25+ years: .NET / backend, AI-agent infrastructure, cloud, security. USMC veteran.",
        "The road here: NASA Johnson Space Center → Marine Corps net-ops → "
        "Rackspace, CrowdStrike, Black Hills Information Security.",
        "Built (open source): KaliMCP & PerplexityAgent (hardened MCP servers), omind "
        "(Claude-Code memory), the Ronin 48 LoRA suite — BONES / BRUNO / ATTICUS / SELMA / ABBY.",
        "OWASP · ACM · DC402 · RITSEC. EMT-B & volunteer firefighter. "
        "Alternity (1998) GM.",
    ], font_size=23)
    add_textbox(s, Inches(0.6), Inches(6.35), Inches(12.1), Inches(0.5),
                "cryptojones@owasp.org   ·   github.com/CryptoJones   ·   "
                "Proudly Made in Nebraska. Go Big Red! \U0001f33d",
                font_size=18, color=ACCENT_GREEN)
    add_slide_number(s, n, total)
    set_slide_alt(s, "About the presenter: Aaron K. Clark / CryptoJones, Principal "
                     "Software Architect and ML Engineer at Ronin 48, USMC veteran.")
    add_speaker_notes(s,
        "Quick whoami. I'm Aaron Clark — CryptoJones online. Principal software "
        "architect and ML engineer, 25+ years across backend, AI-agent infra, cloud and "
        "security, Marine Corps veteran. I build security-hardened MCP servers and "
        "fine-tuned expert-system models for high-stakes domains. And I'm a Nebraska-based "
        "volunteer firefighter, which is relevant only in that I think a lot about "
        "checklists and not burning things down.")
    return s


def build_closing(prs, n, total):
    s = blank_slide(prs)
    add_textbox(s, Inches(0.5), Inches(1.5), Inches(12.3), Inches(1.4),
                "Grow the right forest", font_size=56, bold=True,
                color=TEXT_WHITE, align=PP_ALIGN.CENTER)
    add_textbox(s, Inches(0.5), Inches(2.6), Inches(12.3), Inches(1.4),
                "by minding the trees.", font_size=56, bold=True,
                color=ACCENT_GREEN, align=PP_ALIGN.CENTER)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.167), Inches(4.3),
                             Inches(3.0), Inches(0.08))
    bar.line.fill.background()
    bar.fill.solid()
    bar.fill.fore_color.rgb = ACCENT_CYAN
    add_textbox(s, Inches(0.5), Inches(4.6), Inches(12.3), Inches(1.0),
                "Trust the render. Verify the cut. Don't burn the whole video.",
                font_size=32, color=ACCENT_CYAN, align=PP_ALIGN.CENTER)
    add_textbox(s, Inches(0.5), Inches(6.2), Inches(12.3), Inches(0.6),
                "Proudly Made in Nebraska. Go Big Red! \U0001f33d  ·  https://xkcd.com/2347/",
                font_size=20, bold=True, color=MUTED_GREY, align=PP_ALIGN.CENTER)
    set_slide_alt(s, "Closing slide: Grow the right forest by minding the trees. "
                     "Trust the render, verify the cut, don't burn the whole video.")
    add_speaker_notes(s,
        "The cyberpunk irony writes itself: the construct does the work, the AI does the "
        "voices — but a human still has to sit there and listen, because the machine "
        "will hand you a flawless-looking lie and feel great about it. Grow the right "
        "forest by minding the trees. Keep the human in the loop. Thanks.")
    return s


def build_qa(prs, n, total):
    s = blank_slide(prs)
    add_textbox(s, Inches(0.5), Inches(2.3), Inches(12.3), Inches(2.0),
                "Q & A", font_size=160, bold=True, color=ACCENT_GREEN,
                align=PP_ALIGN.CENTER)
    add_textbox(s, Inches(0.5), Inches(5.2), Inches(12.3), Inches(0.6),
                "Keep the human in the loop.", font_size=34,
                color=TEXT_WHITE, align=PP_ALIGN.CENTER)
    add_footer(s)
    set_slide_alt(s, "Questions and answers slide.")
    add_speaker_notes(s,
        "Open the floor. Likely questions: a bigger model lowers the rate of "
        "silent-wrong but never to zero and never touches the cost asymmetry; "
        "auto-detection narrows the haystack but doesn't replace the listen; and yes, "
        "the root problem was that I got lazy — which is exactly why you build the "
        "gate instead of relying on willpower.")
    return s


# ============================================================
# THE 12 BEATS
# ============================================================
def build_beats(prs, total):
    n0 = 3  # first beat is slide 3 (after title + about)

    content_slide(prs, n0 + 0, total,
        "1 · The forest I was growing",
        ["Neuromancer as a ~9-hour, multi-voice AI audiobook — local, free, one 8 GB GPU.",
         "Two years ago this was ~6 months and ~80,000 cloud credits. Now it runs overnight.",
         "“I was so focused on the finished forest that I stopped looking at the "
         "trees while they were still growing.”"],
        "Open on the dream, then drop the confession immediately. Nine hours of cloned "
        "AI voices over animated ASCII art, built at home for free. I was so in love with "
        "the finished forest that I stopped walking the rows. Hook only — don't "
        "explain the lesson yet.",
        "The forest I was growing: the Neuromancer audiobook dream and the confession.",
        accent=WARN_ORANGE)

    content_slide(prs, n0 + 1, total,
        "2 · The forest in one breath",
        ["F5-TTS zero-shot voice cloning, single 8 GB CUDA card — no fine-tuning, "
         "no per-second billing.",
         "ElevenLabs route penciled out to ~78,000 credits and ~6 months. This is free, overnight.",
         "24 chapters · ~30 voices · animated ANSI/ASCII backgrounds · ~9 hours.",
         "The barrier to growing a whole forest just collapsed. That's the good news — "
         "and the setup for the catch."],
        "What the project is: a multi-voice ~9-hour audiobook, local F5-TTS cloning on a "
        "single gaming GPU. The commercial route was ~78k credits and six months; this "
        "runs overnight on a laptop. The barrier to broadcast-length generated media just "
        "fell.",
        "The forest in one breath: local F5-TTS, 8 GB GPU, free versus 78k credits and six months.")

    content_slide(prs, n0 + 2, total,
        "3 · The grove and the one irreversible planting",
        ["Lots of cheap, granular, RE-GROWABLE saplings up front.",
         "Then ONE expensive, terminal, IRREVERSIBLE step: the 9-hour stitch + cover + re-encode.",
         "That last box is planting the forest — where money and time go to die. Hold that thought."],
        "Five stages. Note the shape: cheap, re-growable saplings up front, then one "
        "expensive, terminal, irreversible step at the end — the stitch concatenates "
        "nine hours, lays on a cover and an AAC track, and re-encodes the whole bundle. "
        "That's planting the forest.",
        "Pipeline diagram: many cheap stages feeding one irreversible final stitch.",
        mono="source ─► cue script ─► per-voice TTS ─► per-chapter video\n"
             "                                              │\n"
             "                                              ▼\n"
             "            [ FINAL STITCH : concat 9h + cover + re-encode ]",
        mono_h=1.7, mono_size=17)

    content_slide(prs, n0 + 3, total,
        "4 · The lapse: I stopped walking the rows",
        ["As the trees grew, I didn't walk the rows — didn't sit and listen to each chapter.",
         "Why? EXCITEMENT (the forest was right there) + LAZINESS (QC on 9 hours is tedious).",
         "So I let the MACHINE run the whole loop by itself — with no human in it.",
         "The bug behind the bug: I stepped out of my own OODA loop."],
        "The honest part. As the trees grew, I didn't walk the rows. Two very human "
        "reasons: I was excited — the forest was right there — and I was lazy "
        "about the tedious part. So I let the machine run the entire loop by itself: "
        "Observe, Orient, Decide, Act, no human in it. The voice swap is a symptom; this "
        "is the disease.",
        "The lapse: excitement plus laziness pulled the human out of the OODA loop.",
        accent=WARN_ORANGE,
        mono="OBSERVE ─► ORIENT ─► DECIDE ─► ACT     "
             "( human: ✗ OUT of the loop )",
        mono_h=0.9, mono_size=16)

    content_slide(prs, n0 + 4, total,
        "5 · Trees with broken bases",
        ["In a couple of chapters, the narrator and a character TRADED VOICES.",
         "Cause: Gibson writes long stretches of UNTAGGED dialogue; the model inferred the "
         "speaker — confidently, and wrong.",
         "From the canopy it looked lush. Nothing crashed. The render SUCCEEDED — at "
         "saying the wrong thing in the wrong voice."],
        "In a couple of chapters the narrator and a character traded voices. Gibson writes "
        "long stretches of untagged dialogue — bare quotation marks — and the "
        "model infers the speaker the way a human reader does, sometimes confidently and "
        "wrong. Nothing crashed. A tree green and full up top, cracked through at the base.",
        "Trees with broken bases: narrator and character voices swapped on untagged dialogue.",
        mono="[NARRATOR]  ↔  [CASE]      ✗ voices swapped — render succeeded anyway",
        mono_h=0.9, mono_size=17)

    content_slide(prs, n0 + 5, total,
        "6 · You can't see a broken base from across the forest",
        ["The generative failure mode: Fluent · Plausible · Wrong · Silent.",
         "A normal bug throws — trace, non-zero exit. A generative bug renders CLEANLY.",
         "The only detector that fires is a HUMAN perceiving the output.",
         "A swapped voice in chapter 14 is a needle you have to consume in real time to find."],
        "This is the signature failure mode of generative systems. A traditional bug "
        "throws; a generative bug renders cleanly and hands you a polished, incorrect "
        "artifact. The only detector is a human perceiving the output — which is "
        "exactly the inspection I'd skipped. You can't spot a broken base from across the "
        "forest.",
        "The scary failure mode: fluent, plausible, wrong, and silent.",
        accent=WARN_ORANGE)

    content_slide(prs, n0 + 6, total,
        "7 · The cost asymmetry",
        ["Same broken tree, two wildly different prices.",
         "The only variable is WHERE you catch it.",
         "The whole discipline reduces to one move: drag detection upstream of the "
         "irreversible step."],
        "Same defect, two radically different prices, and the only variable is where you "
        "catch it. At the sapling stage it's a one-line edit and a few seconds of TTS. "
        "After you've planted the forest it's the whole terminal stage again plus "
        "redelivery.",
        "Cost asymmetry: fixing a sapling versus uprooting a tree from a planted forest.",
        accent=ACCENT_CYAN,
        mono="catch at the SAPLING:  edit one tag → re-render one cue     █\n"
             "catch after PLANTING:  re-render → re-concat 9h → re-encode "
             "███████████████",
        mono_h=1.1, mono_size=16)

    content_slide(prs, n0 + 7, total,
        "8 · Walk the rows before you plant: the gate",
        ["Default: ship the per-chapter videos for human QC and REFUSE to stitch.",
         "The 9-hour concat runs only on an explicit go — one flag, STITCH_FINAL.",
         "OODA: a human DECIDES before the machine is allowed to ACT.",
         "“This is why we didn't burn the whole video.”"],
        "So the pipeline has a gate. By default it ships the per-chapter videos for human "
        "QC and refuses to stitch the final bundle. The nine-hour concat runs only on an "
        "explicit go — one flag, STITCH_FINAL. Human-in-the-loop placed exactly at "
        "the cost boundary. That review caught the voice swap before anything got baked.",
        "The gate: STITCH_FINAL holds the irreversible stitch until a human approves.",
        mono="STITCH_FINAL = 0   [LOCKED]   per-chapter videos shipped for QC — "
             "full stitch REFUSED",
        mono_h=0.9, mono_size=16)

    content_slide(prs, n0 + 8, total,
        "9 · Why trees grow crooked: orient on the seed",
        ["The gate CATCHES the bug; it doesn't PREVENT it.",
         "Root cause: we let the model infer attribution at generation time.",
         "Fix: put the speaker tag ON the line, resolved once, VERBATIM from the source — "
         "never from the model's memory.",
         "A genuinely ambiguous line BLOCKS the render instead of guessing."],
        "The gate catches the bug; it doesn't prevent it. The root cause is that we let "
        "the model infer attribution at generation time. The fix is to make attribution "
        "explicit and checkable: every line carries a speaker tag, resolved once, verbatim "
        "from the source text. Observe the artifact; orient on ground truth.",
        "The real fix: source-verified per-line speaker tags instead of model inference.",
        accent=ACCENT_CYAN,
        mono="[NARRATION] The Flatline began to chuckle, dry static.\n"
             "[DIXIE]     You want me to pull the goddam plug?\n"
             "[CASE]      No. I want you to walk me through it.",
        mono_h=1.4)

    content_slide(prs, n0 + 9, total,
        "10 · The wrong map: the screenplay trap",
        ["Tempting shortcut: diff the dialogue against a Neuromancer screenplay. NO.",
         "Every screenplay is an adaptation — it cuts, reorders, merges characters, "
         "and REASSIGNS lines.",
         "Validate against it and you orient on a plausible WRONG ORACLE and import its errors.",
         "Ground truth is the NOVEL. Never validate against the wrong oracle because it's "
         "the easy one to reach."],
        "Obvious shortcut: diff the dialogue against a Neuromancer screenplay. No. Every "
        "screenplay is an adaptation — it reassigns lines to make it play on screen. "
        "Validate against it and you import its attribution errors, injecting more than you "
        "fix. The authoritative ground truth is the novel itself, not a convenient proxy.",
        "The screenplay trap: don't orient on an adaptation that reassigns lines.",
        accent=WARN_ORANGE)

    content_slide(prs, n0 + 10, total,
        "11 · Turning broken trees into the forest I wanted",
        ["Mechanism: re-tag the broken chapters against the book, re-grow those trees, re-stitch.",
         "The real fix is BEHAVIORAL: the gate PLUS the discipline to stay in the loop.",
         "A better model lowers the rate of crooked trees — never to zero, and never "
         "touches the cost asymmetry.",
         "Generalizes: generated emails, an auto-refactor, a synthetic training set — "
         "same shape, same fix."],
        "Recovery has two layers. Mechanism: re-tag the broken chapters against the book, "
        "re-grow those trees, re-stitch. The real fix is behavioral — the gate plus "
        "the discipline to stay in the loop, so excitement never again substitutes for "
        "inspection. Observe the output, orient on ground truth, decide at the gate, act "
        "last. None of it is Neuromancer-specific.",
        "Recovery as habit: repair the broken chapters, and build the gate plus the discipline.",
        mono="OBSERVE ─► ORIENT ─► DECIDE ─► ACT     "
             "( human: ✓ back INSIDE the loop )",
        mono_h=0.9, mono_size=16)


# ============================================================
# BUILD
# ============================================================
def build():
    prs = new_presentation()
    # title + about + 11 beat slides + closing + qa  => total count
    total = 15
    build_title_slide(prs)                 # 1
    build_about_me(prs, 2, total)          # 2
    build_beats(prs, total)                # 3..13
    build_closing(prs, 14, total)          # 14
    build_qa(prs, 15, total)               # 15
    prs.save("slides.pptx")
    print(f"Wrote slides.pptx ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
