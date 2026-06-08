# Grow the Right Forest — outline

### Don't Burn the Whole Video, retold: minding the trees so you don't grow the wrong forest

*Working outline for the reframed 15-min talk — CryptoJones + The Dixie Flatline Construct.*
*(Provisional title; candidates: "Grow the Right Forest" · "Mind the Trees" · "Broken Bases" ·
keep "Don't Burn the Whole Video" with a forest subtitle.)*

---

**Spine.** You can't grow the right forest by watching the skyline. You grow it tree by tree,
and the only way to know a tree is sound is to walk over and look at its base while it's still
growing. I didn't. I was so in love with the finished forest that I stopped inspecting the
trees — and a few grew with broken bases I couldn't see from across the field.

**Two threads, blended:** the **forest/trees** metaphor carries the feeling (excitement,
laziness, the gut-drop of finding broken trees); **Boyd's OODA loop** carries the lesson
(Observe the output, Orient on ground truth, Decide at a gate, Act last). Every beat should
touch both.

**The confession (new heart of this version):** excitement about the product + the laziness
of skipping tedious QC pulled the *human* out of the loop and let the machine run
Observe→Orient→Decide→Act by itself. That's the inciting failure — not a footnote.

---

## Beats

### 1. Cold open — the forest I was growing
- **On screen:** the cover art; a wide forest-canopy image. Title card.
- **Say / intent:** Open on the Neuromancer audiobook dream — nine hours of cloned AI voices
  over animated ASCII art, built at home for free. Drop the confession immediately: *"I was so
  focused on the finished forest that I stopped looking at the trees while they were still
  growing."* Hook only — don't explain the lesson yet.

### 2. The forest in one breath
- **On screen:** "Neuromancer · multi-voice · local · free." The forest = the finished bundle.
- **Say / intent:** What the project is — multi-voice ~9-hr audiobook, F5-TTS zero-shot
  cloning, single 8 GB CUDA card, overnight on a laptop. The commercial route (~78k credits,
  ~6 months) collapsed to free. The barrier to growing a whole forest just fell — that's the
  good news, and the setup for the catch.

### 3. The grove and the one irreversible planting
- **On screen:** pipeline diagram as a row of growing saplings → one big terminal **STITCH**.
- **Say / intent:** Many cheap, granular, *re-growable* trees up front (per-line cue script →
  per-voice TTS → per-chapter video), then **one expensive, terminal, irreversible step**: the
  stitch (concat 9h + cover + re-encode). That last box is where money and time go to die —
  planting the forest. Hold that thought.

### 4. The lapse — I stopped walking the rows  *(the heart)*
- **On screen:** OODA loop with the **human** figure greyed out / stepped outside it.
- **Say / intent:** The honest part. I didn't inspect the trees as they grew. *Why?* Two very
  human reasons: I was **excited** — the forest was so close — and I was **lazy** about the
  tedious part, listening to every chapter. So I let the machine run the whole OODA loop by
  itself: it Observed, Oriented, Decided, and Acted with no human in it. That's the bug behind
  the bug.

### 5. Trees with broken bases
- **On screen:** two quote bubbles — NARRATOR and CASE — labels swapped, red strike.
- **Say / intent:** The defect. In a couple of chapters the narrator and a character **traded
  voices**, because Gibson writes long stretches of *untagged* dialogue and the model inferred
  the speaker — confidently, wrong. From the canopy the forest looked lush. **Nothing
  errored.** The render *succeeded* at saying the wrong thing in the wrong voice.

### 6. You can't see a broken base from across the forest
- **On screen:** "Fluent · Plausible · Wrong · Silent — pick four."
- **Say / intent:** The signature failure mode of generative systems. A normal bug throws — a
  trace, a non-zero exit. A generative bug **renders cleanly** and hands you a polished,
  incorrect artifact. The only detector that fires is a **human perceiving the output**. A
  swapped voice in chapter 14 is a needle you have to consume in real time to find — which is
  exactly the inspection I skipped.

### 7. Cost asymmetry — sapling vs. uprooting
- **On screen:** two bars, wildly different heights (chapter-fix vs. post-stitch-fix).
- **Say / intent:** Same defect, two radically different prices, and the **only variable is
  where you catch it.** At the sapling stage: edit one tag, re-render one cue — seconds.
  After planting: re-render the chapter, re-concat 9h, re-encode, re-upload. The whole
  discipline reduces to one move — **drag the detection point upstream of the expensive,
  irreversible step.**

