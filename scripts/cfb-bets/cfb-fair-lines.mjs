#!/usr/bin/env node
/**
 * CFB bets lane: fair lines vs current DK lines (free sources only).
 *   node scripts/cfb-bets/cfb-fair-lines.mjs --from 2026-12-18 --to 2026-12-19 [--massey data/cfb-bets/massey-20261217.json] [--cfbd data/cfb-bets/cfbd-20261218.json] [--snap <espn-api snapshot>] [--tag 20261217]
 * In the VM/cloud shell prefix NODE_USE_ENV_PROXY=1.
 * Inputs: newest data/pickem/odds/monitor/espn-api-*.json (written by cfb-bowl-line-monitor.mjs; DK via ESPN API),
 *         ESPN FPI predictor (sports.core.api.espn.com .../predictor, teamPredPtDiff incl. HFA),
 *         optional Massey file {espn_id:{home_margin,total,src}} copied by hand from masseyratings.com/cf/fbs/games.
 * Convention: margins are HOME minus AWAY. Edge = composite fair home margin - market home margin.
 * Gate (S14 port): side PLAY candidate only if |edge| >= 2 AND every rating sits on the same side of the market line.
 *   `gate` = lane rule as approved (composite + same-side over FPI + Massey). With --cfbd (scripts/cfb-bets/cfbd-pull.mjs) SP+ and Elo
 *   are added as ratings 3/4: `gate4` = same test over all four (composite4 = mean of the four). Proposals cite both; gate4 is stricter.
 * News (opt-outs/QB/coach) is applied by hand in the proposal file; this script never says PLAY.
 */
