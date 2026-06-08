# Grow the Right Forest
### Minding the trees so you don't grow the wrong forest — staging gates for generative-AI pipelines
*A 15-minute lightning talk — CryptoJones + The Dixie Flatline Construct*

---

## Abstract (CFP blurb)

I'm rendering William Gibson's *Neuromancer* as a multi-voice audiobook — nine hours of
locally-cloned AI voices over animated ASCII art, free, on a single 8 GB GPU. I got so excited
about the finished forest that I stopped walking the rows — and a few trees grew with broken
bases I couldn't see from across the field: the AI narrator confidently spoke a character's
lines in the narrator's voice, and nobody errored. This is the talk about the bug you can't
catch with a unit test, the human reasons (excitement, laziness) that pull you out of the
loop, the cost asymmetry that decides whether a broken tree costs you one cue or nine hours,
and how to recover — not with heroics, but with a habit: **stage and gate, pin to ground
truth, design for the silent-wrong failure, and keep the human in Boyd's OODA loop.**

---

## Timing map (≈14 min content + ~1 min Q&A buffer)

| # | Slide | In | Out |
|---|-------|----|----|
| 1 | Cold open — the forest I was growing | 0:00 | 0:45 |
| 2 | The forest in one breath | 0:45 | 2:00 |
| 3 | The grove and the one irreversible planting | 2:00 | 3:15 |
| 4 | The lapse — I stopped walking the rows | 3:15 | 5:00 |
| 5 | Trees with broken bases | 5:00 | 6:30 |
| 6 | You can't see a broken base from across the forest | 6:30 | 7:45 |
| 7 | The cost asymmetry | 7:45 | 9:00 |
| 8 | Walk the rows before you plant — the gate | 9:00 | 10:15 |
| 9 | Why trees grow crooked — orient on the seed | 10:15 | 11:30 |
| 10 | The wrong map — the screenplay trap | 11:30 | 12:30 |
| 11 | Turning broken trees into the forest I wanted | 12:30 | 13:45 |
| 12 | Closer | 13:45 | 14:15 |

---

## Slide 1 — Cold open: the forest I was growing (0:00–0:45)

**On screen:** "GROW THE RIGHT FOREST" in CP437/neon over a wide forest-canopy image.
Subtitle: *Minding the trees so you don't grow the wrong forest.*

**Say:** "I built a thing at home that would've cost six months and eighty thousand cloud
credits two years ago — nine hours of cloned AI voices reading *Neuromancer* over animated
ASCII art, free, on one gaming GPU. It worked. And I was so in love with the finished forest
that I stopped looking at the trees while they were still growing. That's the mistake this
whole talk is about."

**Point:** Lead with the confession, not the lesson. The audience should feel the excitement
*and* hear the foreshadowing in the same breath.

---

## Slide 2 — The forest in one breath (0:45–2:00)

**On screen:** the cover art; "Neuromancer · multi-voice · local · free." A forest canopy =
the finished bundle.

**Say:** Narrating *Neuromancer* as a multi-voice audiobook. Every voice is **F5-TTS
zero-shot cloning**, running locally on an **8 GB CUDA card** — no fine-tuning, no per-second
billing. The commercial route, ElevenLabs, penciled out to ~78,000 credits and roughly six
months. This runs overnight on a laptop. 24 chapters, ~30 speaking characters, animated
ANSI/BBS-style ASCII-art backgrounds, one scene per chapter. About nine hours end to end.

**Point:** The barrier to *growing a whole forest* — broadcast-length generated media — just
collapsed. That's the good news. The rest of the talk is the catch.

---

## Slide 3 — The grove and the one irreversible planting (2:00–3:15)

**On screen:** a left-to-right pipeline, drawn as a row of growing saplings ending in one big
terminal box:

```
source text ─► per-line CUE SCRIPT ─► per-voice TTS render ─► per-chapter video
                                                                      │
                                                                      ▼
                                                       FINAL STITCH (concat 9h + cover + re-encode)
```

**Say:** Five stages. Note the shape: lots of cheap, granular, **re-growable** saplings up
front — and then one **expensive, terminal, irreversible** step at the end. The stitch
concatenates nine hours, lays a cover image and an AAC track over the top, and re-encodes the
whole bundle. That last box is where money and time go to die — that's *planting the forest.*
Hold that thought.

