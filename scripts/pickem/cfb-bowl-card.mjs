#!/usr/bin/env node
/**
 * CFB Bowl Mania confidence card (thin wrapper over scripts/lib/pickem.mjs).
 *
 *   node scripts/pickem/cfb-bowl-card.mjs --espn <espn-ml-public.json> [--futures <title-futures.json>]
 *        [--adjust <adjustments.json>] [--field 250000] [--alpha a] [--max-flips k] [--min-dog-p 0.40]
 *        [--locked <locked.json>] [--tiebreak 48] [--captured "<ts>"] [--tag s3] [--force "37:Baylor,15:Louisiana"]
 *
 * ESPN pick-page JSON (S2 format: games[] {n,date,lock_pt,bowl,team1,ml1,pub1,team2,ml2,pub2}) → moneyline rows →
 * buildGames (no-vig). The 7 TBD CFP rows (QF/SF/NC) get bracket-path probabilities: team ratings are fitted so the
 * bracket reproduces no-vig title futures, with first-round games fixed to the ESPN ML. planPool gives the EV-max
 * (chalk) card. A contrarian layer then (a) flips up to --max-flips games where the dog is ≥ --min-dog-p and
 * p − α·public is higher for the dog, and (b) orders points by p − α·public (assignSlots). α grows with field size.
 * --pts "45:44,46:4,47:24" pins POINTS for game n (pick side still floats) - used to park a hedge bank on the last CFP games.
 * --force n:Team pins the PICK (side) for game n; its points still float by the leverage key (dogs land low).
 * locked.json: { "<n>": { "team": "<picked side as on ESPN>", "confidence": <pts> } } for picks already locked.
 * Writes data/pickem/cfb-bowl-mania-2026-card-<tag>.json and reports/cfb-bowls/bowl-mania-2026-card-<tag>.md.
 * CFP rows (fix 2026-12-25): a game with a moneyline uses it, a finished game (input winner 1|2) is fixed, and only undecided
 * games fall back to the title-odds ratings. Teams already out are dropped from the fit.
 * No network, no writes outside those two files.
 */
import fs from 'node:fs';
import { buildGames, planPool, assignSlots, expectedPoints, impliedProb } from '../lib/pickem.mjs';

const argv = process.argv.slice(2);
const arg = (k, d) => { const i = argv.indexOf(`--${k}`); return i >= 0 && argv[i + 1] != null ? argv[i + 1] : d; };
const espnPath = arg('espn', 'data/pickem/odds/cfb-bowl-mania-2026-espn-ml-public-20261210-0020pt.json');
const futPath = arg('futures', 'data/pickem/odds/cfb-cfp-title-futures-fd-20261207.json');
const adjPath = arg('adjust', 'data/pickem/cfb-bowl-mania-2026-adjustments.json');
const lockedPath = arg('locked', null);
const N = Number(arg('field', 250000));
const alpha = arg('alpha', null) != null ? Number(arg('alpha')) : Math.min(0.18, 0.035 * Math.log10(Math.max(N, 1)));
const maxFlips = arg('max-flips', null) != null ? Number(arg('max-flips')) : N < 20 ? 0 : N < 200 ? 1 : N < 5000 ? 2 : 4;
const minDogP = Number(arg('min-dog-p', 0.40));
const tiebreak = Number(arg('tiebreak', 48));
const tag = arg('tag', 's3');
const pinPts = Object.fromEntries(String(arg('pts', '') || '').split(',').filter(Boolean).map(x => x.split(':').map(Number)));
const forced = Object.fromEntries(String(arg('force', '') || '').split(',').filter(Boolean).map(x => { const i = x.indexOf(':'); return [Number(x.slice(0, i)), x.slice(i + 1).trim()]; }));

const espn = JSON.parse(fs.readFileSync(espnPath, 'utf8'));
const fut = JSON.parse(fs.readFileSync(futPath, 'utf8'));
const adj = fs.existsSync(adjPath) ? JSON.parse(fs.readFileSync(adjPath, 'utf8')) : { adjust: [], notes: {} };
const locked = lockedPath ? JSON.parse(fs.readFileSync(lockedPath, 'utf8')) : {};
const captured = arg('captured', espn.captured_pt);
const r4 = (x) => Math.round(x * 1e4) / 1e4;

