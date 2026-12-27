/* Runs one check of the page in headless Chrome, and always closes it. Why: docs/chrome-testing.md
   node tools/chrome-test.mjs <index.html or URL> <check.mjs> [--still]
   The check exports: default async ({ev, send, sleep, errs}) => {...}; ev runs JavaScript in the page.
   --still: don't animate the page. Use it for any check that doesn't look at the drawing. */
import {spawn, execSync} from 'child_process';
import {mkdtempSync, mkdirSync, rmSync, readFileSync, writeFileSync, existsSync} from 'fs';
import {resolve} from 'path';
import {pathToFileURL} from 'url';
import {cpus, loadavg} from 'os';

const MOST = 2, SECONDS = 90, SLOTS = '/tmp/orrrchestra-chrome';
const [page, check] = process.argv.slice(2), sleep = ms => new Promise(r => setTimeout(r, ms));
const running = () => execSync('ps -axo command').toString().split('\n').filter(l => /Google Chrome.*--headless/.test(l) && l.startsWith('/') && !l.includes('--type=')).length;

/* take a slot, or wait up to a minute for one; every session on this Mac shares them */
if (/^https?:\/\/(localhost|127\.|10\.|192\.168\.|172\.(1[6-9]|2\d|3[01])\.|\[|[^/]*\.local\b)/i.test(page)) { console.log('REFUSED: no local network addresses. Open the file, or the published page.'); process.exit(2) }
let slot;
const take = () => {
  if (running() >= MOST || loadavg()[0] > cpus().length * 2) return;
  for (let i = 0; i < MOST; i++) {
    const d = `${SLOTS}/${i}`;
    try { mkdirSync(SLOTS, {recursive: true}); mkdirSync(d); writeFileSync(d + '/pid', '' + process.pid); return i } catch {}
    try { process.kill(+readFileSync(d + '/pid'), 0) } catch (e) { if (e.code == 'ESRCH') rmSync(d, {recursive: true, force: true}) }
  }
};
for (let i = 0; i < 30 && (slot = take()) == null; i++) await sleep(2000);
if (slot == null) { console.log('BUSY: too many test Chromes, or the Mac is overloaded. Not starting another.'); process.exit(2) }

const dir = mkdtempSync('/tmp/headless-chrome.');
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', '--remote-debugging-port=0', '--user-data-dir=' + dir,
  '--no-first-run', '--mute-audio', '--disable-background-networking', '--disable-component-update',
  '--disable-features=MediaRouter,DialMediaRouteProvider,GlobalMediaControls,WebRtcHideLocalIpsWithMdns', /* never look for devices on the local network */
  '--autoplay-policy=no-user-gesture-required', '--window-size=1300,1000', 'about:blank'], {stdio: 'ignore'});
const gone = new Promise(r => chrome.on('exit', r));
process.on('exit', () => { chrome.kill('SIGKILL'); rmSync(`${SLOTS}/${slot}`, {recursive: true, force: true}); try { rmSync(dir, {recursive: true, force: true, maxRetries: 5}) } catch {} });
for (const s of ['SIGINT', 'SIGTERM', 'SIGHUP']) process.on(s, () => process.exit(1));
setTimeout(() => { console.log(`STOPPED after ${SECONDS} seconds`); process.exit(1) }, SECONDS * 1000);

let code = 0;
try {
  for (let i = 0; i < 80 && !existsSync(dir + '/DevToolsActivePort'); i++) await sleep(250);
  const port = readFileSync(dir + '/DevToolsActivePort', 'utf8').split('\n')[0];
  const tab = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(x => x.type == 'page');
  const ws = new WebSocket(tab.webSocketDebuggerUrl), wait = {}, errs = []; let id = 0;
  await new Promise(r => ws.onopen = r);
  ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id) wait[d.id]?.(d); else if (d.method == 'Runtime.exceptionThrown') errs.push(d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text) };
  const send = (method, params = {}) => new Promise(r => { wait[++id] = r; ws.send(JSON.stringify({id, method, params})) });
  const ev = async expression => { const {result: r} = await send('Runtime.evaluate', {expression, awaitPromise: true, returnByValue: true}); if (r.exceptionDetails) throw Error(r.exceptionDetails.exception?.description); return r.result.value };
  await send('Runtime.enable'); await send('Page.enable');
  if (process.argv.includes('--still')) await send('Page.addScriptToEvaluateOnNewDocument', {source: 'window.requestAnimationFrame=()=>0'});
  await send('Page.navigate', {url: /^https?:/.test(page) ? page : pathToFileURL(resolve(page)).href});
  for (let i = 0; i < 80 && !await ev('document.readyState=="complete"'); i++) await sleep(250);
  await (await import(pathToFileURL(resolve(check)))).default({ev, send, sleep, errs, writeFileSync});
  console.log('page errors:', errs.length, ...errs); if (errs.length) code = 1;
} catch (e) { console.log('FAILED', e); code = 1 }
chrome.kill(); await Promise.race([gone, sleep(4000)]);
rmSync(dir, {recursive: true, force: true, maxRetries: 5}); process.exit(code);
