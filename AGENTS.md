# AGENTS.md: Orrrchestra

Orrrchestra is an iPhone app. We design it first, then build it.

Current phase: design (update this line when the phase changes)

## Superpowers

This project uses [obra/superpowers](https://github.com/obra/superpowers).
If its skills aren't available in your session, stop and tell the user; don't
imitate them from memory. Load a skill before doing the work it covers.

Instructions from the user and this file take precedence over skills.

## Phase 1: Design

1. `superpowers:brainstorming`: work out what the app is and why, compare
   approaches, and write the design doc.
2. The user approves the design doc.
3. `superpowers:writing-plans`: turn the approved design into a plan.

No app code, Xcode project, or dependencies until the design doc is approved.
Throwaway spikes are fine if the user agrees to them; label them as throwaway.

## Phase 2: Build

- Isolate the work: `superpowers:using-git-worktrees`
- Execute the plan: `superpowers:subagent-driven-development` or
  `superpowers:executing-plans` (the user chooses)
- Write any feature or fix: `superpowers:test-driven-development`
- Hit a bug or failing test: `superpowers:systematic-debugging`
- Before saying something works: `superpowers:verification-before-completion`
- Before merging: `superpowers:requesting-code-review`
- Wrap up a branch: `superpowers:finishing-a-development-branch`

If the build shows the design is wrong, stop and revise the design doc with the
user rather than quietly diverging from it.

## Where things go

- Design docs: `docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md`
- Plans: `docs/superpowers/plans/YYYY-MM-DD-<topic>.md`

## Tech stack and commands

Not decided yet. Once the design is approved, record here: minimum iOS version,
UI framework, dependencies, and the exact build, test, and lint commands.