import fs from 'node:fs'; import path from 'node:path';
const argv = process.argv.slice(2);
const arg = (k, d) => { const i = argv.indexOf(`--${k}`); return i >= 0 && argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[i + 1] : d; };
const DIR = 'data/pickem/odds/monitor';
const snapPath = arg('snap', path.join(DIR, fs.readdirSync(DIR).filter(f => /^espn-api-\d{8}-\d{4}pt\.json$/.test(f)).sort().pop()));
const from = arg('from'), to = arg('to'); if (!from || !to) { console.error('need --from and --to (YYYY-MM-DD, PT game dates)'); process.exit(1); }
const masseyPath = arg('massey'); const massey = masseyPath ? JSON.parse(fs.readFileSync(masseyPath, 'utf8')) : {};
const cfbdPath = arg('cfbd'); const cfbdRows = cfbdPath ? Object.fromEntries(JSON.parse(fs.readFileSync(cfbdPath, 'utf8')).rows.map(r => [String(r.espn_id), r])) : {};
const tag = arg('tag', path.basename(snapPath).replace(/^espn-api-|pt\.json$/g, ''));
const snap = JSON.parse(fs.readFileSync(snapPath, 'utf8'));
const ptDate = (iso) => new Date(new Date(iso).getTime() - 8 * 3600e3).toISOString().slice(0, 10);
const ptTime = (iso) => new Date(new Date(iso).getTime() - 8 * 3600e3).toISOString().slice(11, 16);
const num = (s) => (s == null ? null : parseFloat(String(s).replace(/^[ou]/, '')));
const games = snap.events.filter(e => ptDate(e.date) >= from && ptDate(e.date) <= to).sort((a, b) => a.date.localeCompare(b.date));
const fetchFpi = async (id) => {
  try {
    const r = await fetch(`https://sports.core.api.espn.com/v2/sports/football/leagues/college-football/events/${id}/competitions/${id}/predictor`);
    const d = await r.json(); const st = Object.fromEntries((d.homeTeam?.statistics || []).map(s => [s.name, parseFloat(s.value ?? s.displayValue)]));
    return { home_margin: st.teamPredPtDiff ?? null, home_win: st.gameProjection ?? null, updated: d.lastModified || null };
  } catch (e) { return { error: String(e) }; }
};
const rows = [];
for (const g of games) {
  const fpi = await fetchFpi(g.espn_id); const m = massey[g.espn_id] || null;
  const mktHome = g.spread_home?.cur != null ? -num(g.spread_home.cur) : null; // home +1.5 -> market home margin -1.5
  const src = [fpi.home_margin, m?.home_margin].filter(x => x != null && !Number.isNaN(x));
  const comp = src.length ? src.reduce((a, b) => a + b, 0) / src.length : null;
  const edge = comp != null && mktHome != null ? comp - mktHome : null;
  const sameSide = mktHome != null && src.length > 0 && (src.every(x => x > mktHome) || src.every(x => x < mktHome));
  const sideTeam = edge == null ? null : edge > 0 ? g.home.short : g.away.short;
  const gate = edge != null && Math.abs(edge) >= 2 && sameSide ? 'MODEL-PASS' : 'LEAN';
  const c = cfbdRows[String(g.espn_id)] || null;
  const src4 = [...src, c?.sp_home_margin, c?.elo_home_margin].filter(x => x != null && !Number.isNaN(x));
  const comp4 = src4.length ? src4.reduce((a, b) => a + b, 0) / src4.length : null;
  const edge4 = comp4 != null && mktHome != null ? comp4 - mktHome : null;
  const same4 = mktHome != null && src4.length > 0 && (src4.every(x => x > mktHome) || src4.every(x => x < mktHome));
  const gate4 = !c ? null : edge4 != null && Math.abs(edge4) >= 2 && same4 && (edge4 > 0) === (edge > 0) ? 'MODEL-PASS' : 'LEAN';
  const bk = (c?.books || []).map(b => `${b.provider} ${b.spread_home_open ?? '—'}>${b.spread_home ?? '—'} / ${b.total_open ?? '—'}>${b.total ?? '—'}`).join('; ') || null;
  rows.push({ espn_id: g.espn_id, kick_pt: `${ptDate(g.date)} ${ptTime(g.date)}`, bowl: g.bowl, away: g.away.short, home: g.home.short,
    dk_details: g.details, dk_spread_home_open: g.spread_home?.open, dk_spread_home: g.spread_home?.cur, dk_total_open: g.total?.open, dk_total: g.total?.cur,
    fpi_home_margin: fpi.home_margin, fpi_home_win: fpi.home_win, fpi_updated: fpi.updated, massey_home_margin: m?.home_margin ?? null, massey_total: m?.total ?? null,
    composite_home_margin: comp == null ? null : +comp.toFixed(2), edge_pts: edge == null ? null : +Math.abs(edge).toFixed(2), edge_side: sideTeam, ratings_same_side: sameSide, gate,
    sp_home_margin: c?.sp_home_margin ?? null, elo_home_margin: c?.elo_home_margin ?? null, composite4_home_margin: comp4 == null ? null : +comp4.toFixed(2),
    edge4_pts: edge4 == null ? null : +Math.abs(edge4).toFixed(2), edge4_side: edge4 == null ? null : edge4 > 0 ? g.home.short : g.away.short, ratings4_same_side: c ? same4 : null, gate4,
    cfbd_books: bk, est_plays: c?.pace?.est_plays ?? null, returning: c?.returning ?? null });
}
fs.mkdirSync('data/cfb-bets', { recursive: true });
const outJson = `data/cfb-bets/fair-${tag}.json`;
fs.writeFileSync(outJson, JSON.stringify({ snapshot: snapPath, captured_pt: snap.captured_pt, massey: masseyPath || null, cfbd: cfbdPath || null, built_utc: new Date().toISOString(), rows }, null, 1));
const f = (x) => (x == null ? '—' : (x > 0 ? `+${x}` : `${x}`));
console.log(`# Fair lines ${from}..${to} | DK via ESPN API ${snap.captured_pt} | FPI ${rows[0]?.fpi_updated || '?'} | Massey ${masseyPath || 'none'}`);
console.log('| Kick PT | Game | DK home (open>now) | Total (open>now) | FPI home | Massey home | Comp | Edge | Gate |');
console.log('|---|---|---|---|---|---|---|---|---|');
for (const r of rows) console.log(`| ${r.kick_pt.slice(5)} | ${r.away} @ ${r.home} | ${r.dk_spread_home_open}>${r.dk_spread_home} | ${r.dk_total_open}>${r.dk_total} (M ${r.massey_total ?? '—'}) | ${f(r.fpi_home_margin)} | ${f(r.massey_home_margin)} | ${f(r.composite_home_margin)} | ${r.edge_pts ?? '—'} ${r.edge_side ?? ''} | ${r.gate} |`);
if (cfbdPath) {
  console.log(`\n## CFBD ratings 3/4 (${cfbdPath}) — SP+ and Elo, home minus away, HFA 2.5 off-neutral`);
  console.log('| Game | SP+ | Elo | Comp4 | Edge4 | Gate4 | Est plays | Books (spread open>now / total open>now) |');
  console.log('|---|---|---|---|---|---|---|---|');
  for (const r of rows) console.log(`| ${r.away} @ ${r.home} | ${f(r.sp_home_margin)} | ${f(r.elo_home_margin)} | ${f(r.composite4_home_margin)} | ${r.edge4_pts ?? '—'} ${r.edge4_side ?? ''} | ${r.gate4 ?? '—'} | ${r.est_plays ?? '—'} | ${r.cfbd_books ?? '—'} |`);
}
console.log(`json: ${outJson}`);
