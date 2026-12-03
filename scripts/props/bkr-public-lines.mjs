#!/usr/bin/env node
// Bookmaker public lines board (lines.bookmaker.eu) -> bookmaker_live_markets_v1 rows. No login.
//
// The public site is server-rendered HTML: one <tbody data-game-row data-starts=...> per game, away row first, then three
// chips per team (spread, total, moneyline). Each chip's title carries the opener ("Opened -1½ -110"); "is-off" = suspended.
// robots.txt (checked 2026-12-02) allows everything except /wp/, /wp-json/, /_ssg/. It is a CACHED board: the page's
// "Last update" stamp (pageUpdatedAt) runs ~20-60 min behind the book. Fine for line tracking / model inputs; check the
// betslip before placing. Main lines only: no player props (cron-bkr-scrape.mjs, logged in, still owns those).
//
// Usage:
//   node scripts/props/bkr-public-lines.mjs --league nfl [--week 13] [--gamelines] [--out <dir>]
//   node scripts/props/bkr-public-lines.mjs --league cbb
//   node scripts/props/bkr-public-lines.mjs --html saved.html --league nfl     (parse a saved page; no network)
// Leagues: nfl, cfb, cbb, nba, nhl, or --path /en/sports/<sport>/<league>/.
// Output: data/odds/bkr-public/<league>/bkr-public-<league>-<YYYY-MM-DD-HHMM PT>.json (+ latest.json).
// --gamelines (NFL, needs --week): also write data/generated/props/bookmaker-gamelines-<date>-week<N>.raw.txt in the format
// bkr-gamelines-from-live.py writes, unless a logged-in capture wrote that file after this board's pageUpdatedAt.
// Behind a proxy (Cowork VM) prefix NODE_USE_ENV_PROXY=1 (the Cowork VM proxy blocks this host; run it on Windows).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const BASE = 'https://lines.bookmaker.eu';
const PATHS = {
  nfl: '/en/sports/football/nfl/', cfb: '/en/sports/football/college-football/',
  cbb: '/en/sports/basketball/college-basketball/', nba: '/en/sports/basketball/nba/', nhl: '/en/sports/ice-hockey/nhl/',
};
const ABBR = {
  'Arizona Cardinals': 'ARI', 'Atlanta Falcons': 'ATL', 'Baltimore Ravens': 'BAL', 'Buffalo Bills': 'BUF', 'Carolina Panthers': 'CAR',
  'Chicago Bears': 'CHI', 'Cincinnati Bengals': 'CIN', 'Cleveland Browns': 'CLE', 'Dallas Cowboys': 'DAL', 'Denver Broncos': 'DEN',
  'Detroit Lions': 'DET', 'Green Bay Packers': 'GB', 'Houston Texans': 'HOU', 'Indianapolis Colts': 'IND', 'Jacksonville Jaguars': 'JAX',
  'Kansas City Chiefs': 'KC', 'Las Vegas Raiders': 'LV', 'Los Angeles Chargers': 'LAC', 'Los Angeles Rams': 'LAR', 'Miami Dolphins': 'MIA',
  'Minnesota Vikings': 'MIN', 'New England Patriots': 'NE', 'New Orleans Saints': 'NO', 'New York Giants': 'NYG', 'New York Jets': 'NYJ',
  'Philadelphia Eagles': 'PHI', 'Pittsburgh Steelers': 'PIT', 'San Francisco 49ers': 'SF', 'Seattle Seahawks': 'SEA',
  'Tampa Bay Buccaneers': 'TB', 'Tennessee Titans': 'TEN', 'Washington Commanders': 'WAS',
};

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(`--${k}`); return i >= 0 ? args[i + 1] : d; };
const flag = (k) => args.includes(`--${k}`);
const league = opt('league', 'nfl');
const pagePath = opt('path', PATHS[league]);
if (!pagePath) { console.error(`unknown league ${league}; use --path`); process.exit(2); }

const ent = (s) => s.replace(/&amp;/g, '&').replace(/&#0?39;|&apos;/g, "'").replace(/&quot;/g, '"').replace(/&nbsp;/g, ' ').trim();
const strip = (s) => ent(s.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' '));
// "-6½" -> -6.5, "+2" -> 2, "PK" -> 0
const num = (s) => {
  if (s == null) return null;
  s = s.replace(/^[OU]\s*/i, '').trim();
  if (/^pk$/i.test(s)) return 0;
  const m = s.match(/^([+-]?)(\d*)(½)?$/);
  if (!m || (!m[2] && !m[3])) return null;
  const v = (m[2] ? Number(m[2]) : 0) + (m[3] ? 0.5 : 0);
  return m[1] === '-' ? -v : v;
};
const price = (s) => { if (s == null) return null; s = s.trim(); if (/^ev(en)?$/i.test(s)) return 100; const v = Number(s.replace('+', '')); return Number.isFinite(v) ? v : null; };

