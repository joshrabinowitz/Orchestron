# Design: a celesta, Sugar Plum Fairy, and a choice of conductors

> Written at the time, so some details have changed since. Current decisions: `CONCEPT.md`.

Status: approved by the user on 2026-12-26. Changed at their request after listening: Sugar Plum is 40% slower, and
Minimal replaces Precise.

The user asked for: a celesta player with their own style, playing "as appropriate"; and several conductors to choose
from, with their differences described. The rest is Claude's proposal.

## 1. The celesta player

**Who:** a snow globe. The head is a glass globe with snow inside; the coat is frost blue with silver piping. They sit at
a small wooden celesta and play it with both hands. The snow settles at rest and swirls as they play.

| | |
|---|---|
| Wants | to make it snow indoors |
| At rest | letting it settle; counting flakes; perfectly still |
| Playing | snowing lightly; a small blizzard |
| Leading | snow for everyone |
| When noticed | a little shaken |
| At the end | settling, slowly |
| Own habit (when a style is on) | echo a short note an octave higher |

They move little: small, exact hands, and a slow tilt of the head that sends the snow sideways. Colour: percussion green.
Seat: back right, between the trombone and the timpani, who shift to make room. No face may be covered at either width.

**Sound:** Neil Bickford's "A Sampled Celesta" (CC0), added to `tools/sounds.py`. Notes ring on after the key is released.

**Where they play:**

| Piece | Part |
|---|---|
| Sugar Plum Fairy | The lead, at every intensity |
| Für Elise | The opening tune when it returns, softly, an octave up |
| Gymnopédie | A few notes of the tune in the second half |
| Moonlight | A few high notes near the end |
| The other seven | Rests: it would not suit them, or would not be heard |

Outside Sugar Plum they work like the singers: featured moments, not counted among the players per intensity, and silent
below -2. The page will say "sixteen players, two singers".

## 2. Dance of the Sugar Plum Fairy

The eleventh piece, from `tools/sugarplum.py`: E minor, 2/4, quarter = 48 (first built at 80), a little over two minutes.

| Line | Players |
|---|---|
| Tune | Celesta. The flute joins its top line only at high intensity |
| Offbeat chords | Violin, viola, second viola, plucked |
| Bass | Bass and cello, plucked |
| Falling runs | Clarinet; bassoon where they go too low |
| Middle section | Flutes and clarinet trade chords; oboe has the short answers; second cello holds the low B |
| Fast run before the tune returns | Celesta alone |
| Rest | Trumpet, trombone, timpani, both singers. The horn plays only in the middle section |

Shapes: "Tiptoe" (its own arc: quiet, a swell in the middle, a bright return), "Music box", and "Sugar rush".
Begins "on tiptoe"; ends "with a curtsy". At intensity -5 the celesta keeps the tune, with the cello under it.

## 3. The conductors

Four, chosen from a row of buttons above "Shape the intensity". The chosen one's description appears beside them:

    Choose the conductor
    [Traditional] [Minimal] [Romantic] [Lively]
    Romantic: slower and freer. Long phrases, big swells, and a little time taken at the end of each one.

| | Traditional (today's) | Minimal | Romantic | Lively |
|---|---|---|---|---|
| Tempo | as set | 4% slower | 8% slower | 6% faster |
| Follows the shape | gently | half as much | about three times as much, within limits on speed and quietness | about twice as much |
| Phrase endings | in time | in time | last section 6% slower | in time |
| Note lengths | as written | accompanists let notes ring | joined up | short and springy |
| Prefers, when choosing players | woodwinds | at most four, no doubling; up to two players share the tune, the rest play one written note a bar | strings and horn, fuller | woodwinds and plucked strings |
| Asks most for | the tune, swells, balance | space around notes, balance | swells, fades, singing the tune | accents, light beats |
| Gestures | medium | small and still | wide, slow, left hand shaping | quick, bouncing |
| Look | white mane, black tails, red tie | cropped grey hair, black roll-neck | long dark hair, wine velvet coat | red curls, green jacket, rolled sleeves |

- **All four** keep the user's rules: kind, calm, and specific, with no compliments or insults; the baton is in the
  right hand; real beat patterns. A conductor may change the pitch or timing of written notes, even with every
  style at zero (the user's decision, replacing an earlier rule against it). In v0.2.7 none changes a pitch or when a note starts; Minimal leaves notes out.
- **Traditional is the default** and must sound exactly as it does today.
- **Changing conductor while playing** keeps your place. The new one takes over at once, without stopping the music.
- **The Pace slider** works on top: 100% means the chosen conductor's own tempo.
- **Each says the same kind of request differently.** For a swell: Minimal, "Only slightly louder over 2 bars, please, up to the high G."
  Romantic, "Let this grow over 2 bars, and reach the G, please."

## Approaches considered

- **Celesta in every piece, or featured?** Featured, as with the singers. In every piece, it would be drowned out by the
  loud ones and wear thin in the rest.
- **How conductors differ:** one table of settings that the existing conductor code reads (chosen). Separate code for each
  would allow bigger differences but could break the default. Having them move the style sliders would be simplest, but
  breaks the rule that players keep to the written notes until the listener moves one.

## Not included

A human conductor, rehearsals, conductors with favourite players or moods, and remembering the choice between visits.

## Checks

At desktop and phone widths: Sugar Plum plays to the end, every written note sounds on time, and hands match the notes.
The other ten pieces with Traditional produce the same notes and times as before, apart from the celesta. Each conductor
gives measurably different tempo and volume. Then the user listens.

## Also in this release

Eine kleine Nachtmusik at 75% of its old speed (done on this branch).
