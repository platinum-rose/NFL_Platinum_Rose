#!/usr/bin/env node
// scripts/ftn-stats-iq-capture.mjs
// ==============================================================================
// FTN Stats iQ weekly capture in one command: API capture -> source-evidence folder -> GP check ->
// weekly synthesis context. Promoted from the 12/15 manual chain (scratch/ftn-cdp-eval.cjs +
// scratch/ftn-capture-w15.js, scripts/ftn-api-to-export.py, scripts/normalize-ftn-export.py,
// scripts/build-ftn-stats-weekly-context.js); the committed helpers stay the building blocks.
//
//  1. Capture  FTN's own table API (stats.ftnfantasy.com/api/v1/stats/categories/<cat>/tables/<sub>, page=N
//              paging), fetched inside a signed-in stats.ftnfantasy.com tab of the CDP Chrome (port 9223)
//              via Runtime.evaluate. Read-only GETs (Download CSV is locked for Andy's tier).
//              --from-bundle replays a saved bundle instead (no browser).
//  2. Rebuild  the 39 CSV exports with ftn-api-to-export.py (labels/formats from a reference raw export),
//              after dropping the locked API-only columns in DROP_KEYS; then normalize-ftn-export.py.
//  3. GP check every team's FTN games played (team offense + defense overview) must reach its completed
//              games in public/schedule.json for weeks <= --through-week (default week-1). Completed =
//              kickoff 4.5+ h before the capture, or status post. Fails e.g. before FTN ingests MNF.
//  4. Write    pass: <out-dir> (raw/ bundle + exports, stats-iq-*.csv, capture-manifest.json), then the
//              context (default ...-context-latest.json). Fail: <out-dir>-incomplete (outside the
//              *-ftn-stats-iq glob), no context, exit 3. --allow-incomplete also builds --context-out
//              (never the latest context), as in the 12/15 preMNF sensitivity run.
//  --dry-run   the same pipeline (live capture included unless --from-bundle) in a temp folder; nothing
//              is written to <out-dir> or to any context file.
//
// Usage:
//   node scripts/ftn-stats-iq-capture.mjs --week 15 --dry-run
//   node scripts/ftn-stats-iq-capture.mjs --week 15
//   node scripts/ftn-stats-iq-capture.mjs --week 15 --dry-run --from-bundle <dir>/raw/ftn-stats-iq-api-bundle.json
// Flags: --out-dir DIR (default data/research-intel/source-evidence/<PT date>-ftn-stats-iq)
//        --ref-dir DIR (default newest source-evidence/<date>-ftn-stats-iq/raw)  --port 9223  --tab <id prefix>
//        --through-week N  --context-out FILE  --allow-incomplete  --season 2026
// Exit: 0 ok, 1 error (incl. 5-row preview tables = expired FTN token: reload the tab), 2 usage, 3 GP check failed.
// ==============================================================================

import crypto from 'node:crypto';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const EVIDENCE = path.join(ROOT, 'data', 'research-intel', 'source-evidence');
const LATEST_CONTEXT = path.join(ROOT, 'data', 'research-intel', 'review', 'ftn-stats-iq-weekly-synthesis-context-latest.json');
const SCHEDULE = path.join(ROOT, 'public', 'schedule.json');
const BUNDLE_NAME = 'ftn-stats-iq-api-bundle.json';