function chip(td) {
  const span = td.match(/<span class="bm-chip([^"]*)"(?:\s+title="([^"]*)")?>([\s\S]*?)<\/span>/);
  if (!span || /is-empty/.test(span[1])) return null;
  const b = span[3].match(/<b>([\s\S]*?)<\/b>/), sm = span[3].match(/<small>([\s\S]*?)<\/small>/);
  const title = ent(span[2] || '');
  const op = title.match(/Opened\s+(\S*)\s*([+-]?\d+|EV)?\s*$/i);
  return {
    text: b ? strip(b[1]) : null, juice: sm ? strip(sm[1]) : null, suspended: /is-off/.test(span[1]) || /^Suspended/i.test(title),
    openText: op ? op[1] || null : null, openJuice: op ? op[2] || null : null,
  };
}

export function parseBoard(html, sourceUrl) {
  const upd = html.match(/Last update:\s*<time datetime="([^"]+)"/);
  const games = [];
  for (const tb of html.matchAll(/<tbody[^>]*data-game-row[^>]*>([\s\S]*?)<\/tbody>/g)) {
    const open = tb[0].slice(0, tb[0].indexOf('>') + 1);
    const startsAt = (open.match(/data-starts="([^"]+)"/) || [])[1] || null;
    const live = (open.match(/data-live="(\d)"/) || [])[1] === '1';
    const teams = [];
    for (const tr of tb[1].matchAll(/<tr>([\s\S]*?)<\/tr>/g)) {
      const th = tr[1].match(/<th scope="row" class="bm-team">[\s\S]*?<a href="([^"]+)"[\s\S]*?<span>([\s\S]*?)<\/span>/);
      if (!th) continue;
      const tds = [...tr[1].matchAll(/<td class="bm-c">([\s\S]*?)<\/td>/g)].map((m) => chip(m[1]));
      teams.push({ name: strip(th[2]), url: th[1], spread: tds[0] || null, total: tds[1] || null, ml: tds[2] || null });
    }
    if (teams.length === 2) games.push({ startsAt, live, away: teams[0], home: teams[1] });
  }
  return { pageUpdatedAt: upd ? upd[1] : null, sourceUrl, games };
}

export function toRows(board, capturedAt) {
  const rows = [];
  for (const g of board.games) {
    const event = `${g.away.name} @ ${g.home.name}`;
    const base = { book: 'BKR', event, eventUrl: g.away.url, sectionTitle: 'Game', market: 'game_lines', source: 'bookmaker_public_lines',
      capturedAt, pageUpdatedAt: board.pageUpdatedAt, startsAt: g.startsAt, live: g.live, player: null };
    for (const t of [g.away, g.home]) {
      if (t.spread) rows.push({ ...base, selection: `${t.name} ${t.spread.text}${t.spread.juice || ''}`, bet: 'spread', side: t.name,
        line: num(t.spread.text), odds: price(t.spread.juice), available: !t.spread.suspended,
        open_line: num(t.spread.openText), open_odds: price(t.spread.openJuice) });
      if (t.ml) rows.push({ ...base, selection: `${t.name} ${t.ml.text}`, bet: 'moneyline', side: t.name, line: null,
        odds: price(t.ml.text), available: !t.ml.suspended, open_line: null, open_odds: price(t.ml.openText) });
    }
    for (const [t, side] of [[g.away.total, 'Over'], [g.home.total, 'Under']]) {
      if (!t) continue;
      const s = /^U/i.test(t.text || '') ? 'Under' : /^O/i.test(t.text || '') ? 'Over' : side;
      rows.push({ ...base, selection: `${s} ${num(t.text)}${t.juice || ''}`, bet: 'total', side: s, line: num(t.text), odds: price(t.juice),
        available: !t.suspended, open_line: num(t.openText), open_odds: price(t.openJuice) });
    }
  }
  return rows;
}

const ptStamp = (d) => {
  const p = Object.fromEntries(new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Los_Angeles', year: 'numeric', month: '2-digit', day: '2-digit',
    hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(d).map((x) => [x.type, x.value]));
  return { date: `${p.year}-${p.month}-${p.day}`, hm: `${p.hour}${p.minute}` };
};
const sgn = (v) => (v > 0 ? `+${v}` : `${v}`);

