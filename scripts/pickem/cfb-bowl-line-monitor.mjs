#!/usr/bin/env node
/**
 * CFB Bowl Mania line monitor (free, read-only): ESPN public scoreboard API (DraftKings open + current lines).
 *
 *   node scripts/pickem/cfb-bowl-line-monitor.mjs [--base <ESPN pick-page JSON>] [--card <current card json>] [--field 27]
 *        [--force "37:Baylor,15:Louisiana"] [--pts "45:44,46:4,47:24"] [--no-card]
 *
 * Each run: snapshot all FBS bowl/CFP lines → data/pickem/odds/monitor/espn-api-<YYYYMMDD-HHMM>pt.json; map to the
 * Bowl Mania games (team names from --base); merge current ML into a pick-page-format file (public % kept from --base)
 * → data/pickem/odds/monitor/card-input-latest.json; re-run cfb-bowl-card.mjs on it (tag "monitor") and diff against
 * --card. Alerts (since previous snapshot / since open): favorite flip, no-vig move ≥ 4 pp (prev) or ≥ 8 pp (open),
 * spread move ≥ 1.5, and PIVOT when a current card pick drops below 50% or the re-run card changes a pick / moves its
 * points by ≥ 3. Writes reports/cfb-bowls/line-monitor-latest.md and appends data/pickem/odds/monitor/alerts.jsonl.
 * CFP rows (fix 2026-12-25): quarterfinal/semifinal/final lines and results are matched by bowl name, and title odds come from
 * ESPN's free futures feed (DraftKings) -> data/pickem/odds/monitor/title-odds-latest.json. Public % comes from the latest
 * rip-field capture when there is one. Defaults: --card = newest cfb-bowl-mania-2026-card-s*.json; --force (flips) and --pts
 * (last three CFP games) are read from that card. A points PIVOT also needs the pick's win % to have moved >= 3 pp since the card.
 * No submissions, no paid calls, no ledger/Supabase writes, no git. Ends with the CFB bets lane NWS weather step (--no-weather to skip).
 */
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const argv = process.argv.slice(2);
const arg = (k, d) => { const i = argv.indexOf(`--${k}`); return i >= 0 && argv[i + 1] != null && !argv[i + 1].startsWith('--') ? argv[i + 1] : d; };
const has = (k) => argv.includes(`--${k}`);
const basePath = arg('base', 'data/pickem/odds/cfb-bowl-mania-2026-espn-ml-public-20261210-0020pt.json');
const newestCard = () => fs.readdirSync('data/pickem').filter(f => /^cfb-bowl-mania-2026-card-s\w+\.json$/.test(f))
  .map(f => `data/pickem/${f}`).sort((x, y) => fs.statSync(y).mtimeMs - fs.statSync(x).mtimeMs)[0];
const cardPath = arg('card', newestCard());
const cardPicks = cardPath && fs.existsSync(cardPath) ? JSON.parse(fs.readFileSync(cardPath, 'utf8')).picks : [];
const field = arg('field', '33');
const openPicks = cardPicks.filter(c => new Date(c.lock_pt) > new Date());
const force = arg('force', openPicks.filter(c => c.flip).map(c => `${c.n}:${c.pick}`).join(','));
const pts = arg('pts', openPicks.filter(c => [45, 46, 47].includes(c.n)).map(c => `${c.n}:${c.pts}`).join(','));
const DIR = 'data/pickem/odds/monitor';
const URL = 'https://site.api.espn.com/apis/site/v2/sports/football/college-football/scoreboard?seasontype=3&week=1&groups=80&limit=200';

const now = new Date();
const pt = new Date(now.toLocaleString('en-US', { timeZone: 'America/Los_Angeles' }));
const p2 = (x) => String(x).padStart(2, '0');
const stamp = `${pt.getFullYear()}${p2(pt.getMonth() + 1)}${p2(pt.getDate())}-${p2(pt.getHours())}${p2(pt.getMinutes())}pt`;
const ptIso = `${pt.getFullYear()}-${p2(pt.getMonth() + 1)}-${p2(pt.getDate())}T${p2(pt.getHours())}:${p2(pt.getMinutes())}`;

