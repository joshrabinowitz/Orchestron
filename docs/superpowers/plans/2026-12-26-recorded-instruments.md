# Recorded instruments: build plan

> Written at the time, so some details have changed since. Current decisions: `CONCEPT.md`.

**Goal:** nine more players use recordings, built the way the trial was.
**Design:** `docs/superpowers/specs/2026-12-26-recorded-instruments-design.md`
**How:** in one session on branch `recorded-instruments`. No test-driven development.

## Constraints

- Keep the approved `violin.js`, `cello.js`, and `horn.js` byte for byte, and leave
  their volumes and pitch choices alone.
- No new controls. The page must work from a folder, without a server.

## 1. Build the recordings

Files: `tools/sounds.py`, `sounds/*.js`, `sounds/README.md`

- [x] Add the nine players to `L`: kinds `sus`, `sp`, and `pz` (viola and bass only)
- [x] Add kind `hit` for timpani: 2.4 seconds, with a 1 second fade
- [x] Set the timpani pitches from measured fundamentals, not the autocorrelation:
      drums 1 to 5 are MIDI 41.43, 46.79, 49.48, 52.43, 54.60
- [x] Build to a temporary folder, resolve every `<<<CHECK`, copy only the nine new files

## 2. Play them

File: `index.html`

- [x] Load all twelve files
- [x] `sample()`: use `hit` when a player has it, let it ring, and skip slides
- [x] `sample()`: for the nine new players, move notes more than 5 semitones outside
      the recordings by octaves
- [x] Set `LOUD` for the nine from measured levels, for the user to adjust by ear
- [x] Button note when all are loaded: "All twelve players are recorded."

## 3. Check in a browser, from the folder

- [x] All twelve load with no errors; total size and load time noted
- [x] All ten pieces play, and each player makes sound alone
- [x] With one file missing, that player uses the synth and the rest still play
- [x] Desktop and phone widths look right
- [x] Notes longer than the recordings do not cut off badly

## 4. Finish

- [x] Update `README.md` and `CONTEXT1.md`; review the whole diff
- [x] The user approves publishing
