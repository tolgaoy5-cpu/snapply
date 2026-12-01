// End-to-end check of Delete account (signed-in cloud user): fresh Chrome profile, cloud-mode test API, made-up CV.
// A signed-out user picks a CV in the first-run card, fills one application, and the second application
// asks them to sign in.   node scripts/e2e/guest_e2e.mjs
import {spawn, execFileSync} from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const CHROME = path.join(os.homedir(), '.snapply-e2e/chrome-mac-x64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing');
const PY = path.join(ROOT, 'backend/.venv/bin/python');
const API_PORT = 8795, WEB_PORT = 8897, CDP = 9362;
const sleep = ms => new Promise(r => setTimeout(r, ms));
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'snapply-del-'));
const data = path.join(tmp, 'data'), web = path.join(tmp, 'web'), prof = path.join(tmp, 'profile');
fs.mkdirSync(data); for (const d of ['a', 'b']) fs.mkdirSync(path.join(web, d), {recursive: true});
for (const d of ['a', 'b']) fs.copyFileSync(path.join(ROOT, '../Snapply Marketing/demo/apply.html'), path.join(web, d, 'apply.html'));
const cv = path.join(tmp, 'Sam-Taylor-CV.pdf');
execFileSync(PY, [path.join(ROOT, 'scripts/e2e/make_cv.py'), cv]);

const procs = [];
procs.push(spawn(PY, ['-m', 'uvicorn', 'server:app', '--host', '127.0.0.1', '--port', String(API_PORT), '--log-level', 'warning'], {
  cwd: path.join(ROOT, 'backend'), stdio: 'ignore',
  env: {...process.env, JOB_COPILOT_DATA_DIR: data, SNAPPLY_MODE: 'cloud', SNAPPLY_SECRET: 'e2e-'.repeat(10), GOOGLE_CLIENT_ID: 'e2e.apps.googleusercontent.com', OPENAI_API_KEY: '', ANTHROPIC_API_KEY: ''}}));
procs.push(spawn('python3', ['-m', 'http.server', String(WEB_PORT), '--bind', '127.0.0.1'], {cwd: web, stdio: 'ignore'}));
const done = async code => {procs.forEach(p => p.kill()); await sleep(1500); try {fs.rmSync(tmp, {recursive: true, force: true})} catch {} process.exit(code)};
for (let i = 0; i < 60; i++) {try {if ((await fetch(`http://127.0.0.1:${API_PORT}/health`)).ok) break} catch {} await sleep(500)}

procs.push(spawn(CHROME, [`--remote-debugging-port=${CDP}`, `--user-data-dir=${prof}`, `--load-extension=${path.join(ROOT, 'extension')}`,
  `--disable-extensions-except=${path.join(ROOT, 'extension')}`, '--no-first-run', '--no-default-browser-check', '--window-size=1400,900', 'about:blank'], {stdio: 'ignore'}));
const targets = async () => (await fetch(`http://127.0.0.1:${CDP}/json/list`)).json();
for (let i = 0; i < 60; i++) {try {await targets(); break} catch {await sleep(500)}}
const connect = async url => {const ws = new WebSocket(url); await new Promise(r => ws.onopen = r); let id = 0; const pend = new Map();
  ws.onmessage = e => {const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) {pend.get(m.id)(m); pend.delete(m.id)}};
  const send = (method, params = {}) => new Promise(r => {const i = ++id; pend.set(i, r); ws.send(JSON.stringify({id: i, method, params}))});
  const ev = async expr => (await send('Runtime.evaluate', {expression: expr, awaitPromise: true, returnByValue: true})).result?.result?.value;
  return {send, ev, ws}};

let sw; for (let i = 0; i < 40 && !sw; i++) {sw = (await targets()).find(t => t.type === 'service_worker' && t.url.includes('background')); if (!sw) await sleep(500)}
const swc = await connect(sw.webSocketDebuggerUrl);
await swc.ev(`chrome.storage.local.set({apiBase:'http://127.0.0.1:${API_PORT}'}).then(()=>1)`);
const pageT = (await targets()).find(t => t.type === 'page' && !t.url.startsWith('chrome-extension'));
const page = await connect(pageT.webSocketDebuggerUrl);
const failures = [];
const check = (ok, msg) => {console.log((ok ? 'ok   ' : 'FAIL ') + msg); if (!ok) failures.push(msg)};

async function openPanel(url) {
  await page.send('Page.navigate', {url}); await sleep(3500);
  const t = (await targets()).find(t => t.type === 'iframe' && t.url.includes('popup.html'));
  return t && connect(t.webSocketDebuggerUrl);
}
// A signed-in account (session minted with the test secret), then Delete account clicked twice in the panel.
const token = execFileSync(PY, ['-c', `import sys,os;sys.path.insert(0,'backend');import accounts;t,_=accounts.sign_in({'sub':'g-del','email':'del@example.com','name':'Del Test'});print(t)`],
  {cwd: ROOT, env: {...process.env, JOB_COPILOT_DATA_DIR: data, SNAPPLY_MODE: 'cloud', SNAPPLY_SECRET: 'e2e-'.repeat(10)}}).toString().trim();
let panel = await openPanel(`http://127.0.0.1:${WEB_PORT}/a/apply.html`);
await panel.ev(`chrome.storage.local.set({apiBase:'http://127.0.0.1:${API_PORT}',snapplySession:${JSON.stringify(token)}}).then(()=>1)`);
panel = await openPanel(`http://127.0.0.1:${WEB_PORT}/a/apply.html`); await sleep(2500);
const info = await panel.ev(`(()=>{const b=[...document.querySelectorAll('#account button')].find(x=>/Delete account/.test(x.textContent));if(!b)return 'NO BUTTON';const r=b.getBoundingClientRect();return JSON.stringify({disabled:b.disabled,w:r.width,h:r.height,opacity:getComputedStyle(b).opacity,pe:getComputedStyle(b).pointerEvents,text:document.getElementById('account').innerText.slice(0,300)})})()`);
console.log('button:', info);
check(info !== 'NO BUTTON' && !JSON.parse(info).disabled, 'Delete account button is present and enabled');
await panel.ev(`(()=>{const b=[...document.querySelectorAll('#account button')].find(x=>/Delete account/.test(x.textContent));b.click();return b.textContent})()`).then(t => console.log('after 1st click:', t));
await sleep(500);
await panel.ev(`(()=>{const b=[...document.querySelectorAll('#account button')].find(x=>/Yes, delete my account/.test(x.textContent));b&&b.click();return !!b})()`);
await sleep(3000);
console.log('account card now:', (await panel.ev(`document.getElementById('account').innerText`)).slice(0, 200));
const gone = !fs.readdirSync(path.join(data, 'users')).some(d => fs.existsSync(path.join(data, 'users', d, 'account.json')) && /del@example.com/.test(fs.readFileSync(path.join(data, 'users', d, 'account.json'), 'utf8')));
check(gone, 'account deleted on the server');
check(/have been deleted/.test(await panel.ev(`document.getElementById('account').innerText`)), 'the panel confirms the deletion');
await done(failures.length ? 1 : 0);
