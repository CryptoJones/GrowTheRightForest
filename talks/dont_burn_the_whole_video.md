# Don't Burn the Whole Video
### Staging gates for generative-AI pipelines
*A 15-minute lightning talk — CryptoJones + The Dixie Flatline Construct*

---

## Abstract (CFP blurb)

I'm rendering William Gibson's *Neuromancer* as a multi-voice audiobook — nine hours of
locally-cloned AI voices over animated ASCII art, free, on a single 8 GB GPU. Then the AI
narrator confidently spoke a character's lines in the narrator's voice, and nobody errored.
This is the talk about the bug you can't catch with a unit test, the cost asymmetry that
decides whether it costs you one cue or nine hours, and the three rules that keep a
generative pipeline from silently corrupting its own output — three moves that keep the
human in Boyd's OODA loop: **stage and gate, pin to ground truth, and design for the
silent-wrong failure.**

---

## Timing map (≈13 min content + ~2 min Q&A)

| # | Slide | In | Out |
|---|-------|----|----|
| 1 | Title | 0:00 | 0:30 |
| 2 | The project in one breath | 0:30 | 2:00 |
| 3 | The pipeline | 2:00 | 3:30 |
| 4 | The bug | 3:30 | 5:30 |
| 5 | Why this is the scary kind of bug | 5:30 | 7:00 |
| 6 | The cost asymmetry | 7:00 | 8:30 |
| 7 | The gate | 8:30 | 10:00 |
| 8 | The real fix: put the tag on the line | 10:00 | 11:30 |
| 9 | The screenplay trap | 11:30 | 12:30 |
| 10 | Keep the human in the OODA loop | 12:30 | 13:30 |
| 11 | Closer | 13:30 | 14:00 |

---

## Slide 1 — Title (0:00–0:30)

**On screen:** "DON'T BURN THE WHOLE VIDEO" in CP437/neon. Subtitle: *Staging gates for
generative-AI pipelines.*

**Say:** "I built a thing at home that would've cost six months and eighty thousand cloud
credits two years ago. It worked. Then it lied to me in a voice I gave it. Here's what that
taught me about shipping anything a machine generates."

---

## Slide 2 — The project in one breath (0:30–2:00)

**On screen:** the cover art; "Neuromancer, two-ish voices, local, free."

**Say:** Narrating *Neuromancer* as a multi-voice audiobook. Every voice is **F5-TTS
zero-shot cloning**, running locally on an **8 GB CUDA card**. No fine-tuning, no per-second
billing. The commercial route — ElevenLabs — penciled out to ~78,000 credits and roughly six
months for the whole novel. This runs overnight on a laptop. 24 chapters, ~30 speaking
characters, video backgrounds are animated ANSI/BBS-style ASCII art, one scene per chapter.
The whole thing is about nine hours long.

**Point:** the barrier to generating broadcast-length media just collapsed. That's the good
news. The rest of the talk is the catch.

---

## Slide 3 — The pipeline (2:00–3:30)

**On screen:** a left-to-right pipeline diagram:

```
source text ─► per-line CUE SCRIPT ─► per-voice TTS render ─► per-chapter video
                                                                      │
                                                                      ▼
                                                       FINAL STITCH (concat 9h + cover + re-encode)
```

**Say:** Five stages. Note the shape: lots of cheap, granular, repeatable steps up front —
and then one **expensive, terminal, irreversible** step at the end. The stitch concatenates
nine hours, lays a cover image and an AAC track over the top, and encodes the whole bundle.
That last box is where money and time go to die. Hold that thought.

---

## Slide 4 — The bug (3:30–5:30)

**On screen:** two quote bubbles — one labeled NARRATOR, one labeled CASE — with the labels
swapped and a red strike.

**Say:** In a couple of chapters, the **narrator and a character traded voices.** The AI
spoke a character's dialogue in the narrator's voice, and vice versa. Why? Gibson writes
long stretches of **untagged dialogue** — bare quotation marks, no "Case said," no "said the
Flatline." A human reader infers the speaker from rhythm and context. So does the model. And
sometimes the model infers **confidently and wrong.**

**Point:** nothing crashed. No exception. No red text. The render *succeeded.* It just
succeeded at saying the wrong thing in the wrong voice.

---

## Slide 5 — Why this is the scary kind of bug (5:30–7:00)

**On screen:** "Fluent. Plausible. Wrong. Silent." — pick four.

**Say:** This is the signature failure mode of generative systems. A traditional bug throws.
You get a stack trace, a non-zero exit, a failing assert. A generative bug **renders
cleanly** and hands you a polished artifact that happens to be incorrect. The only detector
that fires is a **human perceiving the output** — listening, watching, reading. And in a
nine-hour render, a swapped voice in chapter 14 is a needle in a haystack you have to consume
in real time to find.

---

## Slide 6 — The cost asymmetry (7:00–8:30)

**On screen:** two bars, wildly different heights.

