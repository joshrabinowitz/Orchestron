# Testing in Chrome without overloading the Mac

The rules are in `AGENTS.md`. This is why they exist, and how to clean up. The Mac is a virtual machine with 4 cores and 8 GB.

## What went wrong

- **Leftovers (2026-12-26):** a script failed before closing its Chrome. Eleven piled up, and the user had to force a reboot.
- **Too many at once (2026-12-27):** nothing was left over, but a session and its subagent ran two or three heavy checks
  together. Load reached 20 on 4 cores.

## What one test Chrome costs

Measured 2026-12-27. 100% CPU is one core; memory counts shared parts more than once.

| Doing | CPU | Memory |
|---|---|---|
| Page open, not playing | 56% | 1.3 GB |
| Playing | 78% | 1.4 GB |
| Animation off (`--still`) | 32% | 1.4 GB |
| Building music nonstop | 117% | 1.5 GB |

The page animates all the time, so even an idle one costs about half a core.

## The launcher

`node tools/chrome-test.mjs <index.html or published URL> <check.mjs> [--still]`

It starts at most two Chromes at once, counting other sessions', and waits when the Mac is busy. It closes its own on errors,
Ctrl-C, and after 90 seconds. It refuses local network addresses. Nothing can catch `kill -9`, so still check for leftovers.

## Finding and closing leftovers

1. List them, and check that no session is still testing: `pgrep -fl -- '--headless.*--user-data-dir=(/private)?/tmp/'`
2. Close only those: `pkill -f -- '--headless.*--user-data-dir=(/private)?/tmp/'`
3. List again. It should print nothing.