export const TABLES = [
  'coverage_air-yards', 'coverage_analytics', 'coverage_overview', 'pass-protection_analytics', 'pass-protection_overview',
  'pass-rush_analytics', 'pass-rush_overview', 'passing_air-yards', 'passing_analytics', 'passing_efficiency',
  'passing_overview', 'passing_pressure', 'receiving_air-yards', 'receiving_analytics', 'receiving_coverage-quality',
  'receiving_coverage-types', 'receiving_efficiency', 'receiving_overview', 'receiving_usage',
  'rush-defense_defensive-personnel', 'rush-defense_efficiency', 'rush-defense_overview', 'rushing_analytics',
  'rushing_efficiency', 'rushing_overview', 'rushing_usage', 'team-defense_coverage', 'team-defense_efficiency',
  'team-defense_overview', 'team-defense_pass-rush', 'team-defense_passing-analytics', 'team-defense_rush-analytics',
  'team-offense_efficiency', 'team-offense_overview', 'team-offense_pass-protection', 'team-offense_passing-analytics',
  'team-offense_rushing-analytics', 'team-offense_tempo', 'team-offense_tendencies',
];
// API columns with no column in the reference export (locked premium metrics, Dec 2026). Dropped before the
// positional key->label mapping, and only while they carry no values.
export const DROP_KEYS = { receiving_analytics: ['nfl.receiving.target_dvoa'] };
const GP_KEYS = [['team-offense_overview', 'nfl.team_offense.games'], ['team-defense_overview', 'nfl.team_defense.games']];

const argv = process.argv.slice(2);
const has = (k) => argv.includes(k);
const arg = (k, d = null) => { const i = argv.indexOf(k); return i > -1 && argv[i + 1] != null && !argv[i + 1].startsWith('--') ? argv[i + 1] : d; };
const rel = (p) => path.relative(ROOT, p).split(path.sep).join('/');
const ptDate = (d) => new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Los_Angeles' }).format(d);
const ptDay = (d) => new Intl.DateTimeFormat('en-US', { timeZone: 'America/Los_Angeles', weekday: 'short', month: 'numeric', day: 'numeric' }).format(d);
const sha256 = (f) => crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
function usage(msg) {
  console.error(`${msg}\nUsage: node scripts/ftn-stats-iq-capture.mjs --week N [--dry-run] [--from-bundle FILE] [--out-dir DIR] [--ref-dir DIR]`
    + ' [--port 9223] [--tab ID] [--through-week N] [--context-out FILE] [--allow-incomplete] [--season 2026]');
  process.exit(2);
}
function parseCsvLine(s) {
  const out = []; let cur = ''; let q = false;
  for (let i = 0; i < s.length; i++) {
    const c = s[i];
    if (q) { if (c === '"' && s[i + 1] === '"') { cur += '"'; i++; } else if (c === '"') q = false; else cur += c; }
    else if (c === '"') q = true; else if (c === ',') { out.push(cur); cur = ''; } else cur += c;
  }
  out.push(cur); return out;
}
function findPython() {
  const la = process.env.LOCALAPPDATA;
  const candidates = [process.env.PYTHON && [process.env.PYTHON], ['python3'], ['python'], ['py', '-3'],
    la && [path.join(la, 'Python', 'pythoncore-3.14-64', 'python.exe')], la && [path.join(la, 'Python', 'bin', 'python.exe')]].filter(Boolean);
  for (const c of candidates) {
    const r = spawnSync(c[0], [...c.slice(1), '-c', 'import sys; print(sys.version_info[0])'], { encoding: 'utf8', timeout: 20000 });
    if (r.status === 0 && (r.stdout || '').trim() === '3') return c;
  }
  throw new Error('No Python 3 found. Set PYTHON=<path to python.exe>.');
}
function run(cmd, args, label) {
  const r = spawnSync(cmd, args, { cwd: ROOT, encoding: 'utf8', maxBuffer: 64 * 1024 * 1024, env: { ...process.env, PYTHONIOENCODING: 'utf-8' } });
  const out = `${r.stdout || ''}${r.stderr || ''}`.trim();
  if (r.status !== 0) throw new Error(`${label} failed (exit ${r.status ?? r.error?.code}): ${out.slice(-600)}`);
  return out;
}