const toIso = (date, hm) => { // "SAT 12/12", "09:00" → PT ISO; Aug–Dec = 2026, Jan–Jul = 2027
  const [, mm, dd] = date.match(/(\d+)\/(\d+)/);
  const y = Number(mm) >= 8 ? 2026 : 2027;
  return `${y}-${mm.padStart(2, '0')}-${dd.padStart(2, '0')}T${hm}:00-08:00`;
};
const gid = (n) => `BM${String(n).padStart(2, '0')}`;
const G = espn.games.map(g => ({ ...g, game_id: gid(g.n), commence: toIso(g.date, g.lock_pt) }));
const capIso = (String(captured).match(/^\d{4}-\d\d-\d\dT\d\d:\d\d/) ? String(captured).slice(0, 16) + ':00-08:00' : captured);
// Started games: stamp their row at kickoff so buildGames keeps them (it drops rows captured after kickoff). Fix 2026-12-15.
const capMs = Date.parse(capIso);
const capAt = (kick) => (Number.isFinite(capMs) && capMs > Date.parse(kick) ? kick : capIso);

// 1) Set games → moneyline rows → buildGames (team1 = away, team2 = home by convention; neutral sites mostly).
const rows = G.filter(g => g.ml1 && g.ml2).map(g => ({
  game_id: g.game_id, away_team: `${g.n}|${g.team1}`, home_team: `${g.n}|${g.team2}`,
  away_price: g.ml1, home_price: g.ml2, book: 'espn-pickpage', captured_at: capAt(g.commence), commence_time: g.commence, market: 'moneyline',
}));
const built = buildGames(rows, { staleHours: null });
const byId = new Map(built.map(b => [b.game_id, b]));

// 2) Bracket-path probabilities for TBD CFP rows.
const sig = (x) => 1 / (1 + Math.exp(-x));
const R1 = { peach: ['IND', 'BYU', 6], cotton: ['IOWA', 'TEN', 7], rose: ['BOIS', 'TEX', 8], fiesta: ['TTU', 'MIA', 9] };
const BYE = { peach: 'GA', cotton: 'ND', rose: 'WAKE', fiesta: 'UTAH' };
const gByN = new Map(G.map(g => [g.n, g]));
// P(team1) when the game is decided or has a moneyline, else null. In every CFP row team1 is the side listed first below.
const known1 = (n) => { const w = gByN.get(n)?.winner; if (w === 1) return 1; if (w === 2) return 0; const x = byId.get(gid(n)); return x ? 1 - x.p_home : null; };
const alive = (d) => Object.fromEntries(Object.entries(d).filter(([, p]) => p > 0));
const meet = (A, B, r) => { const o = {}; for (const [a, pa] of Object.entries(A)) for (const [b, pb] of Object.entries(B)) {
  const p = sig((r[a] ?? 0) - (r[b] ?? 0)); o[a] = (o[a] || 0) + pa * pb * p; o[b] = (o[b] || 0) + pa * pb * (1 - p); } return o; };
const play = (n, A, B, r) => { const ka = Object.keys(A), kb = Object.keys(B), p = known1(n);
  return p != null && ka.length === 1 && kb.length === 1 ? alive({ [ka[0]]: p, [kb[0]]: 1 - p }) : meet(A, B, r); };
const QF = { peach: 39, cotton: 38, rose: 40, fiesta: 33 };
const bracket = (r) => {
  const q = {};
  for (const k of Object.keys(R1)) { const [a, h, n] = R1[k]; const pa = known1(n); q[k + '_in'] = alive({ [a]: pa, [h]: 1 - pa }); q[k] = play(QF[k], q[k + '_in'], { [BYE[k]]: 1 }, r); }
  q.orange = play(45, q.rose, q.peach, r); q.sugar = play(46, q.cotton, q.fiesta, r); q.nc = play(47, q.sugar, q.orange, r);
  return q;
};
const inBracket = bracket({}).nc;
const teams = Object.keys(fut.odds).filter(t => inBracket[t] > 0);
const noOdds = Object.keys(inBracket).filter(t => !fut.odds[t]);
if (noOdds.length) console.error(`[card] WARNING: no title odds for ${noOdds.join(', ')} in ${futPath}; rated 0 (average)`);
const rawT = Object.fromEntries(teams.map(t => [t, impliedProb(fut.odds[t])]));
const sumT = Object.values(rawT).reduce((s, x) => s + x, 0);
const target = Object.fromEntries(teams.map(t => [t, rawT[t] / sumT]));
const rating = Object.fromEntries(teams.map(t => [t, 0]));
for (let it = 0; it < 3000; it++) { const b = bracket(rating); for (const t of teams) rating[t] += 0.5 * Math.log(target[t] / b.nc[t]); }
const B = bracket(rating);
const sideP = (dist, sideTeams) => sideTeams.reduce((s, t) => s + (dist[t] || 0), 0);
const keysOf = (d) => Object.keys(d);
// ESPN TBD rows: team1 / team2 as listed on the pick page.
const tbdSides = {
  33: [sideP(B.fiesta, ['TTU', 'MIA']), sideP(B.fiesta, ['UTAH'])],
  38: [sideP(B.cotton, ['IOWA', 'TEN']), sideP(B.cotton, ['ND'])],
  39: [sideP(B.peach, ['IND', 'BYU']), sideP(B.peach, ['GA'])],
  40: [sideP(B.rose, ['BOIS', 'TEX']), sideP(B.rose, ['WAKE'])],
  45: [sideP(B.orange, keysOf(B.rose)), sideP(B.orange, keysOf(B.peach))],
  46: [sideP(B.sugar, keysOf(B.cotton)), sideP(B.sugar, keysOf(B.fiesta))],
  47: [sideP(B.nc, keysOf(B.sugar)), sideP(B.nc, keysOf(B.orange))],
};

