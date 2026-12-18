#!/usr/bin/env node
/**
 * CFB bets lane: NWS weather step (free, read-only). Flags outdoor games with kickoff-window wind >= 15 km/h (S22 Under gate).
 *   node scripts/cfb-bets/cfb-weather.mjs [--hours 48] [--from 2026-12-18 --to 2026-12-19] [--snap <espn-api snapshot>]
 * Games: newest data/pickem/odds/monitor/espn-api-*.json (or --snap). Venue + indoor flag: ESPN summary API (gameInfo.venue).
 * Coordinates: config/cfb-venues.json (misses geocoded once via Nominatim and cached). Forecast: api.weather.gov
 *   /points/{lat,lon} -> forecastHourly; kickoff hour through +3h: max sustained wind, precip %, temp.
 * Writes data/cfb-bets/weather/weather-<YYYYMMDD-HHMM>pt.json and reports/cfb-bets/weather-latest.md.
 * Called at the end of scripts/pickem/cfb-bowl-line-monitor.mjs (non-fatal; skip with --no-weather), so the
 * scheduled 22:05 and 07:05 monitor runs are the night-before and morning checks. Windows only (NWS is blocked in the VM/cloud shells).
 */
import fs from 'node:fs';
import path from 'node:path';

const argv = process.argv.slice(2);
const arg = (k, d) => { const i = argv.indexOf(`--${k}`); return i >= 0 && argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[i + 1] : d; };
const MON = 'data/pickem/odds/monitor';
const snapPath = arg('snap', path.join(MON, fs.readdirSync(MON).filter(f => /^espn-api-\d{8}-\d{4}pt\.json$/.test(f)).sort().pop()));
const hours = Number(arg('hours', 48));
const from = arg('from'), to = arg('to');
const WIND_KMH = Number(arg('wind', 15));
const UA = { 'user-agent': 'NFL_Dashboard cfb-bets weather (personal use)', accept: 'application/geo+json, application/json' };
const VENUES = 'config/cfb-venues.json';
const venues = fs.existsSync(VENUES) ? JSON.parse(fs.readFileSync(VENUES, 'utf8')) : {};
const snap = JSON.parse(fs.readFileSync(snapPath, 'utf8'));
const now = Date.now();
const ptDate = (iso) => new Date(new Date(iso).getTime() - 8 * 3600e3).toISOString().slice(0, 10);
const ptHM = (iso) => new Date(new Date(iso).getTime() - 8 * 3600e3).toISOString().slice(5, 16).replace('T', ' ');
const stamp = new Date(now - 8 * 3600e3).toISOString().slice(0, 16).replace(/[-:]/g, '').replace('T', '-') + 'pt';
const games = snap.events.filter(e => {
  const t = new Date(e.date).getTime();
  if (from && to) return ptDate(e.date) >= from && ptDate(e.date) <= to;
  return t > now - 3 * 3600e3 && t < now + hours * 3600e3;
}).sort((a, b) => a.date.localeCompare(b.date));
const j = async (url, opt = {}) => { const r = await fetch(url, { headers: UA, signal: AbortSignal.timeout(25000), ...opt }); if (!r.ok) throw new Error(`${r.status} ${new URL(url).host}`); return r.json(); };
const mph = (s) => { const m = String(s || '').match(/(\d+)(?:\s*to\s*(\d+))?\s*mph/); return m ? Number(m[2] || m[1]) : null; };
let venuesDirty = false;

async function coordsFor(v) {
  if (venues[v.fullName]) return venues[v.fullName];
  const q = [v.fullName, v.address?.city, v.address?.state].filter(Boolean).join(', ');
  try {
    await new Promise(s => setTimeout(s, 1100));
    const d = await j(`https://nominatim.openstreetmap.org/search?format=json&limit=1&countrycodes=us&q=${encodeURIComponent(q)}`);
    let hit = d[0];
    if (!hit && v.address?.city) { await new Promise(s => setTimeout(s, 1100)); hit = (await j(`https://nominatim.openstreetmap.org/search?format=json&limit=1&countrycodes=us&q=${encodeURIComponent(`${v.address.city}, ${v.address.state || ''}`)}`))[0]; }
    if (!hit) return null;
    venues[v.fullName] = { lat: +(+hit.lat).toFixed(4), lon: +(+hit.lon).toFixed(4), geocoded: q }; venuesDirty = true;
    return venues[v.fullName];
  } catch { return null; }
}

