# Musician clicks and a Vocal conductor: plan

> Written at the time, so some details have changed since. Current decisions: `CONCEPT.md`.

**Goal:** the design in `docs/superpowers/specs/2026-12-27-musician-clicks-and-vocal-design.md`.
**Where:** all code in `index.html`. No automated tests (project rule); checks run in up to four headless Chromes at a time.

- [x] **1. Shared.** `RANGE` (by instrument), `tuneFor(pc,k,j,s)`: the section's tune moved by octaves into player `j`'s range, one note at a
  time; for singers, thinned to notes at least .32 s apart; for the timpani, the bass line's rhythm.
- [x] **2. States.** `off` (a Set of player numbers) and `boss` (a number, or -1), read by `bareParts()` and `build()`.
- [x] **3. Clicks.** `cycle(p)` replaces `notice(p)`: updates the look and `aria-label` at once, then after 350 ms calls `restyle()`, keeps
  `ended`, and has the conductor speak. A volume gate per player silences held notes.
- [x] **4. Vocal.** `CONDUCTORS.vocal` with `sings:true`, and `DRESS.vocal`.
- [x] **5. Words.** Page intro, `CONCEPT.md`, `README.md`, `CHANGELOG.md` under "Unreleased".
- [x] **6. Check.** Traditional unchanged. Each player as lead and disabled in every piece; everyone disabled; states kept across pieces and
  conductors; clicks while playing, paused, and ended; keyboard; desktop and phone.
