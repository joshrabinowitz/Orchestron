# Dance of the Sugar Plum Fairy: preparation notes

> Written at the time, so some details have changed since. Current decisions: `CONCEPT.md`.

Status: built. The design is `2026-12-26-celesta-and-conductors-design.md`; this file records the sources.

## Notes: done

`tools/sugarplum.py` holds all 52 bars, entered by hand. Run it to check bar lengths.

- Source: [Schirmer, 1918](https://archive.org/details/suiteforfullorch00tcha), E. Langer's four-hand piano arrangement (public domain).
- Checked against an [independent MIDI](https://tedmuller.us/Piano/SugarPlumFairy.htm): 830 of 867 note positions match. That file states no license, so we only compared with it; nothing was copied.
- Differences: every disputed bar was checked again in the scan, and the transcription follows the print. The other file has no strings in bars 41-43.
- Heard: the user listened and said it sounds OK. No note-by-note check by ear.
- Rejected: Daniel Rosen's LilyPond score on IMSLP, reported as CC BY-NC-SA.

## Celesta recordings: found

- First choice: Neil Bickford, [A Sampled Celesta](https://gitlab.com/Nbickford/a-sampled-celesta), CC0. Small copy, every whole tone C4 to C8: [copyist-celesta](https://github.com/Digital-Defiance/copyist-celesta).
- Backup: stamperadam, [Celeste Samples](https://freesound.org/people/stamperadam/packs/6166/), CC0.
- No bass clarinet recording found yet. VSCO 2, our current source, didn't list one.
