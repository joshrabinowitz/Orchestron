# Orrrchestra

An art piece: sixteen AI players, three singers, and a conductor you choose perform eleven classical pieces, and one written for them, in your browser.

**See and hear it:** [joshrabinowitz.github.io/Orchestron](https://joshrabinowitz.github.io/Orchestron/)

[![The orchestra pit, with sixteen players, three singers, a conductor, and the play bar](docs/screenshot.png)](https://joshrabinowitz.github.io/Orchestron/)

## What it does

The players start by playing what is written. Move a style slider and they change their parts: into jazz, a West African rhythm, or their own habits. The violin can't leave a long note alone, and the cello arrives a little late.

- **Players:** each looks and dances like their instrument, and their hands move as the notes would really be played. Each has a motivation and changing moods, shown under their name.
- **Tap a player** to have them sit out, again to make them a lead, and once more to bring them back. You can have several leads, each with their own line.
- **Conductor:** turns to a player, points, and says exactly what they want, always calmly and kindly: "Grow louder over 2 bars, toward the high G." Tap the conductor to change the pace.
- **Choice of conductor:** Traditional, Minimal, Romantic, Lively, or Vocal. Each has their own tempo, swells, favorite instruments, and gestures. When a piece ends, the conductor bows, and the next one takes over with the next piece.
- **Singers:** two baritones, a lion and a frog, and a soprano, a moon. The lion sings long, held notes without words, in the five slow, lyrical pieces, or in every piece with the Vocal conductor. The frog joins underneath where the two voices blend. The soprano adds a few long, high notes to the slow pieces.
- **Pieces:** twelve, oldest first, from Bach to *Evening Waltz*, a new piece by an AI, `ant:opus-5.6:~low`.
- **Pace:** from half speed to a quarter faster. The pitch stays the same.
- **Intensity:** from -5 to 5. Draw on the bars, or pick a shape made for the piece: higher is louder, faster, and fuller. At -5 only the melody and one sparse accompaniment are left.
- **Room:** a studio, chamber room, recital hall, concert hall, cathedral, or outdoors. Set the echo, your seat, and the tone, or add an old-record sound.
- **Style:** mix in jazz, swing, avant-garde, or rhythms and scales from twelve world regions. The world styles are sketches, not the real traditions.
- **Zoom:** see the whole pit or one player.

## How it works

The page is `index.html`, with the music in `songs/` and recorded instruments in `sounds/`. It needs no build step, libraries, or server, so you can also download the folder and open the page in a browser.

The players follow musical rules plus personality, not a generative AI model. Each starts from a written part and changes it when you move a style slider. All use recorded instruments, played through the Web Audio API, with a synthesizer as a fallback and a switch to compare. If the recordings take a moment to load, a progress bar shows how many are ready, and the synthesizer plays until then. The pit is drawn in SVG.

The notes come from free editions, mostly by the [Mutopia Project](https://www.mutopiaproject.org/) (the *Sugar Plum Fairy* was entered by hand, and *Evening Waltz* is original), and were orchestrated for these sixteen players where needed.

## License

The code is under the MIT License: see `LICENSE`. These parts have their own terms:

- Music: `songs/README.md`. `songs/moonlight.js` and `songs/air.js` are CC BY-SA 4.0.
- Recordings: `sounds/README.md`. The instruments are CC0, and `sounds/baritone.js` and `sounds/soprano.js` are CC BY 4.0.
- Fonts inside `index.html`: Alegreya Sans and Jost, both under the SIL Open Font License 1.1.

## Project notes

- Concept, decisions, and what's not built yet: `CONCEPT.md`
- What changed in each version: `CHANGELOG.md`
- Instructions for coding agents: `AGENTS.md`