// 3) Game objects for planPool (adjusted), keyed by side labels "n|name".
const games = G.map(g => {
  let pHome;
  if (byId.has(g.game_id)) pHome = byId.get(g.game_id).p_home;
  else if (tbdSides[g.n]) pHome = tbdSides[g.n][1];
  else throw new Error(`no probability for game ${g.n}`);
  const notes = [];
  for (const a of adj.adjust || []) if (a.n === g.n) {
    const homeIs = a.team === g.team2; pHome = Math.min(0.99, Math.max(0.01, pHome + (homeIs ? a.delta : -a.delta)));
    notes.push(`adj ${a.team} ${a.delta > 0 ? '+' : ''}${a.delta}: ${a.why}`);
  }
  const home = `${g.n}|${g.team2}`, away = `${g.n}|${g.team1}`;
  const fav = pHome >= 0.5 ? home : away;
  return { game_id: g.game_id, home, away, commence_time: g.commence, p_home: r4(pHome), fav, dog: fav === home ? away : home,
    p_fav: r4(Math.max(pHome, 1 - pHome)), _g: g, _notes: notes, _tbd: !byId.has(g.game_id) };
});
const gById = new Map(games.map(x => [x.game_id, x]));
// Locked picks are resolved here, like --force (planPool's locked keys go through normTeam, which uppercases "n|Team" and
// never matches these labels, so --locked was silently ignored before). Fix 2026-12-15.
const lockedLab = new Map();
for (const [n, v] of Object.entries(locked)) {
  const x = games.find(g => String(g._g.n) === String(n)); if (!x) throw new Error(`--locked ${n}: no such game`);
  const lab = [x.home, x.away].find(l => l.split('|').slice(1).join('|').toLowerCase() === String(v.team).toLowerCase());
  if (!lab) throw new Error(`--locked ${n}:${v.team} matches neither ${x._g.team1} nor ${x._g.team2}`);
  lockedLab.set(x.game_id, { label: lab, confidence: v.confidence ?? null });
}
const chalk = planPool({ id: 'bowl-mania-2026', format: 'confidence', strategy: 'market' }, games, [], {});
const chalkPts = new Map(chalk.picks.map(p => [p.game_id, p.confidence]));

// 4) Contrarian layer.
const pubOf = (x, label) => { const g = x._g; return (label === `${g.n}|${g.team2}` ? g.pub2 : g.pub1) / 100; };
const pOf = (x, label) => (label === x.home ? x.p_home : 1 - x.p_home);
const key = (x, label) => pOf(x, label) - alpha * pubOf(x, label);
const lockedIds = new Set(lockedLab.keys());
const cands = games.filter(x => !lockedIds.has(x.game_id) && pOf(x, x.dog) >= minDogP && key(x, x.dog) > key(x, x.fav))
  .map(x => ({ x, gain: key(x, x.dog) - key(x, x.fav), cost: x.p_fav - (1 - x.p_fav) }))
  .sort((a, b) => b.gain - a.gain).slice(0, maxFlips);
const flipIds = new Set(cands.map(c => c.x.game_id));
const forcedLabel = new Map();
for (const x of games) { const want = forced[x._g.n]; if (!want || lockedIds.has(x.game_id)) continue;
  const lab = [x.home, x.away].find(l => l.split('|')[1].toLowerCase() === want.toLowerCase());
  if (!lab) throw new Error(`--force ${x._g.n}:${want} matches neither ${x._g.team1} nor ${x._g.team2}`);
  forcedLabel.set(x.game_id, lab); if (lab !== x.fav) flipIds.add(x.game_id); else flipIds.delete(x.game_id); }
const picks = games.map(x => {
  const lp = lockedLab.get(x.game_id);
  const team = lp ? lp.label : forcedLabel.get(x.game_id) || (flipIds.has(x.game_id) ? x.dog : x.fav);
  return { game_id: x.game_id, team, p_true: r4(pOf(x, team)), pub: r4(pubOf(x, team)), k: r4(key(x, team)),
    confidence: lp ? lp.confidence : (pinPts[x._g.n] ?? null), flip: flipIds.has(x.game_id), locked: !!lp };
});
// assignSlots sorts the floating picks by .p ascending → feed the leverage key as .p, then restore.
assignSlots(picks.map(p => Object.assign(p, { p: p.k })), games.length);
for (const p of picks) p.p = p.p_true;
const evContr = expectedPoints(picks);

