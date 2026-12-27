# Recorded instruments for all twelve players

> Written at the time, so some details have changed since. Current decisions: `CONCEPT.md`.

Status: approved by the user on 2026-12-26

## Why

Violin, cello, and horn recordings were a trial. The user called it a win on
2026-12-26, so the other nine players get recordings too.

## Goals

- Viola, bass, flute, oboe, clarinet, bassoon, trumpet, trombone, and timpani play
  recordings in all ten pieces.
- The page still starts right away, works from a folder, and falls back to the synth
  for any player whose recording is missing or fails.

## Not included

- New controls or changes to the page's look. The "Sound" button stays.
- Changes to the players' habits or the song files.
- Recordings for the drums, gongs, and drones that the style sliders add.

## Approaches

1. **Extend the trial (chosen):** same library, build script, and playback. One
   file per player, loaded in the background after the page. All twelve play in every
   piece, so loading by piece would save nothing. Cost: about 3 MB more to download.
2. **Wait for the first tap on Play, then load:** saves data for visitors who never
   press Play, but everyone else hears the synth first.
3. **Stronger compression:** 48 instead of 72 kbit/s saves about a third, but the three
   approved recordings would change or no longer match the rest.

## Design

- **Source:** VSCO 2 Community Edition, CC0, as now. It has all nine instruments.
- **Recordings per player:** held and short notes, plus plucked for viola and bass,
  about 12 to 19 in total, spread across the player's range. Timpani: one hit from
  each of the five drums, left to ring.
- **Size:** the first three files total 1.2 MB. Estimated total for twelve: 4 to 5 MB.
- **Pitch:** the script measures each recording and flags mismatches with its label.
  Timpani files are numbered, not labelled by note, so their pitches are checked by
  hand and written into the script.
- **Notes beyond the recordings:** 88 written notes sit more than 5 semitones outside
  the recorded range: 62 for viola and 13 for trombone in Grieg, and 13 elsewhere. When
  playing a recording, move such a note by octaves until it is in reach. The synth and
  song files keep the written pitch. Violin, cello, and horn are exempt, because this
  would change the sound the user approved.
- **Notes longer than the recordings:** some last over 3.2 seconds (Moonlight has 49).
  They crossfade back into the steady part of the recording. Applies to all players.
  Added during the build, when testing showed that these notes went silent early.
- **Volume:** set each player's level by ear against the approved three.
- **Page text:** when all twelve are loaded, the note by the button says so.

## Files

- `tools/sounds.py`: recording lists, timpani pitches
- `sounds/`: nine new files, updated credits in `README.md`
- `index.html`: load list, volumes, timpani playback, octave rule, button note
- `README.md`, `CONTEXT1.md`: say that all twelve are recorded

## Checking

No automated tests. The script must report no unexplained pitch mismatches. Then, in a
browser: all twelve load without errors, every piece plays, each player sounds right
alone, a missing file falls back to the synth, and the page works at phone width.
The user makes the final call by ear.

## Risks

- Twelve decoded instruments could use roughly 70 MB of memory, so try a real phone.
- Full pieces may get too loud or muddy with twelve recordings; volume is the fix.
