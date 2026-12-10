#!/usr/bin/env node
// scripts/props/bol-pregate-to-movement.mjs
// 2026-12-10 (Claude, Andy OK'd): backfill movement-only snapshots from BetOnline pre-gate raw dumps.
// Re-parses each betonline-live-<date>-week<N>.pregate.raw.txt with the production parser and re-runs the production
// acceptance gate. If the ONLY failure is the 500-row depth floor (full matchup coverage, zero bad rows), it writes
// betonline-movement-<date>-week<N>.json for scripts/odds/price_movement.py. Anything else is reported and skipped.
// usage: node scripts/props/bol-pregate-to-movement.mjs --week 14
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { parseBetOnlineDump } from './betonline-prop-dump-parse.mjs';
import { validateAcceptanceGate, writeMovementSnapshot } from './cron-bol-scrape.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const i = process.argv.indexOf('--week'); const week = i > -1 ? Number(process.argv[i + 1]) : null;
if (!week) { console.error('usage: --week N'); process.exit(2); }
const dir = path.join(ROOT, 'data', 'generated', 'props');
const files = fs.readdirSync(dir).filter((f) => new RegExp(`^betonline-live-(\\d{4}-\\d{2}-\\d{2})-week${week}\\.pregate\\.raw\\.txt$`).test(f)).sort();
for (const f of files) {
  const date = f.match(/(\d{4}-\d{2}-\d{2})/)[1];
  const raw = fs.readFileSync(path.join(dir, f), 'utf8');
  const targetGames = raw.split('\n').filter((l) => l.startsWith('EVENT|'));  // the capture's own matchup list
  const { events, allRows, masterPayload } = parseBetOnlineDump(raw, date, week);
  const gate = validateAcceptanceGate({ targetGames, events, allRows, masterPayload });
  const depthOnly = !gate.passed && gate.errors.every((e) => e.startsWith('Row count below minimum threshold'));
  console.log(`${f}: games=${events.length}/${targetGames.length} rows=${allRows.length} ${gate.passed ? 'PASSED (use the normal master file)' : gate.errors.join(' | ')}`);
  if (depthOnly) writeMovementSnapshot(masterPayload, date, week, gate.errors);
}