// 5) Output.
const name = (label) => label.split('|').slice(1).join('|');
const W = (iso) => iso < '2026-12-12T09:01' ? 'W1 12/12' : iso < '2026-12-15T18:01' ? 'W2 12/15' : iso < '2026-12-19T16:31' ? 'W3 12/18-19' : 'later';
const out = picks.map(p => { const x = gById.get(p.game_id), g = x._g; return {
  n: g.n, game_id: p.game_id, bowl: g.bowl, lock_pt: x.commence_time, window: W(x.commence_time), matchup: `${g.team1} vs ${g.team2}`,
  pick: name(p.team), p: p.p, public_on_pick: p.pub, leverage_key: p.k, pts: p.confidence, chalk_pts: chalkPts.get(p.game_id),
  chalk_pick: name(x.fav), flip: p.flip, locked: p.locked, tbd: x._tbd, notes: [...x._notes, ...(adj.notes?.[String(g.n)] ? [adj.notes[String(g.n)]] : [])] }; })
  .sort((a, b) => b.pts - a.pts);
const res = {
  generated_pt: new Date().toLocaleString('sv-SE', { timeZone: 'America/Los_Angeles' }), inputs: { espnPath, futPath, adjPath, lockedPath, captured },
  params: { field: N, alpha: r4(alpha), max_flips: maxFlips, min_dog_p: minDogP, forced, pinned_pts: pinPts }, ev_chalk: chalk.ev, ev_contrarian: evContr,
  ev_cost: r4(chalk.ev - evContr), tiebreak_cfp_final_total: tiebreak,
  bracket: { title_target: Object.fromEntries(teams.map(t => [t, r4(target[t])])), title_fit: Object.fromEntries(teams.map(t => [t, r4(B.nc[t])])),
    ratings: Object.fromEntries(teams.map(t => [t, r4(rating[t])])), tbd_sides: Object.fromEntries(Object.entries(tbdSides).map(([k, v]) => [k, v.map(r4)])) },
  picks: out,
};
fs.writeFileSync(`data/pickem/cfb-bowl-mania-2026-card-${tag}.json`, JSON.stringify(res, null, 1));

const pct = (x) => `${Math.round(x * 100)}%`;
const L = [];
L.push(`# Bowl Mania 2026 — ranked confidence card (${tag.toUpperCase()})`, '');
L.push(`Generated ${res.generated_pt} PT by \`scripts/pickem/cfb-bowl-card.mjs\`. Odds/public %: ESPN pick page (${captured}). CFP paths: ${fut.source} (published ${fut.published_utc}). **Proposal only — nothing submitted on ESPN.**`, '');
L.push(`Field: national Confidence leaderboard, N≈${N.toLocaleString()} (estimate; no group joined) → α=${r4(alpha)}, max flips ${maxFlips}, dog floor ${pct(minDogP)}.`);
L.push(`Expected points: chalk ${chalk.ev} · contrarian ${evContr} (cost ${r4(chalk.ev - evContr)}). Tiebreaker (CFP final total): **${tiebreak}** (provisional).`, '');
L.push('| Pts | Chalk pts | # | Lock (PT) | Window | Game | Pick | Win p | Public on pick | Flag |', '|---|---|---|---|---|---|---|---|---|---|');
for (const r of out) L.push(`| ${r.pts} | ${r.chalk_pts} | ${r.n} | ${r.lock_pt.slice(5, 16).replace('T', ' ')} | ${r.window} | ${r.bowl}: ${r.matchup} | ${r.pick}${r.flip ? ' (FLIP)' : ''}${r.locked ? ' (LOCKED)' : ''} | ${pct(r.p)} | ${pct(r.public_on_pick)} | ${[r.tbd ? 'path prob' : '', ...r.notes].filter(Boolean).join(' · ')} |`);
L.push('', '## CFP bracket fit (title probability: target no-vig vs fitted)', '', '| Team | Target | Fit | Rating |', '|---|---|---|---|');
for (const t of teams.sort((a, b) => target[b] - target[a])) L.push(`| ${t} | ${pct(target[t])} | ${pct(B.nc[t])} | ${r4(rating[t])} |`);
fs.writeFileSync(`reports/cfb-bowls/bowl-mania-2026-card-${tag}.md`, L.join('\n') + '\n');
console.log(JSON.stringify({ ev_chalk: chalk.ev, ev_contrarian: evContr, alpha: r4(alpha), flips: picks.filter(p => p.flip).map(p => `${gById.get(p.game_id)._g.n} ${name(p.team)} @${p.confidence}`) }));