const ip = (a) => { const x = Number(String(a ?? '').replace('EVEN', '+100')); if (!Number.isFinite(x) || x === 0) return null; return x < 0 ? -x / (-x + 100) : 100 / (x + 100); };
const novig = (h, a) => { const ph = ip(h), pa = ip(a); return ph == null || pa == null ? null : ph / (ph + pa); };
const norm = (s) => String(s || '').toLowerCase().replace(/&/g, 'and').replace(/[^a-z0-9]/g, '');
const r3 = (x) => (x == null ? null : Math.round(x * 1000) / 1000);

const res = await fetch(URL, { headers: { 'user-agent': 'Mozilla/5.0', accept: 'application/json' } });
if (!res.ok) { console.error(`[monitor] ESPN API HTTP ${res.status}`); process.exit(1); }
const api = await res.json();
const events = (api.events || []).map(e => {
  const c = e.competitions[0]; const o = (c.odds || [])[0] || {};
  const side = (ha) => { const t = c.competitors.find(x => x.homeAway === ha).team;
    return { name: t.location, display: t.displayName, short: t.shortDisplayName, abbr: t.abbreviation, keys: [t.location, t.displayName, t.shortDisplayName, t.name].map(norm) }; };
  const ml = o.moneyline || {}, sp = o.pointSpread || {}, tot = o.total || {};
  return { espn_id: e.id, date: e.date, bowl: (c.notes || [])[0]?.headline || e.name, provider: o.provider?.name || null, details: o.details || null,
    done: !!e.status?.type?.completed, winner: e.status?.type?.completed ? (c.competitors.find(x => x.winner)?.homeAway ?? null) : null,
    home: side('home'), away: side('away'),
    ml: { home: { open: ml.home?.open?.odds ?? null, cur: ml.home?.close?.odds ?? null }, away: { open: ml.away?.open?.odds ?? null, cur: ml.away?.close?.odds ?? null } },
    spread_home: { open: sp.home?.open?.line ?? null, cur: sp.home?.close?.line ?? null },
    total: { open: tot.over?.open?.line ?? o.overUnder ?? null, cur: tot.over?.close?.line ?? o.overUnder ?? null } };
});
fs.mkdirSync(DIR, { recursive: true });
const prevFile = fs.readdirSync(DIR).filter(f => /^espn-api-\d{8}-\d{4}pt\.json$/.test(f)).sort().pop();
const prev = prevFile ? JSON.parse(fs.readFileSync(path.join(DIR, prevFile), 'utf8')) : null;
const snapFile = path.join(DIR, `espn-api-${stamp}.json`);
fs.writeFileSync(snapFile, JSON.stringify({ source: URL, captured_pt: ptIso, n_events: events.length, events }, null, 1));

// Map Bowl Mania games (pick-page names) to API events.
const base = JSON.parse(fs.readFileSync(basePath, 'utf8'));
const findEv = (t1, t2) => events.find(ev => { const k = [...ev.home.keys, ...ev.away.keys]; return k.includes(norm(t1)) && k.includes(norm(t2)); });
// CFP rows whose teams were unknown on the pick page: match by bowl name; side1 = the teams that can fill team1.
const CFP = { 33: ['Fiesta Bowl', ['Texas Tech', 'Miami']], 38: ['Cotton Bowl', ['Iowa', 'Tennessee']], 39: ['Peach Bowl', ['Indiana', 'BYU']], 40: ['Rose Bowl', ['Boise State', 'Texas']],
  45: ['Orange Bowl', ['Boise State', 'Texas', 'Wake Forest']], 46: ['Sugar Bowl', ['Iowa', 'Tennessee', 'Notre Dame']],
  47: ['National Championship', ['Iowa', 'Tennessee', 'Notre Dame', 'Texas Tech', 'Miami', 'Utah']] };
const cfpEvent = (n) => { const [bowl, side1] = CFP[n]; const ev = events.find(e => e.bowl.includes(bowl) && /Playoff/i.test(e.bowl)); if (!ev) return null;
  const h = side1.includes(ev.home.name), a = side1.includes(ev.away.name); return h === a ? null : { ev, t1home: h, name1: h ? ev.home.name : ev.away.name }; };
