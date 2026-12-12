#!/usr/bin/env node
/**
 * Derive reference-only Super Bowl exacta fair prices from one complete AFC
 * conference board and one complete NFC conference board.
 *
 * The raw product is retained for auditing.  The fair price normalizes each
 * conference board independently to remove its displayed overround, then
 * multiplies the two no-vig conference probabilities.  Conference winners are
 * treated as independent for this pricing reference; this is not an executable
 * quote, a wager recommendation, or a portfolio mutation.
 *
 * Usage:
 *   node scripts/build-implied-superbowl-exacta-prices.mjs \
 *     --input data/futures-imports/circa-YYYY-MM-DD-conference-screenshots.json \
 *     --out data/futures-imports/circa-YYYY-MM-DD-implied-superbowl-exacta-fair-prices.json
 */
import { readFile, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const args = process.argv.slice(2);
const arg = (name) => {
  const i = args.indexOf(name);
  return i >= 0 ? args[i + 1] : null;
};
const inputArg = arg('--input');
const outputArg = arg('--out');
if (!inputArg || !outputArg) {
  throw new Error('Usage: --input <conference snapshot.json> --out <implied exacta fair prices.json>');
}

const inputPath = path.resolve(ROOT, inputArg);
const outputPath = path.resolve(ROOT, outputArg);
const rows = JSON.parse(await readFile(inputPath, 'utf8'));
if (!Array.isArray(rows)) throw new Error('Input must be an array of normalized futures rows.');

const implied = (odds) => odds > 0 ? 100 / (odds + 100) : -odds / (-odds + 100);
const toAmerican = (probability) => {
  if (!(probability > 0 && probability < 1)) throw new Error(`Invalid probability: ${probability}`);
  return probability < 0.5
    ? Math.round(100 * (1 - probability) / probability)
    : -Math.round(100 * probability / (1 - probability));
};
const rounded = (value, digits = 8) => Number(value.toFixed(digits));
const sourcePath = path.relative(ROOT, inputPath).replaceAll('\\', '/');

const conferences = {};
for (const marketType of ['conference_afc', 'conference_nfc']) {
  const board = rows.filter((row) => row.market_type === marketType);
  const seen = new Set();
  if (board.length !== 16) throw new Error(`${marketType} requires exactly 16 rows; found ${board.length}.`);
  for (const row of board) {
    if (!row.team || !Number.isFinite(Number(row.odds)) || Number(row.odds) === 0) {
      throw new Error(`${marketType} has a row without a team and non-zero American odds.`);
    }
    if (seen.has(row.team)) throw new Error(`${marketType} duplicates ${row.team}.`);
    seen.add(row.team);
  }
  const overround = board.reduce((sum, row) => sum + implied(Number(row.odds)), 0);
  conferences[marketType] = {
    overround: rounded(overround, 6),
    rows: board.map((row) => ({
      team: row.team,
      odds: Number(row.odds),
      displayed_implied_probability: rounded(implied(Number(row.odds))),
      no_vig_conference_probability: rounded(implied(Number(row.odds)) / overround),
    })),
  };
}

const exactas = [];
for (const nfc of conferences.conference_nfc.rows) {
  for (const afc of conferences.conference_afc.rows) {
    const rawProbability = nfc.displayed_implied_probability * afc.displayed_implied_probability;
    const fairProbability = nfc.no_vig_conference_probability * afc.no_vig_conference_probability;
    exactas.push({
      nfc_team: nfc.team,
      afc_team: afc.team,
      matchup: `${nfc.team} vs ${afc.team}`,
      raw_product_implied_probability: rounded(rawProbability),
      raw_product_american_price: toAmerican(rawProbability),
      no_vig_fair_implied_probability: rounded(fairProbability),
      no_vig_fair_american_price: toAmerican(fairProbability),
    });
  }
}

const snapshotTimes = [...new Set(rows.map((row) => row.snapshot_time).filter(Boolean))].sort();
const output = {
  schema: 'implied_superbowl_exacta_fair_prices_v1',
  generated_at: new Date().toISOString(),
  reference_only: true,
  source: {
    conference_snapshot: sourcePath,
    snapshot_times: snapshotTimes,
    book: rows[0]?.book || null,
    rows: rows.length,
  },
  method: {
    raw_product: '(1 + NFC American odds / 100) × (1 + AFC American odds / 100) − 1; retains both conference boards\' vig.',
    fair_price: 'Normalize displayed implied probabilities within each conference board, then multiply AFC and NFC no-vig probabilities.',
    assumption: 'AFC and NFC conference outcomes are modeled as independent. This is a pricing reference, not a posted exacta market.',
    execution: 'Neither the raw product nor the no-vig fair price is an executable sportsbook quote or a recommendation.',
  },
  conference_boards: conferences,
  exactas,
};

await writeFile(outputPath, `${JSON.stringify(output, null, 2)}\n`, 'utf8');
console.log(`Wrote ${path.relative(ROOT, outputPath)}: ${exactas.length} implied exactas from 16 AFC × 16 NFC teams.`);
