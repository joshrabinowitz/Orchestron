# Orrrchestra: the concept

An art piece about an orchestra of AI musicians in a pit, led by a conductor. It began in the user's chat with a friend.

This file holds the idea and the user's current decisions. Past versions: `CHANGELOG.md`.

## The idea

- **Musicians:** each instrument is its own entity, with its own style, training, and skills. They embellish, subtract, and
  improvise, guided by the piece, the composer, and their own desires. They might create their own look.
- **Conductor:** an advanced entity, involved in any aspect of changing the music.
- **Rehearsals:** the orchestra refines a piece, then performs it.
- **Wrong notes:** players notice off notes, sometimes play them, and decide whether to keep them.
- **Music:** well-known public domain classics, hand-picked by the user. Star Wars and Talking Heads came up, but need licenses.

## The page

- A website, with about half its visitors expected on phones. Compact, with little scrolling.
- Musical rules plus personality, not a generative AI model.
- No bar or note views: nobody will look at MIDI sequences.
- If the recordings take a moment to load, a progress bar says so.

## The players

- Sixteen players: thirteen instruments, with a second viola, cello, and flute. A second is a full character with their own part, not a copy.
- Each has a personality, a motivation, and a current mood, even at rest. Their looks and dance represent their instrument.
- They never all sway together. When not playing they mostly just sit, with a small personal gesture now and then.
- Faces change expression, the conductor's too. They don't have to be happy: calm, absorbed, or curious is fine. They just never look
  sad, grumpy, or angry. Captions are never glum.
- Each instrument is realistic, with its strings, buttons, keys, valves, or slide. Fingers, bows, and sticks move to the right
  places for the notes being played, from physical models of how each instrument plays its part. Bows never touch the other hand.
- About 10% are left-handed: the trombone and the second viola.
- Everyone has a chair, and a music stand they could really read.
- Seating, wide: a front row with the soprano on one side of the conductor and the two baritones on the other, strings outside them, and
  the celesta and bass at the ends. A viola and a cello behind them. Around the back, from the left: woodwinds, brass, timpani.
  Phones keep similar groups in more rows. Captions stay clear of other players' faces.
- The bassoon player is a sleepy bear in pajamas and a nightcap, who wants five more minutes.
- The celesta leads the Sugar Plum Fairy and visits Für Elise, Moonlight, and Gymnopédie for a few notes. Elsewhere it rests.

## The singers

- Use human voices only at notes where they are especially ear-pleasing with the music. The Vocal
  conductor is the one exception.
- Two baritones, a lion and a frog, and a soprano, a moon in a midnight gown, singing pure notes with no words. Only long, held, single notes, whatever the conductor, style, or piece.
- The lion is the first singer. He sings in the slow, lyrical pieces (Air, Moonlight, Gymnopédie, Seventh, Evening Waltz), only at featured moments. Judicious, never
  mechanical, so that part is written by hand. He is silent there below intensity -2.
- With the Vocal conductor the lion sings in every piece, every other phrase and at the peaks. The user chose to keep this as it is.
- The frog sings a second line under the lion's, only on long notes where both fit the chord and nobody plays a half step away.
  Otherwise he rests, and with Minimal he does not join in. If the lion sits out, the frog takes his line.
- The soprano sings a few long notes above the others, written by hand, in the same slow pieces. She rests with Minimal, and keeps to
  those notes with Vocal. The user chose her voice, VocalSet's `female7`, by ear. An earlier soprano, `female5`, was removed because she
  didn't sound good.

## The conductors

- Always respectful, kind, and even-keeled: all business, with no anger, insults, or compliments.
- Directions are very specific (how many bars, which beat, which note), and it is always clear who they are talking to.
- Traditional by default: the written notes, well emphasized and impeccably timed. With a style on, requests change notes and
  style more than volume.
- Visitors choose: Traditional, Minimal, Romantic, Lively, or Vocal. They differ in tempo, volume, note lengths, preferred
  players, requests, gestures, and looks.
- Minimal leaves notes out: few players, sparse harmony. Vocal favors the human voice, with the singers' long notes around the tune.
- Any conductor may change the pitch or timing of written notes. So far they only move borrowed lines by octaves, for a lead or
  a stand-in.
- They beat real patterns with the baton in the right hand; the left hand cues entrances on time and shapes phrases.
- The red line must follow the tip of the baton accurately.
- When a piece ends, the conductor bows, and another takes their place and starts the next piece in the list.

## What visitors control

- **Players:** tapping one moves them from enabled, to disabled, to lead, and back. The states last from piece to piece.
  - There can be several leads at once: all are favored, and each has their own line. A lead who would be silent for over two
    seconds plays the tune.
  - If a disabled player had the tune, someone else takes it.
- **Styles:** players keep to the written notes until a style slider moves. Styles and world sliders matter more than intensity.
  World styles change rhythm, timing, and which notes are played, more than they add instruments.
- **Intensity:** from -5 to 5, starting at 0. At -5, the bare melody with a single sparse accompaniment. At 0, about seven
  players, without needless doubling.
- **Pace:** mostly to slow the music down.
- **Room:** which hall, how much echo, where they sit, and the tone.

## The music

- Each piece has its own arc, which decides who plays when, and its own intensity presets.
- Pieces never end early unless the listener chooses to.
- Woodwinds are preferred in general: when choosing who carries a tune, pick them over violins, which can sound harsh. The flute
  sounds especially nice. The clarinet plays low, because it bites up high.
- **Gymnopédie:** opens the page; woodwinds play slightly ahead of the beat.
- **Toccata:** straight time, with swing saved for a few key moments. Less is more.
- **Symphony No. 5:** a softer, darker violin, with the flute and clarinet covering some of its line.
- **Sugar Plum Fairy:** celesta alone on the tune, over plucked strings; woodwinds take the middle.
- **Evening Waltz:** the one original, composed by an AI because the user asked for an ear-pleasing classical piece. The user chose
  its credit: the slug, `ant:opus-5.6:~low`. The flute has the tune first, the cello has the dark middle, and everyone returns together.
- **Bumblebee:** mellow; starts with one or two players and builds in number and speed, led by woodwinds and low strings, with
  little violin.
- **Für Elise, Eine kleine Nachtmusik, and the Sugar Plum Fairy:** unhurried by default.

## Not built yet

- Rehearsals, arguments, and wrong notes. Players don't listen to each other or change between performances.
- A human conductor. Conductors with favorite players or changing moods.
- A 3D pit, or players as projections at their seats. Other ideas: TV screens (Nam June Paik), a mannequin with a projected face
  (Laurie Anderson), or small multiples like a huge video call (Tufte).
