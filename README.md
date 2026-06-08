<p align="center"><em>Proudly Made in Nebraska. Go Big Red! 🌽 <a href="https://xkcd.com/2347/">https://xkcd.com/2347/</a></em></p>

# Grow The Right Forest

A lesson learned, peeled off from a real build: **you can't grow the right forest by watching
the skyline.** When a generative system can hand you a flawless-looking lie, the human cannot
be removed from the loop — they have to walk the rows and inspect the trees while they're
still growing, staying in the Observe→Orient→Decide *before* the machine is allowed to Act.

## Where this came from

Rendering William Gibson's *Neuromancer* as a ~9-hour, multi-voice AI audiobook (local
F5-TTS voice cloning, animated ASCII-art video, free, on one 8 GB GPU). The pipeline is a
chain of cheap, granular, re-growable steps that ends in **one expensive, irreversible step**:
stitching nine hours together with a cover image and a re-encode — *planting the forest.*

I got so excited about the finished forest that I stopped walking the rows. I didn't sit and
listen to each chapter as it came off the renderer — partly excitement, partly the plain
laziness of QC'ing nine hours of audio — so I let the *machine* run the whole loop by itself.
A few trees grew with broken bases I couldn't see from across the field: the AI narrator
spoke a character's dialogue in the narrator's voice, and the wrong voice in the character's.
**Nothing errored.** The render succeeded. The output was fluent, plausible, and wrong,
because Gibson writes long stretches of *untagged* dialogue and the model inferred the speaker
— confidently, and incorrectly.

A human-in-the-loop QC gate caught it before the bundle was baked. The line that named the
original repo: *"This is why we didn't burn the whole video."*

## Boyd's loop, applied to generative pipelines

John Boyd's **OODA loop** — Observe, Orient, Decide, Act — is the frame. The failure mode of
"let the model run the whole loop" is that it Acts on a bad Orient and you find out nine hours
later. Keep the human in it:

- **Observe** — inspect the **output**, not the exit code. Generative systems fail
  *fluently*; a clean exit proves nothing about correctness. If your QC only watches for
  crashes, it will never see the swapped voice. You can't spot a broken base from across the
  forest — you have to walk up to the tree.
- **Orient** — **pin to ground truth.** Never let the model's memory stand in for the
  source. (Tempting shortcut here: validate the dialogue against a *Neuromancer* screenplay.
  No — every screenplay is an adaptation that *reassigns lines*; you'd be orienting on a
  plausible **wrong oracle** and importing its errors.)
- **Decide** — put a **gate before the expensive, irreversible Act.** A human reviews the
  cheap, granular artifacts and explicitly approves. In the source project this is one flag,
  `STITCH_FINAL`: the pipeline ships per-chapter videos for review and *refuses* to stitch
  the full bundle until a human says go.
- **Act** — the costly commit (the 9-hour stitch, the batch send, the merge, the deploy)
  runs **only after** the human Decide. The cost asymmetry is the whole game: the same bug
  costs one cue upstream or nine hours downstream — and the only variable is where you catch
  it.

## Three rules you can steal

1. **Stage and gate** — a checkpoint before any expensive or irreversible step.
2. **Pin to ground truth** — make provenance explicit and verifiable; the model's memory is
   not a source of truth.
3. **Design for the silent-wrong failure** — generative output is confidently fluent when
   it's wrong; your QC has to look at the artifact, not the return code.

And the meta-rule the whole thing turns on: **recovery is a habit, not heroics.** Re-tagging
the broken chapters and re-growing those trees is the mechanism; the gate plus the discipline
to stay in the loop — so excitement never again substitutes for inspection — is the actual
fix. A better model lowers the rate of crooked trees, never to zero, and leaves the cost
asymmetry untouched.

None of this is *Neuromancer*-specific. Swap "9-hour render" for a batch of generated
emails, an auto-refactored codebase, or a synthetic training set. Same shape, same fix.

## Contents

- [`talks/grow_the_right_forest.md`](talks/grow_the_right_forest.md) — the 15-minute
  lightning talk, slide-by-slide with speaker notes and a timing map. The forest/trees retelling:
  the human reasons you step out of the loop, and how to recover when trees grow wrong.
- [`talks/grow_the_right_forest_outline.md`](talks/grow_the_right_forest_outline.md) — the
  beat-by-beat outline the deck was built from (handy for re-cutting or a tighter 5-min version).
- [`build_slides.py`](build_slides.py) → [`slides.pptx`](slides.pptx) / [`slides.pdf`](slides.pdf)
  — the rendered 15-slide deck (python-pptx, shared CryptoJones talk theme: dark/terminal
  palette, an about-me slide, speaker notes). Rebuild: `python build_slides.py`.
- [`talks/grow_the_right_forest_5min.md`](talks/grow_the_right_forest_5min.md) +
  [`build_slides_5min.py`](build_slides_5min.py) → [`slides_5min.pptx`](slides_5min.pptx) /
  [`slides_5min.pdf`](slides_5min.pdf) — the tight 5-minute cut (7 slides, same theme).
  Rebuild: `python build_slides_5min.py`.
- [`talks/dont_burn_the_whole_video.md`](talks/dont_burn_the_whole_video.md) — the original
  systems-framed cut of the same talk, kept for reference.
- [`case-study/neuromancer-tagging-convention.md`](case-study/neuromancer-tagging-convention.md)
  — the applied artifact: the per-line speaker-tagging spec that turns the "Orient on ground
  truth" rule into something a renderer can enforce (untagged or ambiguous lines *block* the
  render instead of guessing).

---

*CryptoJones (Aaron K. Clark) <cryptojones@owasp.org> + The Dixie Flatline Construct.*
