#!/usr/bin/env node
/**
 * RIP Super Spreadsheet field capture (ESPN Bowl Mania 2026, confidence). Read-only, public gambit-api, no sign-in.
 *
 *   node scripts/pickem/rip-field-capture.mjs [--group <id>] [--entry <our entry id>] [--card <card json>] [--dry]
 *
 * Run with Windows node: the VM shell's proxy blocks gambit-api.fantasy.espn.com.
 * GET challenge (47 propositions, lines, public %), group (33 entries, scores), each entry (picks on LOCKED games only).
 * Writes data/pickem/rip-field/rip-field-<YYYYMMDD-HHMM>pt.json, data/pickem/rip-field/latest.json and
 * reports/cfb-bowls/rip-field-latest.md: standings, points remaining, field split per locked game vs ours, chips left,
 * public % and line on unlocked games. Member ids and client metadata are dropped. No submissions, no git.
 * Exits 1 (writing nothing) if any entry fails, so a partial field is never reported as the field.
 */
import fs from 'node:fs';

const argv = process.argv.slice(2);
const arg = (k, d) => { const i = argv.indexOf(`--${k}`); return i >= 0 && argv[i + 1] != null ? argv[i + 1] : d; };
const BASE = 'https://gambit-api.fantasy.espn.com/apis/v1/challenges/college-football-bowl-mania-2026';
const GROUP = arg('group', '890119e5-b05a-414c-aa76-a0d96b60bf79');
const OURS = arg('entry', '75add5f0-f46f-11f1-a17c-2bbbf58149aa');
const cardPath = arg('card', 'data/pickem/cfb-bowl-mania-2026-card-s4f.json');
const FORMAT = 2; // confidence
const DIR = 'data/pickem/rip-field';

const sleep = (ms) => new Promise(r => setTimeout(r, ms));
async function get(url) {
  for (let t = 1; ; t++) {
    try {
      const r = await fetch(url, { headers: { accept: 'application/json' }, signal: AbortSignal.timeout(20000) });
      if (!r.ok) throw new Error(`HTTP ${r.status}`);
      return await r.json();
    } catch (e) { if (t >= 3) throw new Error(`${url}: ${e.message}`); await sleep(700 * t); }
  }
}
const now = new Date();
const ptStr = now.toLocaleString('sv-SE', { timeZone: 'America/Los_Angeles' }); // YYYY-MM-DD HH:MM:SS
const stamp = `${ptStr.slice(0, 10).replace(/-/g, '')}-${ptStr.slice(11, 16).replace(':', '')}pt`;
const ptOf = (ms) => new Date(ms).toLocaleString('sv-SE', { timeZone: 'America/Los_Angeles' }).slice(0, 16);

const [ch, grp] = await Promise.all([get(BASE), get(`${BASE}/groups/${GROUP}?view=chui_default_group`)]);
if (grp.entries.length !== grp.size) throw new Error(`group returned ${grp.entries.length} of ${grp.size} entries`);
const raw = [];
for (let i = 0; i < grp.entries.length; i += 4) {
  raw.push(...await Promise.all(grp.entries.slice(i, i + 4).map(e => get(`${BASE}/entries/${e.id}`))));
  await sleep(250);
}

// Game number n = the card's n, matched by team names (CFP later rounds by bowl name).
const nm = (s) => String(s).toLowerCase().replace(/[^a-z0-9]/g, '');
const card = fs.existsSync(cardPath) ? JSON.parse(fs.readFileSync(cardPath, 'utf8')).picks : [];
const props = [...ch.propositions].sort((a, b) => a.displayOrder - b.displayOrder || a.lockDate - b.lockDate);
const TBD_BOWL = { 33: 'fiesta', 38: 'cotton', 39: 'peach', 40: 'rose', 45: 'orange', 46: 'sugar', 47: 'national championship' };
const cardN = (p) => {
  const names = p.possibleOutcomes.map(o => nm(o.name));
  const c = card.find(x => names.length === 2 && names.every(k => x.matchup.split(' vs ').map(nm).includes(k)))
    || card.find(x => TBD_BOWL[x.n] && nm(p.description).includes(nm(TBD_BOWL[x.n])) && !/firstround/.test(nm(p.description)));
  return c?.n ?? null;
};
const games = props.map(p => ({
  n: cardN(p), prop_id: p.id, bowl: p.description, matchup: p.possibleOutcomes.map(o => o.name).join(' vs '), lock_pt: ptOf(p.lockDate),
  locked: p.lockDate <= now.getTime() || p.status !== 'OPEN', status: p.status,
  sides: p.possibleOutcomes.map(o => ({ id: o.id, name: o.name, ml: o.mappings?.find(m => m.type === 'BETTING_LINE')?.value ?? null,
    public_pct: Math.round(1000 * (o.choiceCounters?.find(k => k.scoringFormatId === FORMAT)?.percentage ?? 0)) / 10,
    score: o.score ?? null, won: (p.correctOutcomes || []).includes(o.id) })),
}));
const ns = games.map(g => g.n);
if (ns.some(n => n == null) || new Set(ns).size !== games.length) throw new Error(`game mapping failed: ${games.filter(g => g.n == null).map(g => g.matchup).join('; ') || 'duplicate n'}`);
games.sort((a, b) => a.n - b.n);
const byProp = new Map(games.map(g => [g.prop_id, g]));

