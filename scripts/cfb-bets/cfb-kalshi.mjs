#!/usr/bin/env node
/**
 * CFB bets lane: Kalshi public game markets (free, read-only, no auth). ML + spread ladder + total ladder per game.
 *   node scripts/cfb-bets/cfb-kalshi.mjs --from 2026-12-18 --to 2026-12-19 [--snap <espn-api snapshot>]
 *   (VM/cloud shell: prefix NODE_USE_ENV_PROXY=1)
 * Series: KXNCAAFGAME (winner), KXNCAAFSPREAD ("X wins by over N.5": Yes = X -N.5, No = opponent +N.5),
 *   KXNCAAFTOTAL ("Over N.5": Yes = Over, No = Under). Prices are the ASK you would pay; American odds are net of the
 *   Kalshi taker fee (src/lib/predictionMarkets.js calculateNetOdds). Kalshi counts against the official bankroll.
 * Writes data/cfb-bets/kalshi/kalshi-<YYYYMMDD-HHMM>pt.json and reports/cfb-bets/kalshi-latest.md. Never trades.
 */
import fs from 'node:fs';
import path from 'node:path';
import { calculateNetOdds } from '../../src/lib/predictionMarkets.js';

const argv = process.argv.slice(2);
const arg = (k, d) => { const i = argv.indexOf(`--${k}`); return i >= 0 && argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[i + 1] : d; };
const from = arg('from'), to = arg('to');
if (!from || !to) { console.error('need --from and --to (YYYY-MM-DD, PT game dates)'); process.exit(1); }
const MON = 'data/pickem/odds/monitor';
const snapPath = arg('snap', path.join(MON, fs.readdirSync(MON).filter(f => /^espn-api-\d{8}-\d{4}pt\.json$/.test(f)).sort().pop()));
const snap = JSON.parse(fs.readFileSync(snapPath, 'utf8'));
const BASE = 'https://api.elections.kalshi.com/trade-api/v2';
const ptDate = (iso) => new Date(new Date(iso).getTime() - 8 * 3600e3).toISOString().slice(0, 10);
const stamp = new Date(Date.now() - 8 * 3600e3).toISOString().slice(0, 16).replace(/[-:]/g, '').replace('T', '-') + 'pt';
const norm = (s) => String(s || '').toLowerCase().replace(/\bst\.?(?=\s|$)/g, 'state').replace(/\([^)]*\)/g, '').replace(/[^a-z0-9]/g, '');
const num = (s) => (s == null ? null : parseFloat(String(s).replace(/^[ou]/, '')));

async function markets(series) {
  const out = []; let cursor = '';
  do {
    const r = await fetch(`${BASE}/markets?series_ticker=${series}&status=open&limit=1000${cursor ? `&cursor=${cursor}` : ''}`, { signal: AbortSignal.timeout(30000) });
    if (!r.ok) throw new Error(`Kalshi ${r.status} ${series}`);
    const d = await r.json(); out.push(...(d.markets || [])); cursor = d.cursor || '';
  } while (cursor);
  return out;
}
const px = (m, side) => { const v = parseFloat(m[`${side}_ask_dollars`]); return Number.isFinite(v) && v > 0 && v < 1 ? v : null; };
const am = (p) => (p == null ? null : calculateNetOdds({ priceCents: Math.round(p * 100), exchange: 'kalshi', applyFee: true }).netAmericanOdds);
const fmtA = (x) => (x == null ? '—' : x > 0 ? `+${x}` : `${x}`);

