# Orrrchestra

An art piece: twelve AI players and one conductor perform short classical openings in your browser.

**See and hear it: https://joshrabinowitz.github.io/Orchestron/**

[![The orchestra pit, with twelve players, a conductor, and the play bar](docs/screenshot.png)](https://joshrabinowitz.github.io/Orchestron/)

## What it does

Each player rearranges the melody by their own rule. The violin can't leave a long note alone, the cello always arrives a little late, and the oboe plays exactly what is written.

- **Players:** tap one to hear them alone.
- **Conductor:** tap to change the tempo.
- **Shape:** draw how intense the music gets. Higher is louder, faster, and fuller.
- **Style:** mix in jazz, swing, avant-garde, or musical traits from twelve world regions.
- **Zoom:** see the whole pit, one player, the bars going by, or a single note.
- **Programme:** switch between ten pieces, from Grieg to Beethoven.

## How it works

Everything is in one file: `index.html`. It needs no build step, libraries, or server, so you can also download it and open it in a browser.

The players follow musical rules plus personality, not a generative AI model. The sound is synthesized live with the Web Audio API, and the pit is drawn in SVG.

The melodies are lightly arranged openings. The rehearsal numbers and arguments on the page are made up, and the world styles are sketches, not the real traditions.

## Project notes

- Background and ideas: `CONTEXT1.md`
- Instructions for coding agents: `AGENTS.md`
