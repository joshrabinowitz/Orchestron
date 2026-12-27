# Songs

Each file holds one part per player, converted from free scores, except `evening.js`, an original piece. Every piece runs to the end of its score or movement; `bumblebee.js` is our own shorter form. The players' embellishments are added in the browser.

The arrangements for sixteen players were made by an AI, Claude, as rules in `tools/songs.py`. No human arranger was involved. The second viola, cello, and flute play:

- **Fifth and Seventh:** the second violin part (viola), the lower cello and bassoon notes (cello), and the lower flute notes (flute, which also covers second violin in the Fifth).
- **Other pieces:** inner lines, doubled lines, or simple harmony we added.

The baritone part in `air.js`, `moonlight.js`, `gymnopedie.js`, `seventh.js`, and `evening.js` is also Claude's: phrases borrowed from the score, and long harmony notes chosen by hand. None of the older pieces was written for voices. The second baritone has no part in these files: the page works out his notes, in `duet()` in `index.html`. The soprano sings a few long notes, chosen by hand, in the same five files.

The celesta leads `sugarplum.js`, as Tchaikovsky wrote it. Its few notes in `elise.js`, `moonlight.js`, and `gymnopedie.js` are the melody an octave higher, added by Claude.

| File | Source | License | What we changed |
|---|---|---|---|
| `grieg.js` | [Mutopia: Dans l'antre du roi de la montagne](https://www.mutopiaproject.org/ftp/GriegE/O46/Dans_l_antre_du_roi_de_la_montagne/) | CC0 | Piano score, orchestrated |
| `toccata.js` | [Mutopia: Toccata and Fugue](https://www.mutopiaproject.org/ftp/BachJS/BWV565/ToccataFugue/) | CC0 | Organ score, orchestrated |
| `elise.js` | [Mutopia: Für Elise](https://www.mutopiaproject.org/ftp/BeethovenLv/WoO59/fur_Elise_WoO59/) | CC0 | Piano score, orchestrated |
| `fifth.js` | [Mutopia: Symphony No. 5, 1st movement](https://www.mutopiaproject.org/ftp/BeethovenLv/O67/Symphony5_1/) | CC0 | Full score; trombone plays second violin; flute and clarinet cover first violin where they rest |
| `moonlight.js` | [Mutopia: Sonata No. 14](https://www.mutopiaproject.org/ftp/BeethovenLv/O27/moonlight/), typeset by Stewart Holmes | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | Piano score, orchestrated |
| `gymnopedie.js` | [Mutopia: Gymnopédie No. 1](https://www.mutopiaproject.org/ftp/SatieE/gymnopedie_1/) | CC0 | Piano score, orchestrated |
| `nachtmusik.js` | [Mutopia: Eine kleine Nachtmusik, 1st movement](https://www.mutopiaproject.org/ftp/MozartWA/KV525/eine-kleine-nachtmusik-mvt1/) | CC0 | String parts; winds and brass added |
| `air.js` | [Mutopia: Air, BWV 1068](https://www.mutopiaproject.org/ftp/BachJS/BWV1068/bach-air/), typeset by jeff covey | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | String parts; winds and brass added |
| `bumblebee.js` | Melody entered by hand | Public domain melody | Accompaniment and form are Claude's |
| `sugarplum.js` | [Piano four hands arrangement by E. Langer](https://archive.org/details/suiteforfullorch00tcha) (New York: G. Schirmer, 1918), entered by hand in `tools/sugarplum.py` | Public domain | Orchestrated by Claude, not from Tchaikovsky's full score |
| `evening.js` | Composed for this orchestra in `tools/evening.py` | Original, by an AI, `ant:opus-5.6:~low`, 2026 | Not based on any score |
| `seventh.js` | [Mutopia: Symphony No. 7, 2nd movement](https://www.mutopiaproject.org/ftp/BeethovenLv/O92/Symphony7_2/) | CC0 | Full score; trombone plays second violin |

## How the Sugar Plum Fairy was checked

`tools/sugarplum.py` holds all 52 bars, entered by hand from the Schirmer scan. Run it to check the bar lengths.

- Compared with an [independent MIDI file](https://tedmuller.us/Piano/SugarPlumFairy.htm): 830 of 867 note positions match. Every
  disputed bar was checked again in the scan, and ours follows the print. That file states no license, so nothing was copied.
- Not used: Daniel Rosen's LilyPond score on IMSLP, reported as CC BY-NC-SA.