### 8. Walk the rows before you plant — the gate
- **On screen:** `STITCH_FINAL=0` + padlock; *"This is why we didn't burn the whole video."*
- **Say / intent:** So the pipeline has a gate. By default it ships the **per-chapter videos**
  for human QC and **refuses to stitch** until an explicit go — one flag, `STITCH_FINAL`.
  Human-in-the-loop placed exactly at the cost boundary. OODA: a human **Decides** before the
  machine is allowed to **Act**. Per-chapter review caught the voice swap before anything got
  baked. My collaborator's words: *"This is why we didn't burn the whole video."*

### 9. Why trees grow crooked — orient on the seed, not memory
- **On screen:** `[NARRATION]/[DIXIE]/[CASE]` tagged lines.
- **Say / intent:** The gate *catches* the bug; it doesn't *prevent* it. Root cause: we let the
  model **infer attribution at generation time**. Fix: put the speaker tag **on the line**,
  resolved once, **verbatim from the source text** — never from the model's memory. No cue
  reaches the renderer untagged; ambiguous lines *block* the render instead of guessing. OODA:
  **Observe** the artifact, **Orient** on ground truth.

### 10. The wrong map — the screenplay trap
- **On screen:** ❌ "just diff against the movie script."
- **Say / intent:** Tempting shortcut: diff dialogue against a *Neuromancer* screenplay. **No.**
  Every screenplay is an adaptation — it cuts, reorders, merges characters, and **reassigns
  lines.** Validate against it and you orient on a plausible **wrong oracle** and import its
  errors — injecting more than you fix. Ground truth is the **novel**, not a convenient proxy.
  Security folks know this: never validate against the wrong oracle just because it's easy to
  reach.

### 11. Turning broken trees into the forest I wanted — recovery as habit, not heroics
- **On screen:** OODA loop with the human figure back **inside** it; "the gate + the
  discipline."
- **Say / intent:** Recovery has two layers. **Mechanism:** re-tag the broken chapters against
  the book, re-grow those trees, re-stitch — the broken bases get repaired. **The real fix is
  behavioral:** the gate *plus* the discipline to stay in the loop, so excitement never again
  substitutes for inspection. A better model lowers the rate of crooked trees but never to
  zero; the habit is what holds. Tie the whole loop together — Observe the output not the exit
  code · Orient on ground truth · Decide at the gate · Act last — and generalize: swap "9-hr
  render" for a batch of generated emails, an auto-refactored codebase, a synthetic training
  set. Same shape, same fix.

### 12. Closer
- **On screen:** Dixie's dead-neon face; **"Trust the render. Verify the cut."**
- **Say / intent:** The cyberpunk irony: the construct does the work, the AI does the voices —
  but a human still has to sit there and *listen*, because the machine will hand you a
  flawless-looking lie and feel great about it. Grow the right forest by minding the trees.
  Keep the human in the loop. Trust the render, verify the cut, and don't burn the whole
  video.

---

## Appendix — Q&A pre-bakes (one line each)
- **"Why not a bigger model and skip QC?"** It lowers the rate of silent-wrong, never to zero —
  and the cost asymmetry is unchanged. The gate is cheap insurance regardless of model quality.
- **"Couldn't you auto-detect the swap?"** Diarization / forced alignment narrows the haystack
  to *suspect* cues, but the ground-truth call still needs the source and a human ear.
- **"Isn't tagging every line a ton of work?"** Front-loaded once per chapter, and *checkable* —
  far cheaper than re-rendering nine hours, and it makes every future re-render deterministic.

---

## Mapping to the existing deck (for expansion)
Beats map ~1:1 onto `dont_burn_the_whole_video.md` slides 1–11, with **Beat 4 (the lapse /
confession)** inserted as the new emotional pivot and **Beat 11** widened from "keep the human
in the loop" to "recovery as habit." Expansion = swap these beats into the current slide
deck's on-screen/say structure.

---

*CryptoJones (Aaron K. Clark) <cryptojones@owasp.org> + The Dixie Flatline Construct.*

*Proudly Made in Nebraska. Go Big Red! 🌽 <https://xkcd.com/2347/>*