---

## Slide 4 — The lapse: I stopped walking the rows (3:15–5:00)

**On screen:** Boyd's OODA loop with the **human** figure greyed out and stepped *outside* the
ring; the machine running all four nodes alone.

**Say:** Here's the honest part. As the trees grew, I didn't walk the rows. I didn't sit and
listen to each chapter as it came off the renderer. **Why not?** Two extremely human reasons.
One: I was **excited** — the forest was *right there*, I could already hear the finished thing.
Two: I was **lazy** about the tedious part, because QC on nine hours of audio is exactly as fun
as it sounds. So I let the *machine* run the entire loop by itself — Observe, Orient, Decide,
Act — with no human in it.

**Point:** This is the bug behind the bug. The voice swap on the next slide is a *symptom.* The
disease is that excitement and laziness quietly walked me out of my own OODA loop. John Boyd
gave fighter pilots that loop — Observe, Orient, Decide, Act — and the failure mode of
generative AI is letting the machine close the loop without you.

---

## Slide 5 — Trees with broken bases (5:00–6:30)

**On screen:** two quote bubbles — one labeled NARRATOR, one labeled CASE — with the labels
swapped and a red strike.

**Say:** In a couple of chapters, the **narrator and a character traded voices.** The AI spoke
a character's dialogue in the narrator's voice, and vice versa. Why? Gibson writes long
stretches of **untagged dialogue** — bare quotation marks, no "Case said," no "said the
Flatline." A human reader infers the speaker from rhythm and context. So does the model. And
sometimes the model infers **confidently and wrong.**

**Point:** From the canopy, the forest looked lush. Nothing crashed. No exception, no red text.
The render *succeeded.* It just succeeded at saying the wrong thing in the wrong voice — a tree
that's green and full up top and cracked clean through at the base.

---

## Slide 6 — You can't see a broken base from across the forest (6:30–7:45)

**On screen:** "Fluent · Plausible · Wrong · Silent — pick four."

**Say:** This is the signature failure mode of generative systems. A traditional bug throws:
stack trace, non-zero exit, failing assert. A generative bug **renders cleanly** and hands you
a polished artifact that happens to be incorrect. The only detector that fires is a **human
perceiving the output** — listening, watching, reading. And in a nine-hour render, a swapped
voice in chapter 14 is a needle in a haystack you have to consume in real time to find.

**Point:** Which is exactly the inspection I'd skipped on slide 4. The failure mode and my
laziness met in the middle. You cannot see a broken base from across the forest — you have to
walk up to the tree.

---

## Slide 7 — The cost asymmetry (7:45–9:00)

**On screen:** two bars, wildly different heights.

```
catch it at the SAPLING:   edit one tag → re-render one cue          ▌
catch it after PLANTING:   re-render chapter → re-concat 9h →
                           re-encode → re-upload                     ████████████████
```

**Say:** Same broken tree, two radically different prices, and the **only variable is where you
catch it.** At the sapling stage it's a one-line edit and a few seconds of TTS. After you've
planted the forest it's the whole terminal stage again, plus redelivery. The entire discipline
of this talk reduces to one move: **drag the detection point upstream of the expensive,
irreversible step.**

---

## Slide 8 — Walk the rows before you plant: the gate (9:00–10:15)

**On screen:** `STITCH_FINAL=0` with a big padlock; the phrase **"This is why we didn't burn
the whole video."**

**Say:** So the pipeline has a gate. By default it builds and ships the **individual chapter
videos** for human QC and **refuses to stitch the final bundle.** The nine-hour concat runs
only on an explicit go-ahead — one environment flag, `STITCH_FINAL`. Human-in-the-loop, placed
exactly at the cost boundary. In OODA terms: a human **Decides** before the machine is allowed
to **Act.** Per-chapter review caught the voice swap before anything got baked. My
collaborator's literal words when we found it: *"This is why we didn't burn the whole video."*
That sentence is the whole talk.

---

## Slide 9 — Why trees grow crooked: orient on the seed, not memory (10:15–11:30)