const [ml, sp, tot] = await Promise.all(['KXNCAAFGAME', 'KXNCAAFSPREAD', 'KXNCAAFTOTAL'].map(markets));
const games = snap.events.filter(e => ptDate(e.date) >= from && ptDate(e.date) <= to).sort((a, b) => a.date.localeCompare(b.date));
const teamMatch = (name, t) => { const n = norm(name); return [t.name, t.display, t.short, ...(t.keys || [])].some(k => { const kk = norm(k); return kk && (kk === n || (n.length > 4 && kk.startsWith(n)) || (kk.length > 4 && n.startsWith(kk))); }); };
const rows = [];
for (const g of games) {
  const evMl = ml.filter(m => teamMatch(m.yes_sub_title, g.home) || teamMatch(m.yes_sub_title, g.away));
  const evTicker = [...new Set(evMl.map(m => m.event_ticker))].find(t => evMl.filter(m => m.event_ticker === t).length >= 2) || null;
  const row = { espn_id: g.espn_id, game: `${g.away.short} @ ${g.home.short}`, kalshi_event: evTicker, dk_spread_home: g.spread_home?.cur ?? null, dk_total: g.total?.cur ?? null, ml: [], spread: [], total: [] };
  if (!evTicker) { row.status = 'NOT-LISTED'; rows.push(row); continue; }
  const suffix = evTicker.split('-').slice(1).join('-');
  for (const m of ml.filter(m => m.event_ticker === evTicker)) row.ml.push({ team: m.yes_sub_title, ask: px(m, 'yes'), net_american: am(px(m, 'yes')), vol: Number(m.volume_fp) || 0 });
  const dkH = num(row.dk_spread_home); const favHome = dkH != null && dkH < 0; const L = dkH == null ? null : Math.abs(dkH);
  for (const m of sp.filter(m => m.event_ticker === `KXNCAAFSPREAD-${suffix}`)) {
    const k = Number(m.floor_strike); if (L != null && Math.abs(k - L) > 2.01) continue;
    const who = (m.yes_sub_title || '').replace(/ wins by over.*$/i, '');
    const isFav = favHome ? teamMatch(who, g.home) : teamMatch(who, g.away);
    if (L != null && !isFav) continue; // dog-wins-by-over rungs are not the market side
    const opp = teamMatch(who, g.home) ? g.away.short : g.home.short;
    row.spread.push({ strike: k, fav: who, fav_is_home: teamMatch(who, g.home), fav_yes_ask: px(m, 'yes'), fav_net: am(px(m, 'yes')), dog: opp, dog_no_ask: px(m, 'no'), dog_net: am(px(m, 'no')) });
  }
  row.spread.sort((a, b) => a.strike - b.strike);
  const T = num(row.dk_total);
  for (const m of tot.filter(m => m.event_ticker === `KXNCAAFTOTAL-${suffix}`)) {
    const k = Number(m.floor_strike); if (T != null && Math.abs(k - T) > 3.01) continue;
    row.total.push({ strike: k, over_ask: px(m, 'yes'), over_net: am(px(m, 'yes')), under_ask: px(m, 'no'), under_net: am(px(m, 'no')) });
  }
  row.total.sort((a, b) => a.strike - b.strike);
  row.status = 'LISTED'; rows.push(row);
}
fs.mkdirSync('data/cfb-bets/kalshi', { recursive: true });
const out = `data/cfb-bets/kalshi/kalshi-${stamp}.json`;
fs.writeFileSync(out, JSON.stringify({ built_pt: stamp, from, to, snapshot: snapPath, rows }, null, 1));
const L = [`# Kalshi CFB game markets — ${stamp}`, '', `Window ${from}..${to}. Ask prices; American odds net of the Kalshi fee. Spread rungs within 2 pts of DK, total rungs within 3. Counts against the official bankroll.`, ''];
for (const r of rows) {
  L.push(`## ${r.game} — ${r.status}${r.kalshi_event ? ` (${r.kalshi_event})` : ''} | DK home ${r.dk_spread_home ?? '—'}, total ${r.dk_total ?? '—'}`);
  if (r.status !== 'LISTED') { L.push(''); continue; }
  L.push(`- ML: ${r.ml.map(m => `${m.team} ${m.ask ?? '—'} (${fmtA(m.net_american)})`).join(' · ')}`);
  for (const s of r.spread) L.push(`- Spread ${s.strike}: ${s.fav} -${s.strike} ${s.fav_yes_ask ?? '—'} (${fmtA(s.fav_net)}) · ${s.dog} +${s.strike} ${s.dog_no_ask ?? '—'} (${fmtA(s.dog_net)})`);
  for (const t of r.total) L.push(`- Total ${t.strike}: Over ${t.over_ask ?? '—'} (${fmtA(t.over_net)}) · Under ${t.under_ask ?? '—'} (${fmtA(t.under_net)})`);
  L.push('');
}
fs.writeFileSync('reports/cfb-bets/kalshi-latest.md', L.join('\n'));
console.log(L.join('\n'));