function captureExpression(season) {
  const source = `stats.ftnfantasy.com /api/v1/stats/categories/{cat}/tables/{sub}?season=${season}&seasonType=REG&pageSize=500`
    + ' (&qualified=true for player tables; team tables unfiltered); signed-in session in the CDP Chrome via Runtime.evaluate'
    + ' (scripts/ftn-stats-iq-capture.mjs; Download CSV locked for this tier)';
  return `(async()=>{const K=${JSON.stringify(TABLES)};const out={captured_at:new Date().toISOString(),source:${JSON.stringify(source)},tables:{}};
for(const k of K){const i=k.indexOf('_');const cat=k.slice(0,i),sub=k.slice(i+1);let u='/api/v1/stats/categories/'+cat+'/tables/'+sub+'?season=${season}&seasonType=REG&pageSize=500';if(!cat.startsWith('team-'))u+='&qualified=true';
try{let rows=[],d={},st=null;for(let p=1;p<=10;p++){const r=await fetch(u+'&page='+p,{credentials:'include'});if(!r.ok){st='HTTP '+r.status;break}const j=await r.json();const dd=j.data||{};if(p===1)d=dd;const rr=dd.rows||[];rows=rows.concat(rr);if(rr.length<500)break}const ca=d.columnAccess||{};
out.tables[k]={columnKeys:d.columnKeys||[],locked:Object.keys(ca).filter(c=>ca[c]&&ca[c].allowed===false),totalRows:rows.length,rows:rows,err:st};}
catch(e){out.tables[k]={columnKeys:[],locked:[],totalRows:0,rows:[],err:String(e)}}}
return JSON.stringify(out);})()`;
}
async function cdpCapture(port, tabPrefix, season) {
  let tabs;
  try { tabs = await (await fetch(`http://localhost:${port}/json/list`)).json(); }
  catch { throw new Error(`No Chrome DevTools on port ${port}: start the FTN Chrome (9223) signed in to stats.ftnfantasy.com.`); }
  const onStats = (u) => /^https:\/\/stats\.ftnfantasy\.com\//.test(u || '');
  const tab = tabs.find((t) => t.type === 'page' && (tabPrefix ? t.id.startsWith(tabPrefix) : onStats(t.url)));
  if (!tab) throw new Error(`No ${tabPrefix ? `tab ${tabPrefix}` : 'stats.ftnfantasy.com tab'} on port ${port}: open https://stats.ftnfantasy.com/ (signed in) in that Chrome.`);
  if (!onStats(tab.url)) throw new Error(`Tab ${tab.id} is on ${tab.url}; the API calls need a stats.ftnfantasy.com page.`);
  const WS = globalThis.WebSocket ?? (await import('ws')).default;
  const ws = new WS(tab.webSocketDebuggerUrl);
  await new Promise((resolve, reject) => { ws.onopen = resolve; ws.onerror = () => reject(new Error('CDP websocket failed to open')); });
  const value = await new Promise((resolve, reject) => {
    ws.onmessage = (m) => {
      const d = JSON.parse(typeof m.data === 'string' ? m.data : m.data.toString());
      if (d.id !== 1) return;
      ws.close();
      const r = d.result?.result;
      if (d.error || d.result?.exceptionDetails || typeof r?.value !== 'string') {
        reject(new Error(`Runtime.evaluate failed: ${JSON.stringify(d.error || d.result?.exceptionDetails || r).slice(0, 300)}`));
      } else resolve(r.value);
    };
    ws.send(JSON.stringify({ id: 1, method: 'Runtime.evaluate', params: { expression: captureExpression(season), awaitPromise: true, returnByValue: true, timeout: 600000 } }));
  });
  return { bundle: JSON.parse(value), tabUrl: tab.url };
}