// Public % (confidence format) from the latest rip-field capture, by game number.
const ripPath = 'data/pickem/rip-field/latest.json';
const rip = fs.existsSync(ripPath) ? JSON.parse(fs.readFileSync(ripPath, 'utf8')) : null;
const pubFor = (n, team1) => { const x = rip?.games?.find(q => q.n === n); if (!x) return null; const w1 = (s) => norm(String(s).split(' ')[0]);
  const i = x.sides.findIndex(q => (n >= 45 ? w1(q.name) === w1(team1) : norm(q.name) === norm(team1))); return i < 0 ? null : [x.sides[i].public_pct, x.sides[1 - i].public_pct]; };
const alerts = []; const rows = [];
const merged = { ...base, source: `${base.source} + ML from ESPN public API (DraftKings) ${ptIso} PT`, captured_pt: `${ptIso}-08:00`, note: 'public % from base pick-page read; ML/no-vig from ESPN API where matched', games: [] };
for (const g0 of base.games) {
  const cfp = CFP[g0.n] ? cfpEvent(g0.n) : null;
  const g = cfp && g0.n < 45 ? { ...g0, team1: cfp.name1 } : g0;
  const ev = cfp ? cfp.ev : g.ml1 != null ? findEv(g.team1, g.team2) : null;
  const out = { ...g };
  const pub = pubFor(g.n, g.team1); if (pub) [out.pub1, out.pub2] = pub;
  if (ev) {
    const t1home = cfp ? cfp.t1home : ev.home.keys.includes(norm(g.team1));
    if (ev.winner) out.winner = (ev.winner === 'home') === t1home ? 1 : 2;
    const ml1 = t1home ? ev.ml.home.cur : ev.ml.away.cur, ml2 = t1home ? ev.ml.away.cur : ev.ml.home.cur;
    const o1 = t1home ? ev.ml.home.open : ev.ml.away.open, o2 = t1home ? ev.ml.away.open : ev.ml.home.open;
    if (ml1 && ml2) { const p1 = novig(ml1, ml2); Object.assign(out, { ml1, ml2, novig_p1: r3(p1), novig_p2: r3(1 - p1) }); }
    const pNow = novig(ml1, ml2), pOpen = novig(o1, o2), pBase = g.novig_p1;
    const pe = prev?.events?.find(x => x.espn_id === ev.espn_id);
    const pPrev = pe ? (t1home ? novig(pe.ml.home.cur, pe.ml.away.cur) : novig(pe.ml.away.cur, pe.ml.home.cur)) : null;
    const sNow = ev.spread_home.cur != null ? Number(ev.spread_home.cur) : null, sPrev = pe?.spread_home?.cur != null ? Number(pe.spread_home.cur) : null;
    const row = { n: g.n, bowl: g.bowl, team1: g.team1, team2: g.team2, lock: `${g.date} ${g.lock_pt}`, ml_open: [o1, o2], ml_now: [ml1, ml2],
      p1_open: r3(pOpen), p1_prev: r3(pPrev), p1_now: r3(pNow), p1_pickpage: pBase, spread_home_now: sNow, spread_home_prev: sPrev, total_now: ev.total.cur, home: ev.home.name };
    rows.push(row);
    const fav = (p) => (p == null ? null : p >= 0.5 ? g.team1 : g.team2);
    const A = (type, msg) => alerts.push({ ts: ptIso, n: g.n, bowl: g.bowl, type, msg });
    if (pPrev != null && pNow != null && fav(pPrev) !== fav(pNow)) A('FAV_FLIP_PREV', `${fav(pPrev)} -> ${fav(pNow)} since last run (${r3(pPrev)} -> ${r3(pNow)} ${g.team1})`);
    if (pOpen != null && pNow != null && fav(pOpen) !== fav(pNow)) A('FAV_FLIP_OPEN', `opened ${fav(pOpen)}, now ${fav(pNow)} (${g.team1} ${r3(pOpen)} -> ${r3(pNow)})`);
    if (pPrev != null && pNow != null && Math.abs(pNow - pPrev) >= 0.04) A('MOVE_PREV', `${g.team1} ${r3(pPrev)} -> ${r3(pNow)} since last run`);
    if (pOpen != null && pNow != null && Math.abs(pNow - pOpen) >= 0.08) A('MOVE_OPEN', `${g.team1} ${r3(pOpen)} -> ${r3(pNow)} since open`);
    if (sPrev != null && sNow != null && Math.abs(sNow - sPrev) >= 1.5) A('SPREAD_PREV', `${ev.home.name} ${sPrev} -> ${sNow} since last run`);
  } else if (g.ml1 != null && new Date(`${/1\/\d/.test(g.date.split(' ')[1]) && !/^1[0-2]\//.test(g.date.split(' ')[1]) ? 2027 : 2026}-${g.date.split(' ')[1].split('/').map(x => x.padStart(2, '0')).join('-')}T${g.lock_pt}:00-08:00`) > now) alerts.push({ ts: ptIso, n: g.n, bowl: g.bowl, type: 'UNMATCHED', msg: `${g.team1} vs ${g.team2} not in API (kept pick-page ML)` });
  merged.games.push(out);
}
const mergedPath = path.join(DIR, 'card-input-latest.json');
fs.writeFileSync(mergedPath, JSON.stringify(merged, null, 1));