const rows = [];
for (const g of games) {
  const row = { espn_id: g.espn_id, kick_pt: ptHM(g.date), game: `${g.away.short} @ ${g.home.short}`, bowl: g.bowl, total_dk: g.total?.cur ?? null };
  try {
    const s = await j(`https://site.api.espn.com/apis/site/v2/sports/football/college-football/summary?event=${g.espn_id}`);
    const v = s.gameInfo?.venue || {};
    Object.assign(row, { venue: v.fullName || null, city: [v.address?.city, v.address?.state].filter(Boolean).join(', '), indoor: !!v.indoor });
    if (row.indoor) { row.status = 'INDOOR'; rows.push(row); continue; }
    const c = await coordsFor(v); if (!c) { row.status = 'NO-COORDS'; rows.push(row); continue; }
    const p = await j(`https://api.weather.gov/points/${c.lat},${c.lon}`);
    const fc = await j(p.properties.forecastHourly);
    const k = new Date(g.date).getTime();
    const win = fc.properties.periods.filter(x => { const t = new Date(x.startTime).getTime(); return t >= k - 30 * 60e3 && t <= k + 3.5 * 3600e3; });
    if (!win.length) { row.status = 'OUT-OF-RANGE'; rows.push(row); continue; }
    const winds = win.map(x => mph(x.windSpeed)).filter(x => x != null);
    const maxMph = winds.length ? Math.max(...winds) : null;
    Object.assign(row, {
      nws_updated: fc.properties.updateTime || fc.properties.generatedAt || null,
      wind_max_mph: maxMph, wind_max_kmh: maxMph == null ? null : Math.round(maxMph * 1.609),
      wind_dir: win[0].windDirection, precip_max_pct: Math.max(...win.map(x => x.probabilityOfPrecipitation?.value ?? 0)),
      temp_f: win[0].temperature, short: win[0].shortForecast,
    });
    row.status = row.wind_max_kmh != null && row.wind_max_kmh >= WIND_KMH ? 'WIND-FLAG' : 'OK';
  } catch (e) { row.status = 'ERROR'; row.error = e.message; }
  rows.push(row);
}
if (venuesDirty) fs.writeFileSync(VENUES, JSON.stringify(venues, null, 2) + '\n');
fs.mkdirSync('data/cfb-bets/weather', { recursive: true });
const out = `data/cfb-bets/weather/weather-${stamp}.json`;
fs.writeFileSync(out, JSON.stringify({ built_pt: stamp, snapshot: snapPath, wind_flag_kmh: WIND_KMH, rows }, null, 1));
const L = [`# CFB weather (NWS hourly) — run ${stamp}`, '', `Games ${from && to ? `${from}..${to}` : `next ${hours}h`} from ${snapPath}. Flag = kickoff..+3h sustained wind >= ${WIND_KMH} km/h (S22 Under gate; gusts not in the hourly feed — check the NWS page for gusts before a PLAY).`, '',
  '| Kick PT | Game | Venue | Status | Wind max | Dir | Precip | Temp | Forecast | DK total |', '|---|---|---|---|---|---|---|---|---|---|'];
for (const r of rows) L.push(`| ${r.kick_pt} | ${r.game} | ${r.venue || '—'}${r.city ? ` (${r.city})` : ''} | **${r.status}** | ${r.wind_max_kmh != null ? `${r.wind_max_kmh} km/h (${r.wind_max_mph} mph)` : '—'} | ${r.wind_dir || '—'} | ${r.precip_max_pct != null ? r.precip_max_pct + '%' : '—'} | ${r.temp_f ?? '—'} | ${r.short || r.error || '—'} | ${r.total_dk ?? '—'} |`);
fs.writeFileSync('reports/cfb-bets/weather-latest.md', L.join('\n') + '\n');
console.log(L.join('\n'));
