# Orrrchestra: the concept

An art piece about an orchestra of AI musicians in a pit, led by a conductor. It began
in the user's chat with a friend.

## The idea

- **Musicians:** each instrument is its own entity, with its own style, training, and
  skills. They embellish, subtract, and improvise, guided by the piece, the composer,
  and their own desires. They might create their own look.
- **Conductor:** an advanced entity, involved in any aspect of changing the music.
- **Rehearsals:** the orchestra refines a piece, then performs it.
- **Wrong notes:** players notice off notes, sometimes play them, and decide whether to
  keep them.
- **Music:** well-known public domain classics, hand-picked by the user. Star Wars and
  Talking Heads came up, but need licenses.

## Decisions

- A website, with about half its visitors expected on phones.
- Musical rules plus personality, not a generative AI model.
- Players play the written notes until a style slider moves. Tapping a player
  moves them from enabled, to disabled, to lead, and back. There can be several leads at once: all are favored, and
  each has their own line. The states last from piece to piece. A lead
  who would be silent for over two seconds plays the tune, and if a disabled player had the tune, someone else takes it.
- The conductor is always respectful, kind, and even-keeled: all business, with no anger,
  insults, or compliments. Directions are very specific (how many bars, which beat, which
  note), and it is always clear who they are talking to. By
  default they are very traditional: the written notes, well emphasized and impeccably
  timed. With a style on, their requests change notes and style more than volume.
- The musicians and the conductor go through changes of facial expression, but never look sad, grumpy, or angry.
- Each player has a personality, a motivation, and a current mood, even at rest. They
  never all sway together. When not playing they mostly just sit, with a small personal
  gesture now and then.
- Styles and world sliders matter more than intensity, which runs from -5
  to 5 and starts at 0.
- World styles change rhythm, timing, and which notes are played, more than they add
  instruments.
- Intensity -5 is very minimal: the bare melody with a single sparse accompaniment.
- Intensity 0 is thinned out too: about seven players, without needless doubling.
- About 10% of the musicians are left-handed: the trombone and the second viola.
- Visitors control the room: which hall, how much echo, where they sit, and the tone.
- The red line must follow the tip of the conductor's baton accurately.
- The conductor beats real patterns with the baton in the right hand; the left hand cues
  entrances on time and shapes phrases. Bows never touch the other hand.
- Each instrument is realistic, with its strings, buttons, keys, valves, or slide. Fingers, bows, and sticks move to the
  right places for the notes being played, from physical models of how each instrument plays its part.
- Each piece has its own arc, which decides who plays when, and its own intensity presets.
- Sixteen players: thirteen instruments, with a second viola, cello, and flute. A second is
  a full character with their own part, not a copy.
- Seating, wide: strings and the singer in front, woodwinds behind them, brass along the back, timpani and bass on the
  right, celesta on the left. Phones keep the same groups in more rows. Captions should stay clear of other players' faces.
- The bassoon player is a sleepy bear in pajamas and a nightcap, who wants five more minutes. Captions are cheerful, never glum.
- One singer, a baritone, sings pure notes with no words. He sings only in the slow, lyrical pieces (Air, Moonlight,
  Gymnopédie, Seventh) and only at featured moments, except with the Vocal conductor, where he takes every other phrase: judicious, never mechanical, so
  his part is written by hand. He is silent below intensity -2. The user removed the soprano because she didn't sound good.
- The celesta leads the Sugar Plum Fairy and visits Für Elise, Moonlight, and Gymnopédie for a few notes, like
  the singer. Elsewhere it rests.
- Visitors choose the conductor: Traditional (the default), Minimal, Romantic, Lively, or Vocal. They differ in tempo,
  volume, note lengths, preferred players, requests, gestures, and looks. All are kind, calm, and specific, and
  any may change the pitch or timing of written notes. So far they
  only move borrowed lines by octaves, for a lead or a stand-in; Minimal leaves notes out: few players, sparse harmony.
  Vocal favors the human voice: the singer's long notes float around the tune in every piece.
- He only ever sings long, held, single notes, whatever the conductor, style, or piece.
- Visitors control the pace, mostly to slow it down. Für Elise, Eine kleine Nachtmusik, and
  the Sugar Plum Fairy are unhurried by default.
- When a piece ends, the conductor bows, and another conductor takes their place and starts the next piece in the list.
- Pieces never end early unless the listener chooses to.
- Each player's looks and dance represent their instrument. Everyone has a chair, and a
  music stand they could really read.
- If the recordings take a moment to load, a progress bar says so.
- The page is compact: little scrolling.
- No bar or note views: nobody will look at MIDI sequences.
- Woodwinds are preferred in general: when choosing who carries a tune, pick them over
  violins, which can sound harsh. The flute sounds especially nice. The clarinet plays
  low, because it bites up high.
- Symphony No. 5: a softer, darker violin, with the flute and clarinet covering some of its line.
- Toccata: straight time, with swing saved for a few key moments. Less is more.
- Gymnopédie: opens the page; woodwinds play slightly ahead of the beat.
- Sugar Plum Fairy: celesta alone on the tune, over plucked strings; woodwinds take the middle.
- Bumblebee: mellow; starts with one or two players and builds in number and speed, led
  by woodwinds and low strings, with little violin.

## Not built yet

- Rehearsals, arguments, and wrong notes. Players don't listen to each other or change
  between performances.
- A human conductor. Conductors with favourite players or changing moods.
- A 3D pit, or players as projections at their seats. Other ideas: TV screens (Nam June
  Paik), a mannequin with a projected face (Laurie Anderson), or small multiples like a
  huge video call (Tufte).
