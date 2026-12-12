import { afterEach, describe, expect, it } from 'vitest';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const fixtures = [];
function fixture() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'nfl-usage-source-'));
  fixtures.push(dir);
  function write(p, text) {
    fs.mkdirSync(path.dirname(path.join(dir, p)), { recursive: true });
    fs.writeFileSync(path.join(dir, p), text);
  }
  write('package.json', '{"type":"module"}');
  write('agents/lib/billing-alert.js', 'export async function checkGeminiBillingLive() { throw new Error("unexpected paid probe"); }');
  write('src/lib/teams.js', 'export function getTeamAbbreviation(t) { return t; }');
  for (const name of ['weekly-synthesis-preflight.mjs', 'build-week-usage-locks.js']) {
    write('scripts/' + name, fs.readFileSync(path.join(root, 'scripts', name), 'utf8'));
  }
  const csv = 'season,season_type,week,team,position,player_display_name,attempts,carries,targets\n2026,REG,7,CHI,QB,Test Quarterback,33,5,0\n';
  write('data/vault-seed/nflverse/player_stats_weekly.csv', csv);
  const sourceTime = new Date(Date.now() - 150 * 3600000);
  fs.utimesSync(path.join(dir, 'data/vault-seed/nflverse/player_stats_weekly.csv'), sourceTime, sourceTime);
  return { dir, write, csv, sourceTime };
}
function run(dir, script, args = []) {
  return execFileSync(process.execPath, [path.join(dir, 'scripts', script), ...args], {
    encoding: 'utf8', timeout: 60000,
  });
}
function usageRow(dir) {
  return JSON.parse(run(dir, 'weekly-synthesis-preflight.mjs', ['--week', '8', '--no-fetch', '--json'])).rows
    .find(r => r.label === 'Usage trends (season)');
}
afterEach(() => {
  for (const dir of fixtures.splice(0)) {
    if (path.dirname(dir) !== path.resolve(os.tmpdir()) || !path.basename(dir).startsWith('nfl-usage-source-')) throw new Error('Unexpected fixture path');
    fs.rmSync(dir, { recursive: true, force: true });
  }
});

describe('usage source provenance and readiness', () => {
  it('retains source timestamp/hash across a rebuild and keeps the old input stale', () => {
    const f = fixture();
    run(f.dir, 'build-week-usage-locks.js', ['--season', '2026', '--week', '7']);
    const trend = JSON.parse(fs.readFileSync(path.join(f.dir, 'data/generated/player-usage-trends-2026.json'), 'utf8'));
    expect(new Date(trend.generated_at).getTime()).toBeGreaterThan(f.sourceTime.getTime());
    expect(Math.abs(Date.parse(trend.source_generated_at) - f.sourceTime.getTime())).toBeLessThan(2);
    expect(trend.source.sha256).toBe(createHash('sha256').update(f.csv).digest('hex'));
    expect(usageRow(f.dir)).toMatchObject({ status: 'STALE', age_h: 150 });
  }, 60000);

  it('rejects legacy rebuilt outputs that lack source provenance', () => {
    const f = fixture();
    f.write('data/generated/player-usage-trends-2026.json', JSON.stringify({ generated_at: new Date().toISOString(), last_updated_week: 7 }));
    expect(usageRow(f.dir)).toMatchObject({ status: 'STALE', age_h: 150 });
  }, 60000);

  it('accepts a current source after the usage output is rebuilt', () => {
    const f = fixture();
    const current = new Date();
    fs.utimesSync(path.join(f.dir, 'data/vault-seed/nflverse/player_stats_weekly.csv'), current, current);
    run(f.dir, 'build-week-usage-locks.js', ['--season', '2026', '--week', '7']);
    expect(usageRow(f.dir)).toMatchObject({ status: 'ok', age_h: 0 });
  }, 60000);
});
