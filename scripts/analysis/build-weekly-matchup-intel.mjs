#!/usr/bin/env node
// Weekly matchup-intel staging page (generalizes the hand-built WEEK14_MATCHUP_INTEL.md).
// Data only: dossier baselines, QB/availability flags, secondary-matchup tiers, market win probabilities.
// No picks, no card. Every named player (QBs, secondary targets) is roster-gated against the ESPN snapshot.
// Usage: node scripts/analysis/build-weekly-matchup-intel.mjs --week 15 [--season 2026] [--pickem-plan path]
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const arg = (n, d = null) => { const i = process.argv.indexOf(n); return i !== -1 ? process.argv[i + 1] : d; };
const WEEK = Number(arg('--week')); const SEASON = Number(arg('--season', 2026));
if (!WEEK) { console.error('--week required'); process.exit(2); }
const WW = String(WEEK).padStart(2, '0');
const J = (p) => JSON.parse(fs.readFileSync(path.join(ROOT, p), 'utf8'));
const has = (p) => fs.existsSync(path.join(ROOT, p));

const dossierDir = `data/generated/team-dossiers/${SEASON}-w${WW}/matchups`;
const secPath = `data/secondary-matchups/secondary-matchup-vulnerability-${SEASON}-w${WW}.json`;
const planPath = arg('--pickem-plan', `data/pickem/plan-${SEASON}-w${WW}.json`);
const rosterPath = 'data/nfl-rosters/espn-full-rosters-latest.json';
const outDir = `reports/analysis/week${WEEK}-intel`;
const outMd = `${outDir}/WEEK${WEEK}_MATCHUP_INTEL.md`;

const schedule = J('public/schedule.json').filter((g) => g.week === WEEK && (g.season ?? SEASON) === SEASON)
  .sort((a, b) => a.kickoff_utc.localeCompare(b.kickoff_utc));
const roster = J(rosterPath);
const norm = (n) => n.normalize('NFKD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[.'’]/g, '')
  .replace(/\b(jr|sr|ii|iii|iv|v)\b/g, '').replace(/\s+/g, ' ').trim();
const idx = new Map();
for (const [name, recs] of Object.entries(roster.players)) { const k = norm(name); idx.set(k, [...(idx.get(k) || []), ...recs]); }
const TEAMFIX = { WAS: 'WSH', LA: 'LAR' };
const gate = []; // {name, team, ok, detail}
function gated(name, team) {
  const recs = idx.get(norm(name)) || []; const t = TEAMFIX[team] || team;
  const ok = recs.some((r) => r.team === t);
  gate.push({ name, team, ok, detail: ok ? 'on roster' : (recs.map((r) => r.team).join('/') || 'not on roster') });
  return ok ? name : `${name} (ROSTER GATE FAIL)`;
}
const pt = (iso) => new Date(iso).toLocaleString('en-US', { timeZone: 'America/Los_Angeles', weekday: 'short', month: 'numeric', day: 'numeric', hour: 'numeric', minute: '2-digit' });
const f3 = (x) => (x === null || x === undefined ? 'n/a' : Number(x).toFixed(3));
const f1 = (x) => (x === null || x === undefined ? 'n/a' : Number(x).toFixed(1));

const sec = has(secPath) ? J(secPath) : null;
const plan = has(planPath) ? J(planPath) : null;
const rows = []; const avail = []; const missing = []; let asOf = null; let ftnThrough = new Set(); let through = new Set();
for (const g of schedule) {
  const key = `${g.visitor}@${g.home}`; const p = `${dossierDir}/${key}.json`;
  if (!has(p)) { missing.push(key); continue; }
  const d = J(p); const a = d.side_by_side.away; const h = d.side_by_side.home; const av = d.availability || {};
  asOf = asOf || av.as_of;
  for (const s of ['away', 'home']) { const fr = d.freshness?.[s] || {}; if (fr.ftn) ftnThrough.add(fr.ftn.through_week); if (fr.efficiency_nflverse) through.add(fr.efficiency_nflverse.through_week); }
  const link = `[dossier](../../../${p})`;
  rows.push(`| ${key} | ${pt(g.kickoff_utc)} | ${a.record} / ${h.record} | ${f1(a.ppg)} / ${f1(h.ppg)} | ${f1(a.papg)} / ${f1(h.papg)} | ${f3(a.off_epa_per_play)} / ${f3(h.off_epa_per_play)} | ${f3(a.def_epa_per_play)} / ${f3(h.def_epa_per_play)} | ${f1(a.srs)} / ${f1(h.srs)} | ${link} |`);
  const q = (s) => { const x = av[s] || {}; const qb = x.qb || {}; const name = qb.espn_starter ? gated(qb.espn_starter, s === 'away' ? g.visitor : g.home) : 'n/a';
    return `${name}${qb.flag && qb.flag !== 'ok' ? ` **${qb.flag}**` : ''}`; };
  const cnt = (s) => { const x = av[s] || {}; return `${(x.out_ir || []).length} / ${(x.questionable_doubtful || []).length}`; };
  const risk = (s) => { const x = av[s] || {}; return [x.ol_risk && x.ol_risk !== 'none' ? `OL ${x.ol_risk}` : '', x.dl_risk && x.dl_risk !== 'none' ? `DL ${x.dl_risk}` : ''].filter(Boolean).join(', ') || '-'; };
  avail.push(`| ${key} | ${q('away')} | ${q('home')} | ${cnt('away')} | ${cnt('home')} | ${risk('away')} | ${risk('home')} |`);
}

