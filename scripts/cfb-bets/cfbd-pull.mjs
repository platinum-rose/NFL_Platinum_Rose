#!/usr/bin/env node
/**
 * CFB bets lane: pull CollegeFootballData.com context for one window (free tier, ~7 calls).
 *   node scripts/cfb-bets/cfbd-pull.mjs --from 2026-12-18 --to 2026-12-19 [--year 2026] [--tag 20261218]
 * Writes data/cfb-bets/cfbd/<tag>/{games,lines,sp,elo,returning,advanced,team-stats}.json and
 * data/cfb-bets/cfbd-<tag>.json (one row per game, keyed by espn_id; CFBD game ids ARE ESPN event ids).
 * Read by cfb-fair-lines.mjs --cfbd data/cfb-bets/cfbd-<tag>.json.
 * Ratings convention: home minus away points. SP+ diff + HFA (2.5 if not neutral). Elo diff / 25 + HFA (approx).
 * Runs on Windows (the VM and cloud shells cannot reach CFBD). Never prints the key.
 */
import fs from 'node:fs';
import path from 'node:path';
import { cfbd, cfbdCalls, readCfbdKey } from './lib/cfbd.mjs';

const argv = process.argv.slice(2);
const arg = (k, d) => { const i = argv.indexOf(`--${k}`); return i >= 0 && argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[i + 1] : d; };
const from = arg('from'), to = arg('to');
if (!from || !to) { console.error('need --from and --to (YYYY-MM-DD, PT game dates)'); process.exit(1); }
const year = Number(arg('year', from.slice(0, 4)));
const tag = arg('tag', from.replace(/-/g, ''));
const HFA = Number(arg('hfa', 2.5));
const ELO_PER_PT = 25;
const key = readCfbdKey();
const outDir = path.join('data', 'cfb-bets', 'cfbd', tag);
fs.mkdirSync(outDir, { recursive: true });
const save = (n, d) => fs.writeFileSync(path.join(outDir, `${n}.json`), JSON.stringify(d, null, 1));
const ptDate = (iso) => new Date(new Date(iso).getTime() - 8 * 3600e3).toISOString().slice(0, 10);
const safe = async (name, ep, params) => {
  try { const d = await cfbd(ep, params, { key }); save(name, d); return d; }
  catch (e) { console.warn(`WARN ${name}: ${e.message}`); return []; }
};

const games = (await safe('games', '/games', { year, seasonType: 'postseason' }))
  .filter(g => g.startDate && ptDate(g.startDate) >= from && ptDate(g.startDate) <= to);
const lines = await safe('lines', '/lines', { year, seasonType: 'postseason' });
const sp = await safe('sp', '/ratings/sp', { year });
const elo = await safe('elo', '/ratings/elo', { year });
const ret = await safe('returning', '/player/returning', { year });
const adv = await safe('advanced', '/stats/season/advanced', { year, excludeGarbageTime: true });
const stats = await safe('team-stats', '/stats/season', { year });

const by = (arr, k = 'team') => Object.fromEntries((arr || []).map(x => [x[k], x]));
const spBy = by(sp), eloBy = by(elo), retBy = by(ret), advBy = by(adv);
const gamesPlayed = {};
for (const s of stats || []) if (s.statName === 'games') gamesPlayed[s.team] = Number(s.statValue);
const linesBy = Object.fromEntries((lines || []).map(l => [String(l.id), l]));
const r1 = (x) => (x == null || Number.isNaN(x) ? null : +x.toFixed(1));
const pace = (t) => {
  const a = advBy[t]; const gp = gamesPlayed[t];
  if (!a || !gp) return null;
  return { off_plays_pg: r1(a.offense?.plays / gp), def_plays_pg: r1(a.defense?.plays / gp), off_ppa: r1(a.offense?.ppa * 10) / 10, def_ppa: r1(a.defense?.ppa * 10) / 10 };
};

const rows = games.map(g => {
  const H = g.homeTeam, A = g.awayTeam, hfa = g.neutralSite ? 0 : HFA;
  const spH = spBy[H]?.rating, spA = spBy[A]?.rating;
  const eH = eloBy[H]?.elo, eA = eloBy[A]?.elo;
  const L = linesBy[String(g.id)];
  const books = (L?.lines || []).map(b => ({
    provider: b.provider,
    spread_home: b.spread ?? null, spread_home_open: b.spreadOpen ?? null,
    total: b.overUnder ?? null, total_open: b.overUnderOpen ?? null,
    ml_home: b.homeMoneyline ?? null, ml_away: b.awayMoneyline ?? null,
  }));
  const pH = pace(H), pA = pace(A);
  return {
    espn_id: String(g.id), start: g.startDate, neutral: !!g.neutralSite, notes: g.notes ?? null,
    away: A, home: H,
    sp_home_margin: spH != null && spA != null ? r1(spH - spA + hfa) : null,
    elo_home_margin: eH != null && eA != null ? r1((eH - eA) / ELO_PER_PT + hfa) : null,
    sp: { home: spH ?? null, away: spA ?? null }, elo: { home: eH ?? null, away: eA ?? null },
    books,
    pace: { home: pH, away: pA, est_plays: pH && pA ? r1((pH.off_plays_pg + pA.def_plays_pg) / 2 + (pA.off_plays_pg + pH.def_plays_pg) / 2) : null },
    returning: {
      home: retBy[H] ? { total_ppa_pct: retBy[H].percentPPA ?? null, pass_pct: retBy[H].percentPassingPPA ?? null } : null,
      away: retBy[A] ? { total_ppa_pct: retBy[A].percentPPA ?? null, pass_pct: retBy[A].percentPassingPPA ?? null } : null,
    },
  };
});
const out = path.join('data', 'cfb-bets', `cfbd-${tag}.json`);
fs.writeFileSync(out, JSON.stringify({ from, to, year, built_utc: new Date().toISOString(), hfa: HFA, elo_pts_per: ELO_PER_PT, calls: cfbdCalls(), rows }, null, 1));
const f = (x) => (x == null ? '—' : x > 0 ? `+${x}` : `${x}`);
console.log(`# CFBD ${from}..${to} | ${rows.length} games | ${cfbdCalls()} API calls`);
console.log('| Game | SP+ home | Elo home | Books (spread open>now / total open>now) | Est plays |');
console.log('|---|---|---|---|---|');
for (const r of rows) {
  const b = r.books.map(x => `${x.provider} ${f(x.spread_home_open)}>${f(x.spread_home)} / ${x.total_open ?? '—'}>${x.total ?? '—'}`).join('; ') || '—';
  console.log(`| ${r.away} @ ${r.home} | ${f(r.sp_home_margin)} | ${f(r.elo_home_margin)} | ${b} | ${r.pace.est_plays ?? '—'} |`);
}
console.log(`json: ${out}`);
