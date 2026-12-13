// Harness: run the tracker page's live script against settled Week-N tickets (results hidden) and
// compare live grades with how each leg settled. Usage: node scratch/live_harness.mjs scratch/live-tracker-mobile-test.html 13
import { readFile } from 'node:fs/promises';
import vm from 'node:vm';

const [htmlPath, weekArg] = process.argv.slice(2);
const WEEK = Number(weekArg || 13);
const html = await readFile(htmlPath, 'utf8');
const dataJson = html.match(/<script type="application\/json" id="live-data">([\s\S]*?)<\/script>/)[1];
const liveScript = html.match(/<script type="application\/json" id="live-data">[\s\S]*?<\/script>\s*<script>([\s\S]*?)<\/script>/)[1];
const base = JSON.parse(dataJson);

// Week-N events from ESPN, forced to state "in" so the page reads every box score.
const sb = await (await fetch(`https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard?seasontype=2&week=${WEEK}&dates=${base.season}`)).json();
const ABBR_FIX = { WAS: 'WSH', LVR: 'LV', JAC: 'JAX', LA: 'LAR' };
const norm = (a) => ABBR_FIX[String(a).toUpperCase()] || String(a).toUpperCase();
const events = sb.events.map((e) => {
  const c = e.competitions[0]; const s = (ha) => c.competitors.find((x) => x.homeAway === ha);
  return { id: e.id, week: WEEK, date: e.date, away: norm(s('away').team.abbreviation), home: norm(s('home').team.abbreviation),
    awayScore: 0, homeScore: 0, awayLines: [], homeLines: [], halftime: false, state: 'in', completed: false, detail: 'Q2', period: 2, clock: '5:00' };
});
const byTeams = (g) => { const m = String(g || '').match(/([A-Za-z]{2,4})\s*@\s*([A-Za-z]{2,4})/); if (!m) return null; const a = norm(m[1]), h = norm(m[2]);
  return events.find((e) => (e.away === a && e.home === h) || (e.away === h && e.home === a)); };

const wagers = JSON.parse(await readFile('data/official-picks/user-placed-wagers-2026.json', 'utf8'));
const rows = (Array.isArray(wagers) ? wagers : wagers.wagers || wagers.rows || Object.values(wagers)[0]).filter((w) => Number(w.week) === WEEK);
const expected = [];
const open = [];
for (const w of rows) {
  const t = JSON.parse(JSON.stringify(w));
  const graded = [];
  t.legs = (t.legs || []).map((l, i) => {
    const res = String(l.status || l.result || '').toUpperCase();
    const ev = byTeams(l.game);
    expected.push({ tid: t.ticket_number || t.id, i, sel: l.selection, market: l.market, res });
    graded.push({ eventId: ev ? ev.id : undefined, status: 'LIVE', now: '', locked: false });
    const c = { ...l }; delete c.status; delete c.result; delete c.grading_note; return c;
  });
  open.push({ t, graded });
}
const data = { ...base, week: WEEK, events, open, paper: [] };

// Fake DOM / runtime.
const els = {};
const el = (id) => (els[id] ||= { id, textContent: '', innerHTML: '', hidden: true, className: '', disabled: false, dataset: {}, addEventListener() {} });
els['live-data'] = { textContent: JSON.stringify(data) };
const store = new Map();
let reads = 0;
const fakeMcp = {
  async callTool(server, tool, input) {
    if (server !== 'Firecrawl' || tool !== 'firecrawl_scrape') throw Object.assign(new Error('bad'), { code: 'not_in_manifest' });
    reads++;
    const text = await (await fetch(input.url)).text();
    return { content: [{ type: 'text', text: JSON.stringify({ rawHtml: text, metadata: { statusCode: 200 } }) }], payload: { rawHtml: text, metadata: { statusCode: 200 } } };
  },
};
let done;
const finished = new Promise((r) => { done = r; });
const ctx = {
  console, JSON, Math, Date, Map, Set, Promise, Number, String, Object, Array, RegExp, Error, encodeURIComponent,
  setTimeout, clearTimeout, setInterval: () => 0,
  localStorage: { getItem: (k) => (store.has(k) ? store.get(k) : null), setItem: (k, v) => store.set(k, String(v)) },
  document: { getElementById: el, querySelectorAll: () => [], addEventListener() {}, visibilityState: 'visible' },
};
ctx.window = { claude: { use: async (n) => (n === 'mcp' ? fakeMcp : null) } };
vm.createContext(ctx);
vm.runInContext(liveScript, ctx);
// Wait until the status line shows a finished round.
const t0 = Date.now();
while (Date.now() - t0 < 170000) {
  await new Promise((r) => setTimeout(r, 1000));
  const s = el('live-status').textContent;
  if (/^Live ·|Showing the|No games|paused/.test(s)) break;
}
console.log('STATUS:', el('live-status').textContent, '| firecrawl-style reads:', reads);
// Pull regraded legs back out of the rendered HTML is awkward; instead re-run grading state from the vm data object.
const html2 = el('open-list').innerHTML;
console.log('rendered open-list chars:', html2.length);
// Compare: parse leg rows in render order is not stable; use the DATA object the script mutated.
const live = vm.runInContext('typeof DATA', ctx);
console.log('note: DATA is closure-scoped (', live, '); comparing via rendered rows');
const rowsHtml = [...html2.matchAll(/<div class="leg-item (\w+)">[\s\S]*?<div class="leg-name">([\s\S]*?)<\/div>/g)].map((m) => ({ cls: m[1], name: m[2].replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').trim() }));
const map = { hit: 'WON', burnt: 'LOST', push: 'PUSH', live: 'LIVE', pending: 'PENDING', check: 'CHECK' };
let agree = 0, disagree = 0, noexp = 0; const bad = [];
const pool = expected.slice();
for (const r of rowsHtml) {
  const k = pool.findIndex((e) => r.name.startsWith(String(e.sel || '').slice(0, 18)) || String(e.sel || '').startsWith(r.name.slice(0, 18)));
  if (k < 0) { noexp++; continue; }
  const e = pool.splice(k, 1)[0];
  const got = map[r.cls];
  if (!['WON', 'LOST', 'PUSH'].includes(e.res)) { noexp++; continue; }
  if (got === e.res) agree++; else { disagree++; bad.push(`${e.tid} | ${e.sel} | ${e.market} | settled ${e.res} | live ${got}`); }
}
console.log(`legs compared: agree ${agree}, disagree ${disagree}, not comparable ${noexp}`);
bad.slice(0, 40).forEach((b) => console.log('  DIFF', b));
