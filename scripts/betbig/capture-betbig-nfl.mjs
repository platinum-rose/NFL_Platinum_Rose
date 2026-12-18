#!/usr/bin/env node
// betbig.ai NFL prop-picks PAPER-TRACK capture (read-only, guest endpoints; no sign-in, no form input, no saved angles).
// Andy approved 12/17 (teardown open question #5). Paper only: never feed into a proposal until 2-3 graded weeks are in.
//
//   node scripts/betbig/capture-betbig-nfl.mjs [--week N] [--label pre|kickoff|adhoc]
//
// Run on WINDOWS (the device_bash VM gets proxy 403 on betbig.ai). Cadence: one "pre" capture each week after TNF and
// before the first weekend kickoff, plus one "kickoff" re-capture ~45 min before the first post-TNF kickoff (list churn).
// Writes (stamp = America/Los_Angeles YYYY-MM-DD-HHMM):
//   data/betbig/nfl/<season>-wNN/raw/prop-picks-nfl-<stamp>-<label>.json        (/api/intel/prop-picks/nfl, untouched)
//   data/betbig/nfl/<season>-wNN/raw/research-weekly-nfl-<stamp>-<label>.json   (/api/nfl/research/weekly: movement pp + book count)
//   data/betbig/nfl/<season>-wNN/raw/captures.jsonl                              (one line per capture + churn vs previous)
//   data/betbig/nfl/<season>-wNN/ours/player-props-intel-<stamp>.json           (snapshot of our article props, if same week)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const SEASON = 2026;
const W1_TUESDAY = '2026-09-08'; // week boundary = Tuesday PT (W15 = Tue 12/15 .. Mon 12/21)
const BASE = 'https://betbig.ai';
const ENDPOINTS = { 'prop-picks-nfl': '/api/intel/prop-picks/nfl', 'research-weekly-nfl': '/api/nfl/research/weekly' };

const arg = (k, d) => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : d; };
const ptParts = (d = new Date()) => Object.fromEntries(new Intl.DateTimeFormat('en-US', {
  timeZone: 'America/Los_Angeles', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23',
}).formatToParts(d).map(p => [p.type, p.value]));
const p = ptParts();
const stamp = `${p.year}-${p.month}-${p.day}-${p.hour}${p.minute}`;
const inferWeek = () => Math.floor((Date.UTC(+p.year, +p.month - 1, +p.day) - Date.parse(W1_TUESDAY + 'T00:00:00Z')) / (7 * 864e5)) + 1;
const week = Number(arg('--week', inferWeek()));
const label = arg('--label', 'adhoc');
if (!['pre', 'kickoff', 'adhoc'].includes(label)) { console.error('label must be pre|kickoff|adhoc'); process.exit(2); }

const wdir = path.join(ROOT, 'data', 'betbig', 'nfl', `${SEASON}-w${String(week).padStart(2, '0')}`);
const raw = path.join(wdir, 'raw'); const ours = path.join(wdir, 'ours');
fs.mkdirSync(raw, { recursive: true }); fs.mkdirSync(ours, { recursive: true });

async function get(url) {
  for (let i = 0; i < 3; i++) {
    try {
      const r = await fetch(url, { headers: { 'User-Agent': 'Mozilla/5.0', Accept: 'application/json' } });
      const t = await r.text();
      if (!r.ok) throw new Error(`HTTP ${r.status}`);
      return { text: t, json: JSON.parse(t) };
    } catch (e) { if (i === 2) throw new Error(`${url}: ${e.message}`); await new Promise(s => setTimeout(s, 3000)); }
  }
}

const fetchedAt = new Date().toISOString();
const res = {};
for (const [name, ep] of Object.entries(ENDPOINTS)) {
  const { text, json } = await get(BASE + ep);
  const f = path.join(raw, `${name}-${stamp}-${label}.json`);
  fs.writeFileSync(f, text, 'utf8');
  res[name] = { file: path.relative(ROOT, f), json };
}
const pp = res['prop-picks-nfl'].json; const rw = res['research-weekly-nfl'].json;
if (!pp.picks || !Array.isArray(pp.picks.Over)) { console.error('prop-picks payload has no picks.Over - schema changed? raw saved, stopping'); process.exit(1); }
const ids = [...(pp.picks.Over || []), ...(pp.picks.Under || [])].map(x => x.id);
const cardIds = (rw.items || []).map(x => x.item?.id).filter(Boolean);

// churn vs the previous capture this week
const logf = path.join(raw, 'captures.jsonl');
const prev = fs.existsSync(logf) ? fs.readFileSync(logf, 'utf8').trim().split('\n').filter(Boolean).map(l => JSON.parse(l)).pop() : null;
const diff = (a = [], b = []) => ({ added: b.filter(x => !a.includes(x)), dropped: a.filter(x => !b.includes(x)) });
const rec = {
  stamp, label, fetchedAt, week, season: SEASON,
  propPicks: { file: res['prop-picks-nfl'].file, day: pp.day, generatedAt: pp.generatedAt, totalGames: pp.totalGames, pricedGames: pp.pricedGames,
    over: (pp.picks.Over || []).length, under: (pp.picks.Under || []).length, ids },
  weekly: { file: res['research-weekly-nfl'].file, generatedAt: rw.generatedAt, checkedGames: rw.checkedGames, items: cardIds.length, ids: cardIds },
  churn: prev ? { vs: prev.stamp, intel: diff(prev.propPicks?.ids, ids), card: diff(prev.weekly?.ids, cardIds) } : null,
};
fs.appendFileSync(logf, JSON.stringify(rec) + '\n', 'utf8');

// snapshot our article props (the -latest file is overwritten every week)
const ppi = path.join(ROOT, 'data', 'research-intel', 'review', 'player-props-intel-latest.json');
let ourSnap = 'skipped';
try {
  const d = JSON.parse(fs.readFileSync(ppi, 'utf8'));
  if (Number(d.week) === week) { const f = path.join(ours, `player-props-intel-${stamp}.json`); fs.copyFileSync(ppi, f); ourSnap = `${(d.props || []).length} props -> ${path.relative(ROOT, f)}`; }
  else ourSnap = `skipped (latest is week ${d.week})`;
} catch (e) { ourSnap = `skipped (${e.message})`; }

const started = [...(pp.picks.Over || []), ...(pp.picks.Under || [])].filter(x => x.start && Date.parse(x.start) <= Date.parse(fetchedAt));
console.log(`betbig W${week} ${label} ${stamp} PT | intel ${rec.propPicks.over}O/${rec.propPicks.under}U (day ${pp.day}, gen ${pp.generatedAt}, ${pp.pricedGames}/${pp.totalGames} games)`
  + ` | card ${cardIds.length} | already started (void): ${started.length}`);
if (rec.churn) console.log(`churn vs ${rec.churn.vs}: intel +${rec.churn.intel.added.length}/-${rec.churn.intel.dropped.length}, card +${rec.churn.card.added.length}/-${rec.churn.card.dropped.length}`);
console.log(`our article props: ${ourSnap}`);