```
catch it at the CHAPTER:   edit one tag → re-render one cue          ▌
catch it after the STITCH: re-render chapter → re-concat 9h →
                           re-encode → re-upload                     ████████████████
```

**Say:** Same bug, two radically different prices, and the **only variable is where you catch
it.** Upstream it's a one-line edit and a few seconds of TTS. Downstream it's the whole
terminal stage again, plus redelivery. The entire discipline of this talk reduces to one
move: **drag the detection point upstream of the expensive irreversible step.**

---

## Slide 7 — The gate (8:30–10:00)

**On screen:** `STITCH_FINAL=0` with a big padlock; the phrase **"This is why we didn't burn
the whole video."**

**Say:** So the pipeline has a gate. By default it builds and ships the **individual chapter
videos** for human QC and **refuses to stitch the final bundle.** The nine-hour concat runs
only on an explicit go-ahead — one environment flag, `STITCH_FINAL`. Human-in-the-loop,
placed exactly at the cost boundary. Per-chapter review caught the voice swap before anything
got baked. My collaborator's literal words when we found it: *"This is why we didn't burn the
whole video."* That sentence is the whole talk.

---

## Slide 8 — The real fix: put the tag on the line (10:00–11:30)

**On screen:**
```
[NARRATION] The Flatline began to chuckle, dry static.
[DIXIE]     You want me to pull the goddam plug?
[CASE]      No. I want you to walk me through it.
```

**Say:** The gate catches the bug; it doesn't *prevent* it. The root cause is that we let the
model **infer attribution at generation time.** The fix is to make attribution **explicit and
checkable**: every line carries a speaker tag, resolved once, **verbatim from the source
text** — never from the model's memory. No cue reaches the renderer untagged. You stop asking
the model "who's talking here?" nine hours at a time. The answer is already on the line.

---

## Slide 9 — The screenplay trap (11:30–12:30)

**On screen:** a tempting shortcut crossed out: ❌ "just diff against the movie script."

**Say:** Obvious shortcut: there are *Neuromancer* screenplays floating around online — diff
the dialogue against one of those. **No.** Every screenplay is an **adaptation**: it cuts
scenes, reorders events, merges characters, and *reassigns lines* to make it play on screen.
Validate against it and you import *its* attribution choices — you'd inject **more** errors
than you fix. The authoritative ground truth is the **novel itself**, not a convenient,
plausible-looking proxy. Security folks know this one: **never validate against the wrong
oracle just because it's the easy one to reach.**

---

## Slide 10 — Keep the human in the OODA loop (12:30–13:30)

**On screen:** Boyd's loop, weaponized for generative pipelines:

```
OBSERVE  → inspect the OUTPUT, not the exit code   (it fails fluently)
ORIENT   → pin to ground truth, not a plausible proxy   (the screenplay trap)
DECIDE   → a human approves at the gate
ACT      → the expensive, irreversible commit — ONLY after Decide
```

Three rules to take home: **stage & gate · pin to ground truth · design for silent-wrong.**

**Say:** John Boyd gave fighter pilots the OODA loop — Observe, Orient, Decide, Act. The
failure mode of generative AI is letting the *machine* run the whole loop by itself: it Acts
on a bad Orient, and you find out nine hours later. So keep the human **in** the loop.
Observe the artifact, not the return code. Orient on the source, not a convenient proxy.
Decide at the gate. *Then* let it Act. And none of this is *Neuromancer*-specific — swap
"nine-hour render" for a batch of 10,000 generated support emails, an auto-refactored
codebase, a synthetic training set. Same shape, same fix.

---

## Slide 11 — Closer (13:30–14:00)

**On screen:** Dixie's dead-neon face; **"Trust the render. Verify the cut."**

**Say:** The cyberpunk irony writes itself: the construct does the work, the AI does the
voices — but a human still has to sit there and *listen*, because the machine will hand you a
flawless-looking lie and feel great about it. Keep the human in the loop. Trust the render,
verify the cut, and don't burn the whole video. — Thanks. *(CryptoJones / OWASP; the
ASCII-art + lo-fi engine is open source as TheFlatlineSessions.)*

---

## Likely Q&A (pre-bake answers)

- **"Why not just have a bigger model and skip QC?"** A better model lowers the *rate* of
  silent-wrong, never to zero — and the cost asymmetry is unchanged. The gate is cheap
  insurance regardless of model quality.
- **"Couldn't you auto-detect the swap?"** Partly — diarization / forced alignment can flag
  *suspect* cues, but the ground-truth call still needs the source text and, for tone, a
  human ear. Automation narrows the haystack; it doesn't replace the listen.
- **"Isn't tagging every line a ton of manual work?"** It's front-loaded once per chapter and
  it's *checkable* — far cheaper than re-rendering nine hours, and it makes every future
  re-render deterministic.

---

*Proudly Made in Nebraska. Go Big Red! 🌽 <https://xkcd.com/2347/>*
