# TODO — Grow The Right Forest

Parked next-moves.

- [~] **Scaffold this as a real Apache-2.0 project** — canonical README/LICENSE/CI/footer
      done; pushed to GitHub. **Codeberg mirror still pending** (account repo cap on
      2026-06-08): re-point `origin` fetch to Codeberg and add it as a second pushurl when
      the cap clears, so one `git push origin main` updates both forges.
- [x] **Render the lightning talk to actual slides** — done via `build_slides.py`
      (python-pptx, shared CryptoJones talk theme) → `slides.pptx` / `slides.pdf`,
      15 slides from `talks/grow_the_right_forest.md`.
- [x] **Tight 5-minute cut** — `talks/grow_the_right_forest_5min.md` +
      `build_slides_5min.py` → `slides_5min.pptx` / `slides_5min.pdf` (7 slides, same theme).
- [ ] **Write the tag-lint validator** — `notes/lint_tags.py` to machine-enforce the
      tagging convention (no untagged cues, no unresolved `?`/`??`) before any render.
      *Lives in the AKC-Neuromancer repo, not here* — listed so it isn't lost.
