# Celesta, Sugar Plum Fairy, and Conductors: Implementation Plan

> Written at the time, so some details have changed since. Current decisions: `CONCEPT.md`.

> **For agentic workers:** use superpowers:executing-plans, one task at a time. No test-driven development (`AGENTS.md`).

**Goal:** a celesta player, an eleventh piece, and four conductors to choose from.
**Architecture:** the celesta is player 17 in `PL`, after the singers, so existing song files keep their order. Conductors are
one table, `CONDUCTORS`, read by `build()` and `conduct()`; the current one is `con`.
**Spec:** `docs/superpowers/specs/2026-12-26-celesta-and-conductors-design.md`

## Global constraints

- Plain HTML, CSS, JavaScript; no dependencies; works from a folder. Edit scripts, not generated files.
- With Traditional and no celesta notes, `ev` must equal the published version's, for all ten old pieces.
- A conductor may change pitch or timing, by the user's later decision. In v0.2.7 none does; Minimal leaves notes out.
- Commit only when the user says so.

## Review focus

- Changing conductor mid-piece: same place in the music, still playing (task 4).
- Changing conductor after the end, or before the first play: no error (task 4).
- Celesta recording missing: the synth plays instead (task 3).
- Intensity -5 in Sugar Plum: celesta plus cello only (task 3).
- Phone width: no face covered, and the new buttons fit (task 5).

## Tasks

- [x] **1. Sound.** `tools/sounds.py`: optional instrument names after the output folder; `Celesta` from the CC0 set, a major
  third apart, as `hit`. Produces `sounds/celesta.js`. Check: 12 notes, pitch within 10 cents.
- [x] **2. Songs.** `tools/songs.py`: `Celesta` as an optional part, written at index 17; `song(10,'sugarplum',...)`,
  L=104, seg=8, u=1.25 (first built at .75); featured lines in `elise`, `gymnopedie`, `moonlight`. Check: the other seven files are unchanged, and
  every note in `sugarplum.py` is in some player's part.
- [x] **3. Player.** `index.html`: `PL`, `LOOK`, `SOUL`, `DANCE`, `REST`, `TIMING`, `BOW`, `ARMS`, `STANDS`, `LOUD`, `ORNAMENT`,
  `arrange()`, `plan()`, `keys()` for the hands, seats, `ARCS.sugarplum`, plucked strings outside the middle section.
  Outside Sugar Plum the celesta is a guest: not counted, silent below -2.
- [x] **4. Conductors.** `CONDUCTORS={trad,minimal,romantic,lively}` with tempo, shape, phrase ends, note lengths, preferences,
  requests, wording, gestures, look; buttons in `#leader`; `setConductor(id)` calls `restyle()`.
- [x] **5. Check** at both widths in headless Chrome: old pieces unchanged, conductors differ, hands, no errors, screenshots.
- [x] **6. Words.** Credits, `CONCEPT.md`, `README.md`, `AGENTS.md`, `CHANGELOG.md`, footer, player counts, screenshot.
