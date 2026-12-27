# Orrrchestra

An art piece: sixteen AI players, a singer, and a conductor you choose perform eleven classical pieces in your browser.

**See and hear it:** [joshrabinowitz.github.io/Orchestron](https://joshrabinowitz.github.io/Orchestron/)

[![The orchestra pit, with sixteen players, a singer, a conductor, and the play bar](docs/screenshot.png)](https://joshrabinowitz.github.io/Orchestron/)

## What it does

The players start by playing what is written. Move a style slider and they change their parts: into jazz, a West African rhythm, or their own habits. The violin can't leave a long note alone, and the cello arrives a little late.

- **Players:** each looks and dances like their instrument, moves their hands as the notes would really be played (strings, fingerings, valves, slide, bow, and sticks), and has a motivation and changing moods, shown under their name. Their faces change too, but never look sad, grumpy, or angry. Tap one to have them sit out, again to make them a lead (as many as you like, each with their own line), and once more to bring them back.
- **Conductor:** turns to a player, points, and says exactly what they want, always calmly and kindly: "Grow louder over 2 bars, toward the high G." By default they are traditional: phrasing, balance, and emphasis, with every note as written. Move a style slider and they ask for more, like fewer notes or swing. Tap to change the pace. When a piece ends, the conductor bows and walks off, and the next one walks on and starts the next piece.
- **Choice of conductor:** Traditional, Minimal, Romantic, Lively, or Vocal, whose singer holds long notes around the tune in every piece. Each has their own tempo, swells, note lengths, favorite instruments, gestures, and way of asking. Players keep to the written notes, though Minimal leaves many out, and a lead or a stand-in may borrow the tune in their own range.
- **Singer:** a baritone (a lion) sings long, held notes without words, at chosen moments in the four slow, lyrical pieces, or in every piece with the Vocal conductor. He sits until he is cued, then stands.
- **Pace:** slow the music to half speed, or speed it up by a quarter. The pitch stays the same.
- **Intensity:** runs from -5 to 5 and starts at 0. Draw on the bars, or pick a shape made for the piece: higher is louder, faster, and fuller. At -5 only the melody and one sparse accompaniment are left.
- **Room:** move the players to a studio, chamber room, recital hall, concert hall, cathedral, or outdoors. Set the echo, your seat, and the tone, or add an old-record sound.
- **Style:** mix in jazz, swing, avant-garde, or rhythms and scales from twelve world regions.
- **Seating:** strings and the singer in front, woodwinds behind them, brass along the back, and the timpani and bass on the right. You hear each player from where they sit.
- **Zoom:** see the whole pit or one player.
- **Pieces:** choose from eleven at the top of the page, from Bach to Rimsky-Korsakov, oldest first.

## How it works

The page is `index.html`, with the music in `songs/` and recorded instruments in `sounds/`. It needs no build step, libraries, or server, so you can also download the folder and open the page in a browser.

The players follow musical rules plus personality, not a generative AI model. Each starts from a written part and changes it when you move a style slider. All use recorded instruments, played through the Web Audio API, with a synthesizer as a fallback and a switch to compare. If the recordings take a moment to load, a progress bar shows how many are ready, and the synthesizer plays until then. The pit is drawn in SVG.

The notes come from free editions, mostly by the [Mutopia Project](https://www.mutopiaproject.org/) (the *Sugar Plum Fairy* was entered by hand), and were orchestrated for these sixteen players where needed. Two song files are CC BY-SA 4.0: see `songs/README.md`. The instrument recordings are CC0, and the singer's voice is CC BY 4.0: see `sounds/README.md`.

The world styles are sketches, not the real traditions.

## License

The code is under the MIT License: see `LICENSE`. These parts have their own terms:

- Music: `songs/README.md`. `songs/moonlight.js` and `songs/air.js` are CC BY-SA 4.0.
- Recordings: `sounds/README.md`. The instruments are CC0, and `sounds/baritone.js` is CC BY 4.0.
- Fonts inside `index.html`: Alegreya Sans and Jost, both under the SIL Open Font License 1.1.

## Project notes

- Concept, decisions, and what's not built yet: `CONCEPT.md`
- What changed in each version: `CHANGELOG.md`
- Design docs and plans, as written at the time: `docs/superpowers/`
- Instructions for coding agents: `AGENTS.md`
