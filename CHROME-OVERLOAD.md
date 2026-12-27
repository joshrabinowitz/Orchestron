# Leftover headless Chromes overloaded the VM (2026-12-26, 4 cores, 8 GB)

## What happened (times EST)
- Confirmed: at 23:32, 11 headless test Chromes from earlier testing were still running: one started 21:57, ten at 22:28. Not the normal Chrome windows.
- Confirmed: the ten came from test runs that launched five at once. The first five hit a script error, and Node exited without closing Chrome.
- Confirmed: another session started two more test Chromes at 23:37.
- Confirmed by the user: these Chromes overloaded the system, and we forced it to reboot (23:40). It did not crash or restart on its own.
- No low-memory or Chrome crash report was found.
- session: 90ed49fb-7e20-47fc-9048-4fb74edbe262 (diagnosis), a4f50f8a-d53a-4b70-b377-5ad6468a55dc (after reboot), 051ea6c4-f0e1-44f1-a6a2-b4bccf66e464 (launched the 11)

## Screenshot at 23:32
Looks like Activity Monitor's CPU tab; headers were cropped, so the column meanings are inferred.

| Process | Rows | % CPU each | CPU time each |
|---|---|---|---|
| kernel_task | 1 | 23.6 | 4:25:07 |
| WindowServer | 1 | 20.2 | 8:05:41 |
| Google Chrome Helper (Aperitif) | 6 | 18.5 to 21.0 | 1:10 to 25:01 |
| Google Chrome Helper (Aperitif Renderer) | 6 | 13.5 to 16.1 | 10:42 to 16:09 |

The 12 Chrome rows total about 208% CPU, roughly two of four cores. What "Aperitif" means is unknown (the helper ships inside Google's signed Chrome).

## Clean up now
1. List. Check that every line is a test browser and that no session is still testing:
   `pgrep -fl -- '--headless.*--user-data-dir=(/private)?/tmp/'`
2. Stop only those (never `pkill Chrome`, which hits normal windows):
   `pkill -f -- '--headless.*--user-data-dir=(/private)?/tmp/'`
3. Run the list command again. It should print nothing.

## Prevent it
- At most four headless Chromes at once, counting other sessions' (the user's limit). Count before starting each one, and
  don't start a new batch until the last one has exited. Give each its own port and `--user-data-dir`:
  `ps -axo command | grep '^/Applications/Google Chrome.*--headless' | grep -vc -- '--type='`
- Always close it, including on errors, timeouts, Ctrl-C, and `kill`. In Node:

  ```js
  process.on('exit', () => chrome.kill('SIGKILL'));
  for (const s of ['SIGINT', 'SIGTERM', 'SIGHUP']) process.on(s, () => process.exit(1));
  setTimeout(() => process.exit(1), 100000);
  ```

  Nothing can catch `kill -9`, so still check for leftovers.
- macOS has no `timeout` command; use `perl -e 'alarm N; exec @ARGV'`.
- At the end of testing, run the list command above.

Shell wrapper (`test.mjs` connects to port 9222 and does not launch Chrome itself):

```bash
#!/bin/bash
chrome="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
dir=$(mktemp -d /tmp/headless-chrome.XXXXXX) || exit 1
pid=
cleanup() { [ -n "$pid" ] && kill "$pid" 2>/dev/null; wait; pkill -f -- "--user-data-dir=$dir"; rm -rf "$dir"; }
trap cleanup EXIT
trap 'exit 1' INT TERM HUP
perl -e 'alarm 60; exec @ARGV' "$chrome" --headless=new --remote-debugging-port=9222 \
  --user-data-dir="$dir" about:blank >/dev/null 2>&1 &
pid=$!
node test.mjs
```
