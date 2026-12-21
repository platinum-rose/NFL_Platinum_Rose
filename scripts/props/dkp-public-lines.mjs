#!/usr/bin/env node
// DraftKings Predictions public game lines (no login) -> dkp_public_lines_v1 rows, same row shape as bkr-public-lines.mjs.
//
// Opens the public NFL game-lines page in its OWN throwaway, signed-out Chrome (no saved profile, minimized) and reads the one
// JSON response that page loads for itself (.../league/leagueSubcategory/v1/markets). It never touches the signed-in DKP
// Chrome (port 9224) or its lock, and never clicks anything. Plain HTTP requests to DK are refused (403, checked 2026-12-21),
// so a browser is required; if DK refuses the page too, this stops with an error. Do not add workarounds. Poll sparingly.
// Main spread / total / moneyline only. Props stay with dkp-event-feed-capture.mjs (signed-in 9224).
//
// Usage (Windows):
//   node scripts/props/dkp-public-lines.mjs [--compare] [--out <dir>]
//   node scripts/props/dkp-public-lines.mjs --json saved-feed.json    (decode a saved response; no browser)
// --compare: print DKP next to the latest Bookmaker public board (data/odds/bkr-public/nfl/latest.json).
// Output: data/odds/dkp-public/nfl/dkp-public-nfl-<YYYY-MM-DD-HHMM PT>.json (+ latest.json). Nothing is written if the gate fails.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const PAGE_URL = 'https://predictions.draftkings.com/en/markets/football/nfl?category=games&subcategory=game-lines';
const FEED_RE = /\/sites\/PREDICT\/api\/sportscontent\/controldata\/league\/leagueSubcategory\/v1\/markets/;
const TEAMS = {
  ARI: 'Arizona Cardinals', ATL: 'Atlanta Falcons', BAL: 'Baltimore Ravens', BUF: 'Buffalo Bills', CAR: 'Carolina Panthers',
  CHI: 'Chicago Bears', CIN: 'Cincinnati Bengals', CLE: 'Cleveland Browns', DAL: 'Dallas Cowboys', DEN: 'Denver Broncos',
  DET: 'Detroit Lions', GB: 'Green Bay Packers', HOU: 'Houston Texans', IND: 'Indianapolis Colts', JAX: 'Jacksonville Jaguars',
  KC: 'Kansas City Chiefs', LV: 'Las Vegas Raiders', LAC: 'Los Angeles Chargers', LAR: 'Los Angeles Rams', MIA: 'Miami Dolphins',
  MIN: 'Minnesota Vikings', NE: 'New England Patriots', NO: 'New Orleans Saints', NYG: 'New York Giants', NYJ: 'New York Jets',
  PHI: 'Philadelphia Eagles', PIT: 'Pittsburgh Steelers', SF: 'San Francisco 49ers', SEA: 'Seattle Seahawks',
  TB: 'Tampa Bay Buccaneers', TEN: 'Tennessee Titans', WAS: 'Washington Commanders',
};
const ABBR = Object.fromEntries(Object.entries(TEAMS).map(([a, n]) => [n, a]));
const BET = { Spread: 'spread', 'Total Points': 'total', Moneyline: 'moneyline' };
const sgn = (v) => (v > 0 ? `+${v}` : `${v}`);
const american = (s) => {
  const v = Number(String(s ?? '').replace(/[\u2212\u2013]/g, '-').replace('+', ''));
  return s != null && s !== '' && Number.isFinite(v) ? v : null;
};
// DK names teams "NE Patriots" / "LA Rams"; match on the nickname, which is unique.
export const teamAbbr = (name) => {
  const nick = String(name || '').trim().split(/\s+/).pop().toLowerCase();
  return Object.keys(TEAMS).find((a) => TEAMS[a].split(' ').pop().toLowerCase() === nick) || null;
};

export function decode(feed, capturedAt) {
  const markets = new Map((feed.markets || []).map((m) => [String(m.id), m]));
  const events = new Map();
  for (const e of feed.events || []) {
    const by = (role) => teamAbbr((e.participants || []).find((p) => p.venueRole === role)?.name);
    events.set(String(e.id), { id: String(e.id), name: e.name, startsAt: e.startEventDate?.replace(/\.\d+Z$/, 'Z') || null,
      live: e.status !== 'NOT_STARTED', away: by('Away'), home: by('Home'), eventUrl: `/en/event/${e.seoIdentifier}/${e.id}` });
  }
  const rows = [];
  for (const s of feed.selections || []) {
    const m = markets.get(String(s.marketId)); const e = m && events.get(String(m.eventId)); const bet = m && BET[m.marketType?.name];
    if (!e || !bet) continue;
    const abbr = s.outcomeType === 'Away' ? e.away : s.outcomeType === 'Home' ? e.home : null;
    const side = bet === 'total' ? s.outcomeType : TEAMS[abbr] || null;
    const line = bet === 'moneyline' ? null : s.points ?? null;
    const odds = american(s.displayOdds?.american);
    rows.push({ book: 'DKP', event: `${TEAMS[e.away] || '?'} @ ${TEAMS[e.home] || '?'}`, game: `${e.away}@${e.home}`, eventId: e.id,
      eventUrl: e.eventUrl, sectionTitle: 'Game', market: 'game_lines', source: 'dkp_public_lines', capturedAt, startsAt: e.startsAt,
      live: e.live, player: null, selection: `${side} ${line == null ? '' : `${bet === 'spread' ? sgn(line) : line} `}${odds == null ? '' : sgn(odds)}`.trim(),
      bet, side, line, odds, pct: s.displayOdds?.percentage ?? null, available: true, marketId: String(m.id), selectionId: s.id });
  }
  return { events: [...events.values()], rows };
}