**On screen:**
```
[NARRATION] The Flatline began to chuckle, dry static.
[DIXIE]     You want me to pull the goddam plug?
[CASE]      No. I want you to walk me through it.
```

**Say:** The gate *catches* the bug; it doesn't *prevent* it. The root cause is that we let the
model **infer attribution at generation time** — we asked it "who's talking here?" nine hours
at a stretch. The fix is to make attribution **explicit and checkable**: every line carries a
speaker tag, resolved once, **verbatim from the source text** — never from the model's memory.
No cue reaches the renderer untagged, and a genuinely ambiguous line *blocks* the render
instead of guessing. In OODA terms: **Observe** the artifact, **Orient** on ground truth. The
answer is already on the line.

---

## Slide 10 — The wrong map: the screenplay trap (11:30–12:30)

**On screen:** a tempting shortcut crossed out: ❌ "just diff against the movie script."

**Say:** Obvious shortcut: there are *Neuromancer* screenplays floating around online — diff
the dialogue against one of those. **No.** Every screenplay is an **adaptation**: it cuts
scenes, reorders events, merges characters, and *reassigns lines* to make it play on screen.
Validate against it and you orient on a plausible **wrong oracle** and import *its* attribution
errors — you'd inject **more** than you fix. The authoritative ground truth is the **novel
itself**, not a convenient, plausible-looking proxy. Security folks know this one: **never
validate against the wrong oracle just because it's the easy one to reach.**

---

## Slide 11 — Turning broken trees into the forest I wanted (12:30–13:45)

**On screen:** the OODA loop again — but now the **human figure is back inside the ring**;
caption: **"the gate + the discipline."**

**Say:** Recovery came in two layers. The **mechanism** was straightforward: re-tag the broken
chapters against the book, re-grow those specific trees, re-stitch — the broken bases get
repaired without re-growing the whole forest. But the **real fix is behavioral.** The gate
plus the *discipline* to stay in the loop, so excitement never again substitutes for
inspection. A better model lowers the rate of crooked trees — never to zero — and it doesn't
touch the cost asymmetry at all. The habit is what holds. So: **Observe** the output, not the
exit code. **Orient** on ground truth, not a convenient proxy. **Decide** at the gate. *Then*
let it **Act.** And none of this is *Neuromancer*-specific — swap "nine-hour render" for a
batch of 10,000 generated support emails, an auto-refactored codebase, a synthetic training
set. Same shape, same fix.

---

## Slide 12 — Closer (13:45–14:15)

**On screen:** Dixie's dead-neon face; **"Trust the render. Verify the cut."**

**Say:** The cyberpunk irony writes itself: the construct does the work, the AI does the voices
— but a human still has to sit there and *listen*, because the machine will hand you a
flawless-looking lie and feel great about it. Grow the right forest by minding the trees. Keep
the human in the loop. Trust the render, verify the cut, and don't burn the whole video. —
Thanks. *(CryptoJones / OWASP; the ASCII-art + lo-fi engine is open source as
TheFlatlineSessions.)*

---

## Likely Q&A (pre-bake answers)

- **"Why not just have a bigger model and skip QC?"** A better model lowers the *rate* of
  silent-wrong, never to zero — and the cost asymmetry is unchanged. The gate is cheap
  insurance regardless of model quality.
- **"Couldn't you auto-detect the swap?"** Partly — diarization / forced alignment can flag
  *suspect* cues, but the ground-truth call still needs the source text and, for tone, a human
  ear. Automation narrows the haystack; it doesn't replace the listen.
- **"Isn't tagging every line a ton of manual work?"** It's front-loaded once per chapter and
  it's *checkable* — far cheaper than re-rendering nine hours, and it makes every future
  re-render deterministic.
- **"Wasn't the real problem just that you got lazy?"** Yes — and that's the point. Discipline
  is unreliable on its own; that's *why* you build the gate. The gate is what makes staying in
  the loop the path of least resistance instead of an act of willpower.

---

*CryptoJones (Aaron K. Clark) <cryptojones@owasp.org> + The Dixie Flatline Construct.*

*Proudly Made in Nebraska. Go Big Red! 🌽 <https://xkcd.com/2347/>*