// Title odds: ESPN futures feed (DraftKings). On any failure keep the last saved file and say so.
const titlePath = path.join(DIR, 'title-odds-latest.json');
const TEAM_ID = { 61: 'GA', 87: 'ND', 251: 'TEX', 2390: 'MIA', 154: 'WAKE', 254: 'UTAH', 2633: 'TEN', 84: 'IND', 2294: 'IOWA', 2641: 'TTU', 252: 'BYU', 68: 'BOIS' };
const FUT_URL = 'https://sports.core.api.espn.com/v2/sports/football/leagues/college-football/seasons/2026/futures?limit=50';
let titleNote = '';
try {
  const r = await fetch(FUT_URL, { headers: { accept: 'application/json' }, signal: AbortSignal.timeout(20000) }); if (!r.ok) throw new Error(`HTTP ${r.status}`);
  const f = (await r.json()).items?.find(i => /national championship winner/i.test(i.displayName || ''))?.futures?.[0];
  const odds = {}; for (const b of f?.books || []) { const k = TEAM_ID[b.team?.$ref?.match(/teams\/(\d+)/)?.[1]]; if (k && ip(b.value)) odds[k] = b.value; }
  if (!Object.keys(odds).length) throw new Error('no teams in the feed');
  fs.writeFileSync(titlePath, JSON.stringify({ source: `ESPN futures feed (${f.provider?.name || '?'})`, url: FUT_URL, published_utc: now.toISOString(), read_pt: ptIso, odds }, null, 1));
  titleNote = `${f.provider?.name || '?'} via ESPN, ${ptIso} PT`;
} catch (e) { titleNote = `FEED FAILED (${e.message}); using ${fs.existsSync(titlePath) ? `saved odds from ${JSON.parse(fs.readFileSync(titlePath, 'utf8')).read_pt} PT` : 'the 12/7 file'}`;
  alerts.push({ ts: ptIso, n: 47, bowl: 'CFP NC', type: 'TITLE_ODDS', msg: titleNote }); }

