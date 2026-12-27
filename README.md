# Orrrchestra

An art piece: twelve AI players and one conductor perform ten classical pieces in your browser.

**See and hear it:** [joshrabinowitz.github.io/Orchestron](https://joshrabinowitz.github.io/Orchestron/)

[![The orchestra pit, with twelve players, a conductor, and the play bar](docs/screenshot.png)](https://joshrabinowitz.github.io/Orchestron/)

## What it does

The players start by playing what is written. Urge one and they change their own part: into jazz, a West African scale, or their own habits. The violin can't leave a long note alone, and the cello arrives a little late.

- **Players:** tap one in the pit to urge them into a new style.
- **Conductor:** tap to change the tempo.
- **Shape:** every piece starts with its own, an arch for each phrase, tallest where the music peaks. Draw your own to change how intense the music gets: higher is louder, faster, and fuller.
- **Style:** mix in jazz, swing, avant-garde, or musical traits from twelve world regions.
- **Zoom:** see the whole pit or one player.
- **Pieces:** choose from ten at the top of the page, from Grieg to Beethoven.

## How it works

The page is `index.html`, with the music in `songs/` and recorded instruments in `sounds/`. It needs no build step, libraries, or server, so you can also download the folder and open the page in a browser.

The players follow musical rules plus personality, not a generative AI model. Each starts from a written part and changes it when urged, or when you move a style slider. All twelve use recorded instruments, played through the Web Audio API, with a synthesizer as a fallback and a switch to compare. The pit is drawn in SVG.

The notes come from free editions, mostly by the [Mutopia Project](https://www.mutopiaproject.org/), and were orchestrated for these twelve players where needed. Two song files are CC BY-SA 4.0: see `songs/README.md`. The recordings are CC0: see `sounds/README.md`.

The world styles are sketches, not the real traditions.

## Project notes

- Background and ideas: `CONTEXT1.md`
- Instructions for coding agents: `AGENTS.md`
