#!/usr/bin/env node
// scripts/props/dkp-feed-redecode.mjs
// ==============================================================================
// Re-decode saved DraftKings Predictions event-feed captures with the CURRENT decoder.
// Reads raw/dkp-feed-<date>-<eventId>.network.json (written by dkp-event-feed-capture.mjs --keep-raw)
// and rewrites that date's per-game feed files plus the week master in data/generated/props/.
// Each file keeps its original capturedAt, so price_movement.py still sees the real capture time.
// No browser, no network. Use after a decoder fix (first use: 2026-12-15 scorebug-slider fix).
//
// Usage: node scripts/props/dkp-feed-redecode.mjs --date 2026-12-15 [--dry-run]
// ==============================================================================

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { decodeFeedResponses, validateEventCapture, summarizeRows } from './dkp-event-feed-capture.mjs';
import { writeFileAtomic } from './draftkings-prediction-dump-parse.mjs';

const OUT_DIR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..', 'data', 'generated', 'props');
const argv = process.argv.slice(2);
const arg = (k) => { const i = argv.indexOf(k); return i > -1 ? argv[i + 1] : null; };
const date = arg('--date');
const dry = argv.includes('--dry-run');
if (!/^\d{4}-\d{2}-\d{2}$/.test(date || '')) {
  console.error('Usage: node scripts/props/dkp-feed-redecode.mjs --date YYYY-MM-DD [--dry-run]');
  process.exit(2);
}

const perGame = new RegExp(`^draftkings-predictions-feed-${date}-[a-z0-9]+-at-[a-z0-9]+\\.json$`);
const files = fs.readdirSync(OUT_DIR).filter(f => perGame.test(f)).sort();
if (!files.length) { console.error(`No per-game feed files for ${date} in ${OUT_DIR}`); process.exit(1); }

const games = [];
let missing = 0;
for (const f of files) {
  const old = JSON.parse(fs.readFileSync(path.join(OUT_DIR, f), 'utf8'));
  const id = old.event?.eventId;
  const rawName = `dkp-feed-${date}-${id}.network.json`;
  const rawPath = path.join(OUT_DIR, 'raw', rawName);
  if (!id || !fs.existsSync(rawPath)) {
    console.log(`${f}: no raw capture (raw/${rawName}) - left as is`);
    missing++; games.push(old); continue;
  }
  const { responses } = JSON.parse(fs.readFileSync(rawPath, 'utf8'));
  const decoded = decodeFeedResponses(responses, String(id));
  const gate = validateEventCapture(decoded);
  const out = {
    ...old,
    event: decoded.event,
    gate,
    diagnostics: { ...(old.diagnostics || {}), foreignSelectionsDropped: decoded.foreignSelections },
    summary: { rows: decoded.rows.length, by_market: summarizeRows(decoded.rows) },
    rows: decoded.rows,
    redecoded: { at: new Date().toISOString(), from: `raw/${rawName}`, rowsBefore: (old.rows || []).length },
  };
  console.log(`${decoded.event.away}@${decoded.event.home}: ${out.redecoded.rowsBefore} -> ${decoded.rows.length} rows `
    + `(${decoded.foreignSelections} other-event selections dropped), gate ${gate.pass ? 'PASS' : 'FAIL - ' + gate.defects.join('; ')}`);
  games.push(out);
  if (!dry) writeFileAtomic(path.join(OUT_DIR, f), JSON.stringify(out, null, 2));
}

const weeks = [...new Set(games.map(g => g.week).filter(Boolean))];
if (weeks.length !== 1) { console.error(`Expected one week across the ${date} files, got: ${weeks.join(',') || 'none'}; master not written.`); process.exit(1); }
const week = weeks[0];
const masterName = `draftkings-predictions-feed-${date}-week${week}.json`;
const masterPath = path.join(OUT_DIR, masterName);
const oldMaster = fs.existsSync(masterPath) ? JSON.parse(fs.readFileSync(masterPath, 'utf8')) : null;
const passed = games.filter(g => g.gate?.pass);
const master = {
  schema: 'draftkings_predictions_feed_master_v1', book: 'DKP',
  capturedAt: oldMaster?.capturedAt || passed.map(g => g.capturedAt).sort().pop() || new Date().toISOString(),
  date, week,
  games: passed.map(g => ({ eventId: g.event.eventId, away: g.event.away, home: g.event.home, start: g.event.start, rows: g.summary.rows })),
  rows: passed.flatMap(g => g.rows.map(r => ({ ...r, game: `${g.event.away}@${g.event.home}`, eventId: g.event.eventId }))),
  redecoded: { at: new Date().toISOString(), gamesBefore: oldMaster?.games?.length ?? null, rowsBefore: oldMaster?.rows?.length ?? null },
};
console.log(`\nMaster ${masterName}: ${master.redecoded.gamesBefore ?? '-'} -> ${passed.length} game(s), `
  + `${master.redecoded.rowsBefore ?? '-'} -> ${master.rows.length} rows${dry ? ' (dry run, nothing written)' : ''}.`);
if (missing) console.warn(`${missing} game file(s) had no raw capture and were kept unchanged.`);
if (!dry && passed.length) writeFileAtomic(masterPath, JSON.stringify(master));