// Re-run the card on current lines and diff against the current card.
const pivots = [];
if (!has('no-card')) {
  // Lock picks whose game has started at the card-of-record's pick/points, so the re-run only moves open games. Fix 2026-12-15.
  const lockedArgs = [];
  if (fs.existsSync(cardPath)) {
    const lk = Object.fromEntries(JSON.parse(fs.readFileSync(cardPath, 'utf8')).picks.filter(c => new Date(c.lock_pt) <= now).map(c => [String(c.n), { team: c.pick, confidence: c.pts }]));
    const lp = path.join(DIR, 'locked-latest.json'); fs.writeFileSync(lp, JSON.stringify(lk, null, 1)); lockedArgs.push('--locked', lp);
  }
  execFileSync(process.execPath, ['scripts/pickem/cfb-bowl-card.mjs', '--espn', mergedPath, '--captured', `${ptIso} (ESPN API DK)`, '--field', field, '--force', force, '--pts', pts, '--tag', 'monitor', ...(fs.existsSync(titlePath) ? ['--futures', titlePath] : []), ...lockedArgs].filter((x, i, a) => !(x === '' || ((x === '--force' || x === '--pts') && a[i + 1] === ''))), { stdio: 'pipe' });
  if (fs.existsSync(cardPath)) {
    const cur = JSON.parse(fs.readFileSync(cardPath, 'utf8')).picks, nxt = JSON.parse(fs.readFileSync('data/pickem/cfb-bowl-mania-2026-card-monitor.json', 'utf8')).picks;
    const lockedNow = (iso) => new Date(iso) <= now;
    for (const c of cur) { const m = nxt.find(x => x.n === c.n); if (!m || lockedNow(c.lock_pt)) continue;
      const r = rows.find(x => x.n === c.n); const pPick = r && r.p1_now != null ? (c.pick === r.team1 ? r.p1_now : 1 - r.p1_now) : null;
      if (pPick != null && pPick < 0.5 && !c.flip) pivots.push({ n: c.n, bowl: c.bowl, why: `card pick ${c.pick} now ${r3(pPick)} (below 50%)` });
      if (m.pick !== c.pick) pivots.push({ n: c.n, bowl: c.bowl, why: `re-run card picks ${m.pick} instead of ${c.pick}` });
      else if (Math.abs(m.pts - c.pts) >= 3 && Math.abs(m.p - c.p) >= 0.03) pivots.push({ n: c.n, bowl: c.bowl, why: `${c.pick} win % ${Math.round(100 * c.p)} -> ${Math.round(100 * m.p)} since the card; points ${c.pts} -> ${m.pts}` }); }
    for (const p of pivots) alerts.push({ ts: ptIso, n: p.n, bowl: p.bowl, type: 'PIVOT', msg: p.why });
  }
}
fs.appendFileSync(path.join(DIR, 'alerts.jsonl'), alerts.map(a => JSON.stringify(a)).join('\n') + (alerts.length ? '\n' : ''));

const pc = (x) => (x == null ? '—' : `${Math.round(x * 100)}%`);
const L = [`# Bowl Mania line monitor — ${ptIso} PT`, '', `Source: ESPN public scoreboard API (provider: ${events.find(e => e.provider)?.provider || '?'}), ${events.length} FBS postseason events. Previous snapshot: ${prevFile || 'none'}. Title odds: ${titleNote}. Card compared: ${cardPath}. Proposal data only; nothing submitted.`, ''];
L.push(`## Pivots (${pivots.length})`, ...(pivots.length ? pivots.map(p => `- #${p.n} ${p.bowl}: ${p.why}`) : ['- none']), '');
const other = alerts.filter(a => a.type !== 'PIVOT');
L.push(`## Line alerts (${other.length})`, ...(other.length ? other.map(a => `- #${a.n} ${a.bowl} [${a.type}] ${a.msg}`) : ['- none']), '');
L.push('## All matched games (team1 win %: open → prev → now; pick page 12/10 00:20)', '', '| # | Lock | Game | Open | Prev | Now | Pick page | Spread (home) | Total |', '|---|---|---|---|---|---|---|---|---|');
for (const r of rows) L.push(`| ${r.n} | ${r.lock} | ${r.team1} vs ${r.team2} | ${pc(r.p1_open)} | ${pc(r.p1_prev)} | ${pc(r.p1_now)} | ${pc(r.p1_pickpage)} | ${r.home} ${r.spread_home_now ?? '—'} | ${r.total_now ?? '—'} |`);
fs.writeFileSync('reports/cfb-bowls/line-monitor-latest.md', L.join('\n') + '\n');
console.log(JSON.stringify({ snapshot: snapFile, matched: rows.length, alerts: other.length, pivots: pivots.map(p => `#${p.n} ${p.why}`) }));
// CFB bets lane weather step (added 2026-12-17; other lane's output above is unchanged). Non-fatal; skip with --no-weather.
// The scheduled 22:05 / 07:05 runs double as the night-before and morning NWS checks -> reports/cfb-bets/weather-latest.md.
if (!has('no-weather') && fs.existsSync('scripts/cfb-bets/cfb-weather.mjs')) {
  try { execFileSync(process.execPath, ['scripts/cfb-bets/cfb-weather.mjs', '--snap', snapFile, '--hours', '48'], { stdio: 'pipe', timeout: 150000 }); console.log('weather: reports/cfb-bets/weather-latest.md'); }
  catch (e) { console.log(`weather step failed (non-fatal): ${String(e.message).split('\n')[0]}`); }
}
