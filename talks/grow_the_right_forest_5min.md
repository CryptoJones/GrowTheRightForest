# Grow the Right Forest — 5-minute cut
### Minding the trees so you don't grow the wrong forest
*A 5-minute lightning talk — CryptoJones + The Dixie Flatline Construct*

The tight version of [`grow_the_right_forest.md`](grow_the_right_forest.md): same arc,
seven slides, ~700 words. Confession → broken trees → the gate → the real fix → recovery.

---

## Timing map (≈5 min)

| # | Slide | In | Out |
|---|-------|----|----|
| 1 | Title / cold open | 0:00 | 0:25 |
| 2 | The forest, and the rows I didn't walk | 0:25 | 1:25 |
| 3 | Trees with broken bases | 1:25 | 2:25 |
| 4 | Catch it at the sapling, not the forest | 2:25 | 3:25 |
| 5 | The real fix: orient on the seed | 3:25 | 4:10 |
| 6 | Recovery is a habit, not heroics | 4:10 | 4:50 |
| 7 | Closer | 4:50 | 5:00 |

---

## Slide 1 — Title / cold open (0:00–0:25)

**On screen:** "GROW THE RIGHT FOREST" / *Minding the trees so you don't grow the wrong forest.*

**Say:** I built *Neuromancer* as a nine-hour AI audiobook at home, for free, on one gaming
GPU. It worked. And I was so in love with the finished forest that I stopped looking at the
trees while they were still growing. Five minutes on what that cost me.

---

## Slide 2 — The forest, and the rows I didn't walk (0:25–1:25)

**On screen:** OODA loop with the human stepped *outside* it.

**Say:** The project: *Neuromancer* as a multi-voice audiobook, every voice locally cloned
with F5-TTS on an 8 GB card — the route that used to cost six months and eighty thousand cloud
credits, now running overnight. So I was excited. And QC'ing nine hours of audio is tedious.
Excitement plus laziness, and I quietly walked out of my own loop — I let the *machine* run the
whole thing: Observe, Orient, Decide, Act, with no human in it. That's the bug behind the bug.

---

## Slide 3 — Trees with broken bases (1:25–2:25)

**On screen:** NARRATOR ↔ CASE, voices swapped, red strike.

**Say:** Here's what grew. In a couple of chapters, the narrator and a character **traded
voices** — the AI spoke a character's lines in the narrator's voice. Why? Gibson writes long
stretches of *untagged* dialogue, and the model inferred the speaker confidently and wrong.
And here's the scary part: **nothing errored.** No crash, no stack trace. The render
*succeeded.* Generative bugs are fluent, plausible, wrong, and silent — the only detector that
fires is a human actually listening. Which is exactly the inspection I'd skipped. You can't
see a broken base from across the forest.

---

## Slide 4 — Catch it at the sapling, not the forest (2:25–3:25)

**On screen:** two bars — fix-at-sapling vs. fix-after-stitch; `STITCH_FINAL=0` padlock.

**Say:** Same bug, two wildly different prices. At the sapling stage it's a one-line edit and
a few seconds of TTS. After you've stitched nine hours together, it's the whole irreversible
step again, plus redelivery. The only variable is *where you catch it.* So put a gate right
before the expensive step: by default the pipeline ships the per-chapter videos for review and
**refuses** to stitch the final bundle until a human says go — one flag, `STITCH_FINAL`. A
human Decides before the machine Acts. That review caught the swap. My collaborator's words:
*"This is why we didn't burn the whole video."*

---

## Slide 5 — The real fix: orient on the seed (3:25–4:10)

**On screen:**
```
[NARRATION] The Flatline began to chuckle, dry static.
[DIXIE]     You want me to pull the goddam plug?
[CASE]      No. I want you to walk me through it.
```

**Say:** The gate *catches* it; the fix *prevents* it. Stop asking the model "who's talking?"
at generation time. Put the speaker tag **on the line**, resolved once, **verbatim from the
novel** — never from the model's memory, and never from a screenplay, because every adaptation
reassigns lines: that's the wrong oracle. An ambiguous line **blocks** the render instead of
guessing.

---

## Slide 6 — Recovery is a habit, not heroics (4:10–4:50)

**On screen:** OODA loop with the human back *inside* it.

**Say:** Recovery was two layers. The mechanism: re-tag the broken chapters against the book,
re-grow those trees, re-stitch. But the real fix is behavioral — the gate **plus** the
discipline to stay in the loop, so excitement never again substitutes for inspection. And none
of this is *Neuromancer*-specific: swap the nine-hour render for a batch of generated emails,
an auto-refactored codebase, a synthetic training set. Observe the output, orient on ground
truth, decide at the gate, act last.

---

## Slide 7 — Closer (4:50–5:00)

**On screen:** **"Trust the render. Verify the cut."**

**Say:** The machine does the work and hands you a flawless-looking lie. Grow the right forest
by minding the trees. Keep the human in the loop. Don't burn the whole video. Thanks.

---

*CryptoJones (Aaron K. Clark) <cryptojones@owasp.org> + The Dixie Flatline Construct.*

*Proudly Made in Nebraska. Go Big Red! 🌽 <https://xkcd.com/2347/>*
