# Speaker Tagging Convention — AKC-Neuromancer

The master rules for cue-tagging every two/multi-voice script in `text/`. The whole point:
**no cue ever reaches the renderer without an explicit, source-verified speaker tag.** This
exists because a couple of chapters rendered with narrator/character voices swapped — the
model inferred the speaker from Gibson's *untagged* dialogue and got it wrong. Tagging moves
that decision out of the model's head at render time and onto the line, resolved once, by a
human, against the book.

---

## 0. Non-negotiables

1. **Every spoken line carries exactly one tag.** No untagged cues. Ever.
2. **Attribution comes ONLY from the source novel** (`/tmp/neuromancer.txt`) — from its
   dialogue tags, turn-taking, named address, and content. **Never** from training memory,
   and **never** from an adaptation/screenplay (adaptations reassign lines — see the talk).
3. **When the source is genuinely ambiguous, you do NOT guess.** You mark it for human
   resolution (§5). An unresolved ambiguity blocks the render.

---

## 1. The tag set

Canonical, ALL-CAPS, in square brackets. One tag per voice. Core set:

| Tag | Who | Voice reference |
|-----|-----|-----------------|
| `[NARRATION]` | All prose + all attributive phrases ("Case said") | `reference/aaron_ref.wav` |
| `[CASE]` | Case (dialogue only) | `reference/aaron_ref.wav` |
| `[DIXIE]` | Dixie Flatline / McCoy Pauley (ROM construct) | `reference/dixie_seed.wav` + DIXIE_AF timbre |
| `[MOLLY]` | Molly Millions | *PD seed — see cast roster* |
| `[ARMITAGE]` | Armitage / Corto | *PD seed* |
| `[WINTERMUTE]` | Wintermute | *PD seed* |
| `[NEUROMANCER]` | Neuromancer | *PD seed* |
| `[RIVIERA]` | Peter Riviera | *PD seed* |
| `[3JANE]` | 3Jane Tessier-Ashpool | *PD seed* |
| `[MAELCUM]` | Maelcum | *PD seed* |
| `[FINN]` | The Finn | *PD seed* |
| `[DEANE]` | Julius Deane | *PD seed* |
| `[LINDA]` | Linda Lee | *PD seed* |

- **Per-character voice mapping lives with the cast roster, not here** — this file governs
  *format and attribution*, the roster governs *which seed each tag clones from*.
- **Adding a speaker:** pick a single stable ALL-CAPS tag, register it in the cast roster
  with its PD seed, then use it. Walk-on / one-line characters reuse an existing seed + DSP
  rather than getting a new clone.
- **Note:** `[CASE]` and `[NARRATION]` are *different tags that share Aaron's voice*. Keep
  them distinct anyway — they document who's speaking, and the mapping can change later
  without re-tagging.

---

## 2. Line format

```
=== SCENE 03 — Dixie wakes (src 2120–2188) ===

[NARRATION] The Flatline began to chuckle, a thin sound, like static.
[DIXIE] How you doing, Dixie?
[CASE] Hey, bro,
[NARRATION] said a directionless voice.
[DIXIE] It's Case, man. Remember?
```

- **One cue per line.** A line is `[TAG]` + single space + the cue text.
- **A speaker change starts a new line.** Never put two speakers on one line.
- **Scene header:** `=== SCENE NN — short title (src AAAA–BBBB) ===` — `src` is the
  inclusive source-line range, for provenance/spot-checking.
- **Blank lines** separate cues/scenes freely; they're ignored by the renderer.
- **Comments:** a line starting with `#` is ignored by the renderer (used for §5 markers).

---

## 3. Splitting speech from its attribution

Gibson interleaves speech and "X said." The **quoted words go to the character; the
attributive phrase is `[NARRATION]`** (Aaron reads it). Split mid-sentence if needed:

Source:
> "No," Case said, "not yet."

Tagged:
```
[CASE] No,
[NARRATION] Case said,
[CASE] not yet.
```

If the attribution is trivial and trailing, you may still split it out so the character cue
stays clean:

Source:
> "You want me to pull the goddam plug?" the construct asked.

Tagged:
```
[DIXIE] You want me to pull the goddam plug?
[NARRATION] the construct asked.
```

---

## 4. Text normalization (applied as you tag)

1. **Strip the surrounding quotation marks** from spoken cues (the voice *is* the quote).
2. **Rejoin end-of-line hyphenation** (`ciga-\nrette` → `cigarette`).
3. **Strip `(...)` summary placeholders** — they're editorial, never spoken.
4. **Collapse runs of whitespace** to single spaces; keep sentence punctuation intact.
5. Keep the cue **verbatim** otherwise — do not paraphrase, modernize, or "clean up" Gibson.

---

## 5. The ambiguity protocol (the crux)

When the source leaves a line untagged, work the evidence **in this order**, all of it from
the text only:

1. **Explicit dialogue tag** nearby ("said the Flatline") → tag directly. Done.
2. **Turn-taking** in a clean two-person exchange → alternate speakers. Done.
3. **Named address / content** ("Case, you there?" implies the *other* party speaks) → tag.
4. **Still ambiguous?** STOP. Do not guess. Mark it:

```
[?CASE] Maybe it's Case, maybe it's the construct — three-way scene.
# RESOLVE 2026-06-08: src line 2161, three voices present (Case/Dixie/Wintermute),
#   no attributive tag for 12 lines. Confirm against book before lock.
```

- `[?TAG]` = best guess, **not yet trusted**. `[??]` = no defensible guess at all.
- **Any `?`/`??` tag is a hard block.** The pre-render validator (§6) refuses to render a
  chapter that still contains one. A human clears them against the source, then promotes
  `[?CASE]` → `[CASE]`.

This is the gate that the silent voice-swap got past. It can't get past it now: an
unresolved attribution is a *loud* failure (render refuses) instead of a *silent* one
(wrong voice, renders fine).

---

## 6. Validation (run before any render reads the file)

A chapter is **render-eligible** only if every non-blank, non-comment, non-header line:

- begins with a `[TAG]` that is in the registered tag set, and
- contains **no** `?`/`??` provisional tags.

Quick check (any untagged or provisional line prints and is a failure):

```bash
grep -nvE '^\s*$|^#|^===|^\[[A-Z0-9_]+\] ' text/<chapter>.txt   # untagged / malformed
grep -nE '^\[\?{1,2}' text/<chapter>.txt                         # unresolved ambiguity
```

Both must return nothing. (A small `notes/lint_tags.py` can wrap this with the registered
tag set + a nonzero exit — not yet written; ask and I'll add it.)

---

## 7. Worked example (untagged source → locked cues)

Source (untagged three-line exchange):
> The Flatline's tone was that of someone discussing weather.
> "You want I should hang around?"
> "No," Case said. "Pull the plug. And, Dix? You're a real artist."

Locked tagging:
```
[NARRATION] The Flatline's tone was that of someone discussing weather.
[DIXIE] You want I should hang around?
[CASE] No,
[NARRATION] Case said.
[CASE] Pull the plug. And, Dix? You're a real artist.
```

Note: line 2 is *untagged in the source*, but turn-taking + the named address "Dix" in
line 3 (Case addressing the construct) make it defensibly Dixie. That reasoning is the kind
the §5 protocol forces you to do **from the text** — not from memory of the novel.

---

## Provenance

CryptoJones (Aaron K. Clark) <cryptojones@owasp.org>. Extraction rule, repo-wide: verbatim
from the source file only — never from training memory.

---

*Proudly Made in Nebraska. Go Big Red! 🌽 <https://xkcd.com/2347/>*