export function validateBundle(B) {
  const problems = [];
  for (const k of TABLES) {
    const t = B?.tables?.[k];
    if (!t) problems.push(`${k}: missing`);
    else if (t.err) problems.push(`${k}: ${t.err}`);
    else if (!t.totalRows || !t.rows?.length) problems.push(`${k}: 0 rows`);
  }
  // An expired FTN access token makes the API serve the anonymous preview (5 rows per table, no lock flags):
  // the team tables must cover the whole league.
  const short = GP_KEYS.map(([k]) => [k, B?.tables?.[k]?.rows?.length ?? 0]).filter(([, n]) => n < 32);
  if (short.length) problems.unshift(`preview tables (${short.map(([k, n]) => `${k} ${n}/32 rows`).join(', ')}): FTN session token likely expired - reload the stats.ftnfantasy.com tab in the 9223 Chrome and rerun`);
  return problems;
}
export function dropLockedKeys(B) {
  const tables = { ...B.tables }; const dropped = [];
  for (const [table, keys] of Object.entries(DROP_KEYS)) {
    for (const key of keys) {
      const t = tables[table];
      if (!t || !t.columnKeys.includes(key)) continue;
      if (t.rows.some((r) => typeof r[key] === 'number')) {
        throw new Error(`${table}: ${key} now carries values (unlocked?) - refresh the reference export (--ref-dir) instead of dropping it`);
      }
      tables[table] = { ...t, columnKeys: t.columnKeys.filter((c) => c !== key) };
      dropped.push(`${table}:${key}`);
    }
  }
  return { bundle: { ...B, tables }, dropped };
}
export function gpCheck(B, schedule, { season, throughWeek }) {
  const cutoff = Date.parse(B.captured_at);
  const nameToAbbr = new Map(); const done = new Map(); const gamesByTeam = new Map();
  for (const g of schedule) {
    if (Number(g.season) !== season || Number(g.season_type) !== 2) continue;
    if (g.visitorName) nameToAbbr.set(g.visitorName, g.visitor);
    if (g.homeName) nameToAbbr.set(g.homeName, g.home);
    if (Number(g.week) > throughWeek) continue;
    const kick = Date.parse(g.kickoff_utc);
    if (!(kick <= cutoff - 4.5 * 3600e3 || (g.status === 'post' && kick <= cutoff))) continue;
    for (const t of [g.visitor, g.home]) {
      done.set(t, (done.get(t) || 0) + 1);
      gamesByTeam.set(t, [...(gamesByTeam.get(t) || []), g]);
    }
  }
  const ftn = new Map(); const unmapped = new Set();
  for (const [table, key] of GP_KEYS) {
    for (const r of B.tables?.[table]?.rows || []) {
      const abbr = nameToAbbr.get(r.entityName) || nameToAbbr.get(r.team);
      if (!abbr) { unmapped.add(r.entityName || r.team || '?'); continue; }
      const v = Number(r[key]);
      ftn.set(abbr, Math.min(ftn.get(abbr) ?? Infinity, Number.isFinite(v) ? v : -1));
    }
  }
  const teams = [...new Set(nameToAbbr.values())].sort();
  const behind = []; const ahead = []; const missing = [];
  for (const team of teams) {
    const schedGp = done.get(team) || 0; const got = ftn.has(team) ? ftn.get(team) : null;
    if (got === null || got < schedGp) {
      behind.push({ team, ftn_gp: got, schedule_gp: schedGp });
      const recent = (gamesByTeam.get(team) || []).sort((a, b) => Date.parse(b.kickoff_utc) - Date.parse(a.kickoff_utc));
      for (const g of recent.slice(0, got === null ? schedGp : schedGp - got)) {
        const label = `${g.visitor}@${g.home} (W${g.week} ${ptDay(new Date(g.kickoff_utc))})`;
        if (!missing.includes(label)) missing.push(label);
      }
    } else if (got > schedGp) ahead.push({ team, ftn_gp: got, schedule_gp: schedGp });
  }
  const pass = behind.length === 0 && unmapped.size === 0;
  const summary = pass ? `all ${teams.length} teams at or past the schedule's completed games`
    : [behind.length && `behind: ${behind.map((b) => `${b.team} ${b.ftn_gp ?? 'none'}/${b.schedule_gp}`).join(', ')}`,
      missing.length && `missing ${missing.join(', ')}`, unmapped.size && `unmapped FTN teams: ${[...unmapped].join(', ')}`].filter(Boolean).join('; ');
  return { pass, behind, ahead, missing, unmapped: [...unmapped], summary };
}
function newestRefDir(exclude, season) {
  const dirs = fs.readdirSync(EVIDENCE).filter((d) => /^\d{4}-\d{2}-\d{2}-ftn-stats-iq$/.test(d)).sort().reverse();
  for (const d of dirs) {
    const raw = path.join(EVIDENCE, d, 'raw');
    if (path.join(EVIDENCE, d) === exclude || !fs.existsSync(raw)) continue;
    if (fs.readdirSync(raw).some((f) => f.startsWith('ftn_') && f.endsWith(`_${season}_REG.csv`))) return raw;
  }
  return null;
}