const L = [];
L.push(`# Week ${WEEK} matchup intelligence staging`, '');
L.push(`Generated ${pt(new Date().toISOString())} PT by scripts/analysis/build-weekly-matchup-intel.mjs. Schedule source is public/schedule.json (${schedule.length} games). Season baselines come from the Week ${WEEK} team dossiers (completed data through Week ${[...through].join('/') || 'n/a'}). Each pair is away / home. Data only: no picks, no card. Market numbers are non-executable until the exact row is freshly verified.`, '');
L.push('## Season baselines', '');
L.push('| Matchup | Kickoff (PT) | Record | PPG | Points allowed | Off EPA/play | Def EPA/play (lower = better) | SRS | Source |', '| --- | --- | --- | --- | --- | --- | --- | --- | --- |', ...rows, '');
if (missing.length) L.push(`Missing dossiers: ${missing.join(', ')}.`, '');
L.push('## Quarterbacks and availability', '');
L.push(`ESPN starter per team dossier; AMBIGUOUS = ESPN status unresolved (re-verify after the Wed/Thu practice reports). Counts are OUT-IR / Q-D entries. Availability as of: ESPN status ${asOf?.espn_status || 'n/a'}, projected starters ${asOf?.projected_starters || 'n/a'}, roster snapshot ${asOf?.roster_snapshot || 'n/a'}.`, '');
L.push('| Matchup | Away QB | Home QB | Away OUT-IR / Q-D | Home OUT-IR / Q-D | Away line risk | Home line risk |', '| --- | --- | --- | --- | --- | --- | --- |', ...avail, '');
if (sec) {
  const tiers = sec.matchups.filter((m) => ['high', 'medium'].includes(m.vulnerability_tier)).sort((a, b) => b.severity_score - a.severity_score);
  L.push('## Secondary matchup vulnerability (high / medium)', '');
  L.push(`${tiers.length} of ${sec.matchups.length} offense-vs-secondary pairings rate medium or high (snapshot ${sec.meta.generated_at}). Manual review required; none is a pick. Full detail: [secondary-matchup-vulnerability-${SEASON}-w${WW}.md](../../../docs/secondary-matchups/secondary-matchup-vulnerability-${SEASON}-w${WW}.md).`, '');
  L.push('| Offense vs defense | Tier | Severity | Secondary absences | Top targets (roster-gated) | Weakness tags |', '| --- | --- | --- | --- | --- | --- |');
  for (const m of tiers) {
    const tg = (m.target_receivers || []).slice(0, 2).map((r) => gated(r.player_name, r.team)).join(', ') || '-';
    L.push(`| ${m.offense_team} vs ${m.defense_team} | ${m.vulnerability_tier} | ${m.severity_score} | ${(m.secondary_absences || []).length} | ${tg} | ${(m.weakness_tags || []).slice(0, 4).join(', ')} |`);
  }
  L.push('');
}
if (plan) {
  L.push('## Market win probabilities (de-vigged)', '');
  L.push(`From ${path.basename(planPath)} (odds as of ${plan.odds_as_of}; ${plan.source}). Favorite probability only; pick'em confidence assignments live in the plan file and are not reproduced here.`, '');
  L.push('| Matchup | Favorite | P(fav) | Books |', '| --- | --- | --- | --- |');
  for (const g of [...plan.games].sort((a, b) => b.p_fav - a.p_fav)) L.push(`| ${g.away}@${g.home} | ${g.fav} | ${(g.p_fav * 100).toFixed(1)}% | ${(g.book_names || []).join(', ')}${(g.stale_books || []).length ? ` (stale: ${g.stale_books.join(', ')})` : ''} |`);
  L.push('');
}
const fails = gate.filter((x) => !x.ok);
L.push('## Freshness and gates', '');
L.push(`- Roster gate (${rosterPath}, generated ${roster.generated_at}): ${gate.length} named players checked, ${fails.length} fail${fails.length ? `: ${fails.map((x) => `${x.name} ${x.team} -> ${x.detail}`).join('; ')}` : ''}.`);
L.push(`- FTN context in dossiers is through Week ${[...ftnThrough].join('/') || 'n/a'} (stale flag where older than the nflverse inputs).`);
L.push('- Injury designations change through Friday; QB flags and Q-D counts are a Tuesday-night snapshot.', '');
fs.mkdirSync(path.join(ROOT, outDir), { recursive: true });
fs.writeFileSync(path.join(ROOT, outMd), L.join('\n'));
console.log(`Wrote ${outMd}: ${rows.length} matchups, ${avail.length} availability rows, roster gate ${gate.length - fails.length}/${gate.length} pass${missing.length ? `, MISSING ${missing.join(',')}` : ''}`);
process.exit(fails.length ? 1 : 0);
