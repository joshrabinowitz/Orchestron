# AGENTS.md: Orrrchestra

Orrrchestra is a website: sixteen AI players, two singers, and a conductor perform classical
pieces. It is an art piece. Concept and decisions: `CONCEPT.md`

Current phase: build. The site is live at https://joshrabinowitz.github.io/Orchestron/
(update this line when the phase changes)

## Superpowers

This project uses [obra/superpowers](https://github.com/obra/superpowers).
If its skills aren't available in your session, stop and tell the user; don't
imitate them from memory. Load a skill before doing the work it covers.

Instructions from the user and this file take precedence over skills.

## Asking the user

- When there is a choice to make, offer numbered options, so the user can answer with just "2".
- For several questions at once, number the questions and put a lettered sublist (a, b, c) under each, so they
  can answer "1b, 2a". The sublist can hold the options, or the parts of a bigger question.
- Put the recommended option first and say why in a few words. Two to four options is usually enough.
- Don't ask about small things with an obvious answer: pick one and say so.

## Designing a major feature

1. `superpowers:brainstorming`: work out what the feature is and why,
   compare approaches, and write the design doc.
2. The user approves the design doc.
3. `superpowers:writing-plans`: turn the approved design into a plan.

No feature code or dependencies until the design doc is approved.
Throwaway spikes are fine if the user agrees to them; label them as throwaway.

## Building

- Isolate the work: `superpowers:using-git-worktrees`
- Execute the plan: `superpowers:subagent-driven-development` or
  `superpowers:executing-plans` (the user chooses)
- No test-driven development, even where a skill or plan template calls for it.
  Check changes by running the page and listening.
- Hit a bug or failing test: `superpowers:systematic-debugging`
- Before saying something works: `superpowers:verification-before-completion`
- Before merging: `superpowers:requesting-code-review`
- Wrap up a branch: `superpowers:finishing-a-development-branch`

If the build shows the design is wrong, stop and revise the design doc with the
user rather than quietly diverging from it.

## Where things go

- Page, styles, and code: `index.html`
- Music, one file per piece: `songs/` (sources and licenses: `songs/README.md`)
- Recorded instruments: `sounds/` (source and license: `sounds/README.md`)
- Scripts that build those two folders: `tools/`. Edit the scripts, not the
  generated `.js` files.
- Concept and the user's decisions: `CONCEPT.md`. Replace outdated decisions; don't
  keep a diary.
- What changed in each semantic version: `CHANGELOG.md` (see Versions)
- README image: `docs/screenshot.png` (retake it after a big visual change)
- Design docs: `docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md`
- Plans: `docs/superpowers/plans/YYYY-MM-DD-<topic>.md`

## Tech stack and commands

- Plain HTML, CSS, and JavaScript, with SVG and the Web Audio API. No
  dependencies, build step, linter, or automated tests.
- Run: `open index.html`. It must keep working from a folder, without a server,
  so load data with `<script>` tags, not `fetch`.
- Rebuild the music: `python3 tools/songs.py`, then raise `?v=` on the song scripts in
  `index.html`, or browsers may pair old songs with the new page and break
- Rebuild the recordings (Mac only): `python3 tools/sounds.py`. The files change
  slightly on every run because they contain timestamps.
- Deploy: push to `main`. GitHub Pages publishes it within a few minutes.
- Check changes at desktop and phone widths, and play at least one piece.
- Run at most four headless Chromes at once, always close them, and check for leftovers before starting more. How, and why:
  `CHROME-OVERLOAD.md`

## Versions

- Use [semantic versioning](https://semver.org/): MAJOR.MINOR.PATCH. The current
  version is `<small id="version">` in `index.html`, shown beside the name.
- Raise it once per publish. Most changes raise the third number (0.2.0 to 0.2.1),
  including ordinary new features, fixes, and changes to the look or sound.
- Raise the middle number only for a major change, and reset the third to 0. If unsure,
  it isn't major.
- The first number stays 0 until the user calls the piece finished.
- Keep a `CHANGELOG.md` (create it if it's missing), with one section per semantic version, newest first.
  Add each change a visitor would see or hear under "Unreleased", in plain words, in the same commit as the
  change. When publishing, rename that heading to the new version and date.
- Commit and PR titles: put the version before the slug, like `Add chairs v0.1.0 (slug)`.

## Content rules

- Use only music and recordings we may publish, and credit them in the folder's
  README. `songs/moonlight.js` and `songs/air.js` must stay CC BY-SA 4.0.
- Keep the VocalSet credit (CC BY 4.0) in the page footer, `sounds/README.md`, and both voice files.
- Label made-up content as made up.