async function main() {
  const week = Number(arg('--week'));
  if (!Number.isInteger(week) || week < 1 || week > 18) usage('--week N (1-18) is required.');
  const season = Number(arg('--season', '2026'));
  const throughWeek = Number(arg('--through-week', String(week - 1)));
  const dry = has('--dry-run');
  const allowIncomplete = has('--allow-incomplete');
  const fromBundle = arg('--from-bundle') ? path.resolve(arg('--from-bundle')) : null;
  const port = Number(arg('--port', '9223'));
  const outDir = path.resolve(ROOT, arg('--out-dir', path.join(EVIDENCE, `${ptDate(new Date())}-ftn-stats-iq`)));
  const incompleteDir = `${outDir}-incomplete`;
  const contextOut = path.resolve(ROOT, arg('--context-out', LATEST_CONTEXT));
  if (allowIncomplete && contextOut === LATEST_CONTEXT) usage('--allow-incomplete needs --context-out <file> (never the latest context).');
  if (!dry) for (const d of [outDir, incompleteDir]) if (fs.existsSync(d)) usage(`${rel(d)} already exists; pass another --out-dir.`);
  const refDir = arg('--ref-dir') ? path.resolve(arg('--ref-dir')) : newestRefDir(outDir, season);
  if (!refDir || !fs.existsSync(refDir)) usage('No reference raw export found; pass --ref-dir <source-evidence/<date>-ftn-stats-iq/raw>.');
  const py = findPython();

  // 1. capture (or replay) into a staging folder
  let bundle; let tabUrl = null;
  if (fromBundle) bundle = JSON.parse(fs.readFileSync(fromBundle, 'utf8'));
  else ({ bundle, tabUrl } = await cdpCapture(port, arg('--tab'), season));
  const stage = fs.mkdtempSync(path.join(os.tmpdir(), 'ftn-stats-iq-'));
  const dir = path.join(stage, 'capture');
  fs.mkdirSync(path.join(dir, 'raw'), { recursive: true });
  fs.writeFileSync(path.join(dir, 'raw', BUNDLE_NAME), JSON.stringify(bundle));
  const problems = validateBundle(bundle);
  if (problems.length) throw new Error(`capture incomplete, bundle kept at ${path.join(dir, 'raw', BUNDLE_NAME)}: ${problems.slice(0, 6).join('; ')}`);
  const capturedAt = new Date(bundle.captured_at);

  // 2. rebuild the CSV exports and normalize them
  const { bundle: forExport, dropped } = dropLockedKeys(bundle);
  const filtered = path.join(stage, 'bundle-for-export.json');
  fs.writeFileSync(filtered, JSON.stringify(forExport));
  const intake = path.join(stage, 'intake');
  const exportLog = run(py[0], [...py.slice(1), path.join(ROOT, 'scripts', 'ftn-api-to-export.py'), filtered, refDir, intake], 'ftn-api-to-export.py');
  for (const f of fs.readdirSync(intake)) fs.utimesSync(path.join(intake, f), capturedAt, capturedAt); // provenance = capture time
  run(py[0], [...py.slice(1), path.join(ROOT, 'scripts', 'normalize-ftn-export.py'), intake, dir], 'normalize-ftn-export.py');

  // 3. GP completeness vs the schedule
  const gp = gpCheck(bundle, JSON.parse(fs.readFileSync(SCHEDULE, 'utf8')), { season, throughWeek });
  const pass = gp.pass;
  const finalDir = pass ? outDir : incompleteDir;
  const buildContext = pass || allowIncomplete;
  const tables = fs.readdirSync(dir).filter((f) => /^stats-iq-.+\.csv$/.test(f)).sort().map((f) => {
    const lines = fs.readFileSync(path.join(dir, f), 'utf8').split(/\r?\n/).filter(Boolean);
    return { file: f, sha256: sha256(path.join(dir, f)), row_count: lines.length - 1, headers: parseCsvLine(lines[0] || '') };
  });
  const manifest = {
    schema: 'ftn_stats_iq_browser_capture_v1',
    season, season_type: 'REG', preparation_week: week, intended_statistics_through_week: throughWeek,
    status: pass ? 'complete' : 'partial_missing_games',
    missing_games: gp.missing,
    gp_check: { pass, behind: gp.behind, ahead: gp.ahead, unmapped: gp.unmapped, schedule: rel(SCHEDULE),
      rule: 'FTN team GP >= completed games (kickoff 4.5h+ before capture, or status post) for weeks <= intended_statistics_through_week' },
    required_table_count: TABLES.length,
    captured_table_count: Object.keys(bundle.tables).length,
    captured_at: bundle.captured_at,
    captured_by: fromBundle ? `replayed from ${rel(fromBundle)} by scripts/ftn-stats-iq-capture.mjs`
      : `scripts/ftn-stats-iq-capture.mjs: CDP Runtime.evaluate in ${tabUrl} (port ${port}), FTN table API with page=N paging`,
    rebuilt_with: `scripts/ftn-api-to-export.py (reference ${rel(refDir)}) + scripts/normalize-ftn-export.py`,
    dropped_api_columns: dropped,
    premium_columns_blank: [...new Set(Object.values(bundle.tables).flatMap((t) => t.locked || []))].sort(),
    context_out: buildContext ? rel(contextOut) : null,
    external_mutations: false,
    paid_api_or_model_calls: false,
    tables,
  };
  fs.writeFileSync(path.join(dir, 'capture-manifest.json'), `${JSON.stringify(manifest, null, 1)}\n`);

  // 4. write the folder, then the context
  const target = dry ? dir : finalDir;
  const ctx = dry ? path.join(stage, 'context-dry-run.json') : contextOut;
  if (!dry) fs.cpSync(dir, finalDir, { recursive: true, preserveTimestamps: true });
  const ctxLog = buildContext
    ? run(process.execPath, [path.join(ROOT, 'scripts', 'build-ftn-stats-weekly-context.js'), '--input-dir', target, '--week', String(week), '--out', ctx], 'build-ftn-stats-weekly-context.js')
    : null;
  if (!dry) { try { fs.rmSync(stage, { recursive: true, force: true }); } catch { /* temp only */ } }

  console.log(`FTN Stats iQ W${week} (stats thru W${throughWeek}): ${Object.keys(bundle.tables).length}/${TABLES.length} tables captured ${bundle.captured_at}`
    + `${fromBundle ? ' (replay)' : ''}; ${exportLog.split(';')[0]} rebuilt, ${tables.length} normalized; dropped ${dropped.join(', ') || 'none'}`);
  console.log(`GP check: ${pass ? 'PASS' : 'FAIL'} - ${gp.summary}`);
  if (gp.ahead.length) console.log(`  past the schedule count (games after W${throughWeek}?): ${gp.ahead.map((x) => `${x.team} ${x.ftn_gp}/${x.schedule_gp}`).join(', ')}`);
  console.log(dry ? `DRY RUN: nothing written to ${rel(finalDir)} or ${rel(contextOut)}; staged at ${stage}` : `Wrote ${rel(finalDir)}`);
  if (ctxLog !== null) console.log(`Context: ${dry ? ctx : rel(ctx)}${ctxLog ? ` (${ctxLog.split('\n').pop().slice(0, 160)})` : ''}`);
  else console.log('Context NOT built (GP check failed): recapture once FTN has the missing games, or use --allow-incomplete --context-out <file>.');
  process.exit(pass ? 0 : 3);
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  main().catch((err) => { console.error(`FTN capture failed: ${err.message}`); process.exit(1); });
}