const TOP = games.length;
const entries = raw.map((e, i) => {
  const ge = grp.entries[i], s = ge.score;
  const picks = {};
  for (const p of e.picks || []) {
    const g = byProp.get(p.propositionId); const o = p.outcomesPicked?.[0]; if (!g || !o) continue;
    picks[g.n] = { team: g.sides.find(x => x.id === o.outcomeId)?.name ?? '?', pts: p.confidenceScore, result: o.result };
  }
  const used = new Set(Object.values(picks).map(p => p.pts));
  const lockedMissing = games.filter(g => g.locked && !picks[g.n]).map(g => g.n);
  const calc = Object.values(picks).reduce((t, p) => t + (p.result === 'CORRECT' ? p.pts : 0), 0);
  return { id: e.id, name: ge.name, member: ge.member?.displayName ?? null, ours: e.id === OURS, rank: s.rank, score: s.overallScore, calc_score: calc,
    max: s.possiblePointsMax, remaining: s.possiblePointsMax - s.overallScore, wins: s.record.wins, losses: s.record.losses,
    chips_left: Array.from({ length: TOP }, (_, k) => TOP - k).filter(v => !used.has(v)), missing_locked: lockedMissing, picks };
}).sort((a, b) => b.score - a.score || b.max - a.max);
const me = entries.find(e => e.ours); if (!me) throw new Error('our entry is not in the group');

// Field split per locked game.
const split = games.filter(g => g.locked).map(g => {
  const sides = g.sides.map(x => { const on = entries.filter(e => e.picks[g.n]?.team === x.name);
    return { name: x.name, won: x.won, n: on.length, avg_pts: on.length ? Math.round(10 * on.reduce((t, e) => t + e.picks[g.n].pts, 0) / on.length) / 10 : null, public_pct: x.public_pct }; });
  const m = me.picks[g.n] || null, mine = sides.find(x => x.name === m?.team);
  // Field's average points earned (non-pickers count 0). Our net = ours - field average.
  const done = g.status === 'COMPLETE';
  const fieldAvg = done ? entries.reduce((t, e) => t + (e.picks[g.n]?.result === 'CORRECT' ? e.picks[g.n].pts : 0), 0) / entries.length : null;
  return { n: g.n, bowl: g.bowl, matchup: g.matchup, status: g.status, sides, ours: m, with_us: mine?.n ?? 0,
    net_vs_field: done ? Math.round(10 * ((m?.result === 'CORRECT' ? m.pts : 0) - fieldAvg)) / 10 : null };
});
const out = { source: BASE, captured_pt: ptStr, group: grp.groupSettings.name, size: grp.size, our_entry: OURS, games, entries, split };

const f1 = (x) => (x == null ? '-' : x);
const L = [`# RIP field: ${out.group}`, '', `Captured ${ptStr} PT by \`scripts/pickem/rip-field-capture.mjs\` (ESPN gambit-api, public). ${entries.length} entries. ESPN shows picks on locked games only. Nothing submitted.`, ''];
L.push('## Standings', '', '| Rank | Entry | Score | vs us | W-L | Points still live | Max | Biggest chips left | Missed locks |', '|---|---|---|---|---|---|---|---|---|');
for (const e of entries) L.push(`| ${e.rank} | ${e.ours ? `**${e.name} (us)**` : e.name.replace(/\|/g, '/')} | ${e.score} | ${e.score - me.score > 0 ? '+' : ''}${e.score - me.score} | ${e.wins}-${e.losses} | ${e.remaining} | ${e.max} | ${e.chips_left.slice(0, 6).join(', ')} | ${e.missing_locked.length || ''} |`);
L.push('', '## Locked games: field split', '', '| # | Game | Side A (n, avg pts) | Side B (n, avg pts) | Ours | With us | Net vs field avg |', '|---|---|---|---|---|---|---|');
for (const g of split) { const s = (x) => `${x.name}${x.won ? ' ✓' : ''} ${x.n} (${f1(x.avg_pts)})`;
  L.push(`| ${g.n} | ${g.bowl} | ${s(g.sides[0])} | ${s(g.sides[1])} | ${g.ours ? `${g.ours.team} ${g.ours.pts} ${g.ours.result}` : 'none'} | ${g.with_us}/${entries.length} | ${g.net_vs_field == null ? 'pending' : (g.net_vs_field > 0 ? '+' : '') + g.net_vs_field} |`); }
L.push('', '## Unlocked games: line and ESPN public % (confidence format, national)', '', '| # | Lock PT | Game | ML | Public % |', '|---|---|---|---|---|');
for (const g of games.filter(x => !x.locked)) L.push(`| ${g.n} | ${g.lock_pt.slice(5)} | ${g.matchup} | ${g.sides.map(x => f1(x.ml)).join(' / ')} | ${g.sides.map(x => x.public_pct).join(' / ')} |`);
const bad = entries.filter(e => e.calc_score !== e.score);
L.push('', `Check: scores rebuilt from picks match ESPN for ${entries.length - bad.length}/${entries.length} entries${bad.length ? ` (off: ${bad.map(e => `${e.name} ${e.calc_score} vs ${e.score}`).join('; ')})` : ''}.`);

if (!argv.includes('--dry')) {
  fs.mkdirSync(DIR, { recursive: true });
  const body = JSON.stringify(out, null, 1) + '\n';
  fs.writeFileSync(`${DIR}/rip-field-${stamp}.json`, body); fs.writeFileSync(`${DIR}/latest.json`, body);
  fs.writeFileSync('reports/cfb-bowls/rip-field-latest.md', L.join('\n') + '\n');
}
console.log(JSON.stringify({ captured_pt: ptStr, entries: entries.length, locked: split.length, us: { rank: me.rank, score: me.score, max: me.max }, leader: { name: entries[0].name, score: entries[0].score }, score_mismatches: bad.length }));
