# AGENTS.md: Orrrchestra

Orrrchestra is a website: sixteen AI players, three singers, and a conductor perform classical
pieces. It is an art piece. Concept and decisions: `CONCEPT.md`

The site is live at https://joshrabinowitz.github.io/Orchestron/, and still being built.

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

## Designing before building

No design docs or written plans, but don't skip the thinking. Before building anything a visitor would notice, do a short
design step in the chat:

1. Look at how the page does it now, and what the change would touch.
2. Say back what you understood, in a sentence or two, and anything that conflicts with `CONCEPT.md`.
3. Offer two or three real ways to do it, as numbered options, the recommended one first. For looks or layout, show a
   sketch, mockup, or picture rather than describing it.
4. Wait for the user to pick. Then build, and record the decision in `CONCEPT.md`.

Skip it for fixes, wording, small adjustments, or when the user has already said exactly what they want or told you to choose.
For a big feature, use `superpowers:brainstorming` for the conversation, but leave out its design doc and the plan that follows.

## Building

- Isolate the work: `superpowers:using-git-worktrees`
- No test-driven development, even where a skill calls for it.
  Check changes by running the page and listening.
- Hit a bug or failing test: `superpowers:systematic-debugging`
- Before saying something works: `superpowers:verification-before-completion`
- Before merging: `superpowers:requesting-code-review`, kept light. This is a toy: look only for what a visitor would notice.
- Wrap up a branch: `superpowers:finishing-a-development-branch`

If the build shows the design is wrong, stop and rethink it with the user rather than quietly
diverging from it.

## Where things go

- Page, styles, and code: `index.html`
- Music, one file per piece: `songs/` (sources and licenses: `songs/README.md`)
- Recorded instruments: `sounds/` (source and license: `sounds/README.md`)
- Scripts that build those two folders, and the Chrome test launcher: `tools/`. Edit the scripts, not the
  generated `.js` files.
- Concept and the user's decisions: `CONCEPT.md`. Replace outdated decisions; don't
  keep a diary.
- What changed in each semantic version: `CHANGELOG.md` (see Versions)
- Why the Chrome rules exist, and how to clean up: `docs/chrome-testing.md`
- README image: `docs/screenshot.png` (retake it after a big visual change)

## Tech stack and commands

- Plain HTML, CSS, and JavaScript, with SVG and the Web Audio API. No
  dependencies, build step, linter, or automated tests.
- Run: `open index.html`. It must keep working from a folder, without a server,
  so load data with `<script>` tags, not `fetch`.
- Rebuild the music: `python3 tools/songs.py`, then raise `?v=` on the song scripts in
  `index.html`, or browsers may pair old songs with the new page and break
- Rebuild the recordings (Mac only): `python3 tools/sounds.py`. The files change
  slightly on every run because they contain timestamps.
- The scripts keep downloads in `tools/cache/`, which isn't in git. In a worktree, link the main folder's copy there first, and
  remove the link before committing.
- Deploy: push to `main`. GitHub Pages publishes it within a few minutes.
- Check changes at desktop and phone widths, and play at least one piece.

## Testing in Chrome without overloading this Mac

It has 4 cores and 8 GB, and one test Chrome can use more than a core and about 1.4 GB. Details: `docs/chrome-testing.md`

- Start test Chromes only with `node tools/chrome-test.mjs <page> <check.mjs>`. Never launch Chrome directly.
- At most two at once, counting other sessions and subagents. Run heavy checks (many builds of the music) one at a time.
- If it says BUSY, wait. Don't work around it.
- Add `--still` to any check that doesn't look at the drawing.
- Put several small checks in one script, and keep it under a minute.
- When giving work to a subagent, tell it these rules, and don't run your own checks while it runs its own.
- Never do anything that makes the Mac ask for local network access: no local web servers, no local network
  addresses, no looking for devices. Test the file itself, or the published page.
- Afterward, check for leftovers. Never use `pkill Chrome`: it closes the user's own windows.
- Don't open the page for the user more than once per round of changes: an open tab keeps animating.

## Versions

- Use [semantic versioning](https://semver.org/): MAJOR.MINOR.PATCH. The current
  version is `<small id="version">` in `index.html`, shown beside the name.
- Raise it once per publish. Most changes raise the third number (0.2.0 to 0.2.1),
  including ordinary new features, fixes, and changes to the look or sound.
- Raise the middle number only for a major change, and reset the third to 0. If unsure,
  it isn't major.
- The first number stays 0 until the user calls the piece finished.
- Keep `CHANGELOG.md`, with one section per semantic version, newest first.
  Add each change a visitor would see or hear under "Unreleased", in plain words, in the same commit as the
  change. When publishing, rename that heading to the new version and date.
- Commit and PR titles: put the version before the slug, like `Add chairs v0.1.0 (slug)`.

## Content rules

- Use only music and recordings we may publish, and credit them in the folder's
  README. `songs/moonlight.js` and `songs/air.js` must stay CC BY-SA 4.0.
- The code is MIT (`LICENSE`). Music, recordings, and fonts keep their own licenses, listed in `README.md`.
- Keep the VocalSet credit (CC BY 4.0) in the page footer, `sounds/README.md`, `sounds/baritone.js`, and `sounds/soprano.js`.
- Label made-up content as made up.