// Defects block the write. Warnings are games DK lists without a full spread/total/moneyline.
export function validate({ events, rows }) {
  const defects = [], warnings = [];
  if (!events.length || !rows.length) defects.push('no games decoded: the page or feed layout may have changed');
  for (const e of events) {
    if (!e.away || !e.home) { defects.push(`unknown team in "${e.name}"`); continue; }
    const mine = rows.filter((r) => r.eventId === e.id);
    for (const bet of ['spread', 'total', 'moneyline']) {
      const two = mine.filter((r) => r.bet === bet), tag = `${e.away}@${e.home} ${bet}`;
      if (!two.length) { warnings.push(`${tag} not posted`); continue; }
      if (two.length !== 2 || two[0].side === two[1].side) { defects.push(`${tag}: expected 2 opposite sides, got ${two.length}`); continue; }
      if (two.some((r) => r.odds == null || !r.side || (bet !== 'moneyline' && r.line == null))) { defects.push(`${tag}: missing price, side or line`); continue; }
      if (bet === 'spread' && two[0].line + two[1].line !== 0) defects.push(`${tag}: sides do not mirror (${two[0].line}/${two[1].line})`);
      if (bet === 'total' && two[0].line !== two[1].line) defects.push(`${tag}: over/under lines differ`);
    }
  }
  return { pass: defects.length === 0, defects, warnings };
}

export function compareRows(dkp, bkr) {
  const pick = (rows, ev) => { const g = rows.filter((r) => r.event === ev && r.available); const home = ev.split(' @ ')[1];
    const f = (bet, side) => g.find((r) => r.bet === bet && r.side === side); return { sp: f('spread', home), to: f('total', 'Over') }; };
  const evs = [...new Map(dkp.filter((r) => !r.live).map((r) => [r.event, r.startsAt])).entries()].sort((a, b) => String(a[1]).localeCompare(String(b[1])));
  return evs.map(([ev]) => {
    const [a, h] = ev.split(' @ ').map((n) => ABBR[n]); const d = pick(dkp, ev), b = pick(bkr, ev);
    const fmt = (r, s) => (r ? `${s ? sgn(r.line) : r.line} (${sgn(r.odds)})` : '-');
    return { game: `${a}@${h}`, home: h, 'DKP spread': fmt(d.sp, 1), 'BKR spread': fmt(b.sp, 1), 'DKP over': fmt(d.to), 'BKR over': fmt(b.to) };
  });
}

async function fetchFeed() {
  const { chromium } = await import('@playwright/test');
  const browser = await chromium.launch({ channel: 'chrome', headless: false, args: ['--start-minimized'] });
  try {
    const page = await browser.newPage();
    const wait = page.waitForResponse((r) => FEED_RE.test(r.url()), { timeout: 45000 }).catch(() => null);
    const nav = await page.goto(PAGE_URL, { waitUntil: 'domcontentloaded', timeout: 45000 });
    if (!nav || nav.status() !== 200) throw new Error(`DK refused the page (HTTP ${nav?.status()}). Stopping; nothing written.`);
    const res = await wait;
    if (!res) throw new Error('page loaded but the game-lines feed never arrived in 45 s; nothing written.');
    if (res.status() !== 200) throw new Error(`DK refused the feed (HTTP ${res.status()}). Stopping; nothing written.`);
    return await res.json();
  } finally { await browser.close().catch(() => {}); }
}

const ptStamp = (d) => {
  const p = Object.fromEntries(new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Los_Angeles', year: 'numeric', month: '2-digit', day: '2-digit',
    hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(d).map((x) => [x.type, x.value]));
  return `${p.year}-${p.month}-${p.day}-${p.hour}${p.minute}`;
};

async function main() {
  const args = process.argv.slice(2);
  const opt = (k) => { const i = args.indexOf(`--${k}`); return i >= 0 ? args[i + 1] : null; };
  const feed = opt('json') ? JSON.parse(fs.readFileSync(opt('json'), 'utf8')) : await fetchFeed();
  const capturedAt = new Date().toISOString();
  const board = decode(feed, capturedAt), gate = validate(board);
  for (const w of gate.warnings) console.log(`  note: ${w}`);
  if (!gate.pass) throw new Error(`gate FAILED, nothing written:\n  ${gate.defects.join('\n  ')}`);
  const out = path.resolve(opt('out') || path.join(ROOT, 'data', 'odds', 'dkp-public', 'nfl'));
  fs.mkdirSync(out, { recursive: true });
  const text = JSON.stringify({ schema: 'dkp_public_lines_v1', source: 'dkp_public_lines', league: 'nfl', capturedAt, sourceUrl: PAGE_URL,
    games: board.events.length, warnings: gate.warnings, rows: board.rows }, null, 1);
  const file = path.join(out, `dkp-public-nfl-${ptStamp(new Date(capturedAt))}.json`);
  fs.writeFileSync(file, text); fs.writeFileSync(path.join(out, 'latest.json'), text);
  console.log(`${board.events.length} games, ${board.rows.length} rows -> ${path.relative(ROOT, file)}`);
  if (args.includes('--compare')) {
    const p = path.join(ROOT, 'data', 'odds', 'bkr-public', 'nfl', 'latest.json');
    if (!fs.existsSync(p)) { console.log('no Bookmaker public board to compare'); return; }
    const bkr = JSON.parse(fs.readFileSync(p, 'utf8'));
    console.log(`Home-team spread and over. Bookmaker page updated ${bkr.pageUpdatedAt}.`); console.table(compareRows(board.rows, bkr.rows));
  }
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  main().catch((e) => { console.error(e.message); process.exitCode = 1; });
}