function gamelinesText(rows, board, capturedAt) {
  const by = new Map();
  for (const r of rows) if (r.available) (by.get(r.event) || by.set(r.event, []).get(r.event)).push(r);
  const lines = [], skipped = [];
  for (const [ev, rs] of by) {
    const [away, home] = ev.split(' @ '); const a = ABBR[away], h = ABBR[home];
    if (!a || !h) { skipped.push(ev); continue; }
    const get = (bet, side) => rs.find((r) => r.bet === bet && r.side === side);
    const sa = get('spread', away), sh = get('spread', home), ov = get('total', 'Over'), un = get('total', 'Under');
    const ma = get('moneyline', away), mh = get('moneyline', home);
    if (!(sa && sh && ov && un)) { skipped.push(`${ev} (spread/total incomplete)`); continue; }
    const ml = ma && mh ? ` | ML ${a} ${sgn(ma.odds)} ${h} ${sgn(mh.odds)}` : '';
    lines.push(`${a}@${h} ${a} ${sgn(sa.line)} ${sgn(sa.odds)} | ${h} ${sgn(sh.line)} ${sgn(sh.odds)} | o${ov.line} ${sgn(ov.odds)} | u${un.line} ${sgn(un.odds)}${ml}`);
  }
  const head = `BKR GAME LINES from the PUBLIC board ${board.sourceUrl} (page updated ${board.pageUpdatedAt}; fetched ${capturedAt}; no login; `
    + 'cached ~20-60 min behind the book; main lines only; format: spread, total, ML for away/home). Written by scripts/props/bkr-public-lines.mjs.';
  return { text: `${head}\n${lines.join('\n')}\n`, n: lines.length, skipped };
}

async function main() {
  const url = BASE + pagePath;
  let html;
  if (opt('html')) html = fs.readFileSync(opt('html'), 'utf8');
  else {
    const r = await fetch(url, { headers: { 'User-Agent': 'platinum-rose-lines/1.0 (personal line tracking; low frequency)', Accept: 'text/html' } });
    if (!r.ok) throw new Error(`${r.status} ${url}`);
    html = await r.text();
  }
  const capturedAt = new Date().toISOString();
  const board = parseBoard(html, url);
  const rows = toRows(board, capturedAt);
  if (!board.games.length) throw new Error('no games parsed: page layout may have changed');
  const out = path.resolve(opt('out', path.join(ROOT, 'data', 'odds', 'bkr-public', league)));
  fs.mkdirSync(out, { recursive: true });
  const { date, hm } = ptStamp(new Date(capturedAt));
  const doc = { schema: 'bookmaker_live_markets_v1', source: 'bookmaker_public_lines', league, capturedAt, pageUpdatedAt: board.pageUpdatedAt,
    sourceUrl: url, games: board.games.length, rows };
  const file = path.join(out, `bkr-public-${league}-${date}-${hm}.json`);
  fs.writeFileSync(file, JSON.stringify(doc, null, 1));
  fs.writeFileSync(path.join(out, 'latest.json'), JSON.stringify(doc, null, 1));
  const ageMin = board.pageUpdatedAt ? Math.round((Date.parse(capturedAt) - Date.parse(board.pageUpdatedAt)) / 60000) : null;
  const susp = rows.filter((r) => !r.available).length;
  console.log(`${board.games.length} games, ${rows.length} rows (${susp} suspended), page updated ${board.pageUpdatedAt} (${ageMin} min old) -> ${path.relative(ROOT, file)}`);

  if (flag('gamelines')) {
    const week = opt('week');
    if (league !== 'nfl' || !week) { console.error('--gamelines needs --league nfl and --week N'); process.exit(2); }
    const g = gamelinesText(rows, board, capturedAt);
    const target = path.join(ROOT, 'data', 'generated', 'props', `bookmaker-gamelines-${date}-week${week}.raw.txt`);
    const newer = fs.existsSync(target) && !fs.readFileSync(target, 'utf8').includes('PUBLIC board')
      && fs.statSync(target).mtimeMs > Date.parse(board.pageUpdatedAt || capturedAt);
    const dest = newer ? target.replace('.raw.txt', '.public.raw.txt') : target;
    fs.mkdirSync(path.dirname(dest), { recursive: true });
    fs.writeFileSync(dest, g.text);
    console.log(`${g.n} NFL games -> ${path.relative(ROOT, dest)}${newer ? ' (a newer logged-in capture owns the main file)' : ''}`);
    for (const s of g.skipped) console.log(`  skipped: ${s}`);
  }
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  main().catch((e) => { console.error(e.message); process.exit(1); });
}
