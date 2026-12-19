#!/usr/bin/env node
/**
 * CFB bets lane: per-game best number across books + S14 edge vs BKR (read-only; text extraction, no screenshots).
 *   node scripts/cfb-bets/cfb-book-prices.mjs --from 2026-12-18 --to 2026-12-19 --fair data/cfb-bets/fair-<tag>.json
 *        [--bkr data/cfb-bets/books/bkr-<stamp>.txt] [--beo data/cfb-bets/books/beo-<stamp>.txt]
 *        [--cfbd data/cfb-bets/cfbd-<tag>.json] [--kalshi data/cfb-bets/kalshi/kalshi-<stamp>.json] [--snap <espn-api>]
 * BKR/BEO input = the rendered page TEXT of the book's college-football lines page (port of the NFL Bookmaker text
 *   capture, scripts/import-bookmaker-props-from-clipboard.mjs): in a Claude session, open the page in the browser
 *   (signed in) and save get_page_text output to data/cfb-bets/books/<book>-<YYYYMMDD-HHMM>pt.txt; or paste it to stdin with
 *   --stdin bkr|beo. The newest bkr-*.txt / beo-*.txt is used when the flag is omitted.
 * Parser: finds each window team name, then reads spread (+1½ -110 / +1.5 -110 / PK), total (o69½ -110 / O 69.5 -110 /
 *   u...), and moneyline (+105) tokens until the next team. VERIFY the first live capture of each book against the page.
 * Other books: DK (ESPN API snapshot), CFBD providers (Bovada etc.), Kalshi (net of fee). S14: side edge measured vs the
 *   BKR number when captured (else DK, labelled). Writes data/cfb-bets/books/best-<stamp>.json + reports/cfb-bets/best-number-latest.md.
 */
import fs from 'node:fs';
import path from 'node:path';

const argv = process.argv.slice(2);
const arg = (k, d) => { const i = argv.indexOf(`--${k}`); return i >= 0 && argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[i + 1] : d; };
const BOOKS = 'data/cfb-bets/books';
fs.mkdirSync(BOOKS, { recursive: true });
const stamp = new Date(Date.now() - 8 * 3600e3).toISOString().slice(0, 16).replace(/[-:]/g, '').replace('T', '-') + 'pt';
const newest = (dir, re) => (fs.existsSync(dir) ? fs.readdirSync(dir).filter(f => re.test(f)).sort().pop() : null);

export const num = (s) => {
  if (s == null) return null; let t = String(s).trim().replace(/^[ouOU]\s?/, '');
  if (/^pk$/i.test(t) || /^ev(en)?$/i.test(t)) return 0;
  const half = /½$/.test(t); t = t.replace('½', '');
  const v = t === '' || t === '+' || t === '-' ? 0 : parseFloat(t);
  return Number.isFinite(v) ? v + (half ? (t.startsWith('-') ? -0.5 : 0.5) : 0) : null;
};
const price = (s) => { if (s == null) return null; if (/^ev(en)?$/i.test(s)) return 100; const v = parseInt(String(s).replace('+', ''), 10); return Math.abs(v) >= 100 ? v : null; };
const normT = (s) => String(s || '').toLowerCase().replace(/&/g, 'and').replace(/\bst\.?(?=\s|$)/g, 'state').replace(/[^a-z0-9]/g, '');

/** Parse rendered sportsbook text for the given games -> { espn_id: { home:{spread,spread_px,ml}, away:{...}, total, over_px, under_px } } */
export function parseBookText(text, games) {
  const toks = text.replace(/\u00a0/g, ' ').split(/\r?\n/).flatMap(l => { const x = l.trim(); return x ? [x] : []; });
  const names = [];
  for (const g of games) for (const side of ['home', 'away']) {
    const t = g[side]; const cands = [t.display, t.name, t.short, ...(t.keys || [])].filter(Boolean).map(normT).filter(k => k.length >= 4);
    names.push({ id: g.espn_id, side, cands: [...new Set(cands)].sort((a, b) => b.length - a.length) });
  }
  const hits = [];
  toks.forEach((tok, i) => {
    const n = normT(tok.replace(/^\d{3,4}\s+/, '').replace(/\s*[+-]\d.*$/, ''));
    if (n.length < 4) return;
    const m = names.find(x => x.cands.some(c => n === c || (n.startsWith(c) && n.length - c.length <= 12)));
    if (m) hits.push({ i, ...m, inline: tok });
  });
  const out = {};
  hits.forEach((h, k) => {
    const end = k + 1 < hits.length ? hits[k + 1].i : Math.min(toks.length, h.i + 14);
    const rest = h.inline.replace(/^\d{3,4}\s+/, '').match(/([+-]\d.*|[ouOU]\s?\d.*|PK.*)$/);
    const seq = [...(rest ? rest[0].split(/\s+/) : []), ...toks.slice(h.i + 1, end).flatMap(t => t.split(/\s+/))];
    const r = {}; const used = new Set();
    for (let j = 0; j < seq.length; j++) {
      const a = seq[j], b = seq[j + 1];
      if (r.total == null && /^[ouOU]$/.test(a) && /^\d+(\.5|½)?$/.test(b || '')) { r.total = num(b); r.ou = a.toLowerCase(); r.total_px = price(seq[j + 2]); used.add(j); used.add(j + 1); used.add(j + 2); j += 2; continue; }
      if (r.total == null && /^[ouOU]\d+(\.5|½)?$/.test(a)) { r.total = num(a); r.ou = a[0].toLowerCase(); r.total_px = price(b); used.add(j); used.add(j + 1); j++; continue; }
      if (r.spread == null && (/^[+-]\d{1,2}(\.5|½)?$/.test(a) || /^[+-]?½$/.test(a) || /^pk$/i.test(a)) && price(b) != null && !(Math.abs(parseInt(a, 10)) >= 100)) { r.spread = num(a); r.spread_px = price(b); used.add(j); used.add(j + 1); j++; continue; }
    }
    for (let j = 0; j < seq.length; j++) if (!used.has(j) && r.ml == null && /^([+-]\d{3,5}|EV(EN)?)$/i.test(seq[j])) r.ml = price(seq[j]);
    out[h.id] ||= {}; if (!out[h.id][h.side]) out[h.id][h.side] = r;
  });
  for (const v of Object.values(out)) {
    const o = [v.home, v.away].find(s => s?.ou === 'o'), u = [v.home, v.away].find(s => s?.ou === 'u');
    v.total = o?.total ?? u?.total ?? null; v.over_px = o?.total_px ?? null; v.under_px = u?.total_px ?? null;
  }
  return out;
}

/** Bookmaker board layout (captured 2026-12-18 from be.bookmaker.eu sportsbook): two team-name lines (live games put a score
 *  line after each name), then [+N props], ML1, ML2, "Ov N", price, "Un N", price, spread1, price1, spread2, price2. */
export function parseBkrBoard(text, games) {
  const L = text.replace(/\u00a0/g, ' ').split(/\r?\n/).map(x => x.trim()).filter(Boolean);
  const sideOf = (name) => { for (const g of games) for (const side of ['home', 'away']) { const t = g[side]; const n = normT(name.replace(/\bFlorida$/, '')); const c = [t.display, t.name, t.short, ...(t.keys || [])].filter(Boolean).map(normT).filter(k => k.length >= 3); if (c.some(k => n === k || (n.length >= 4 && k === n))) return { id: g.espn_id, side }; } return null; };
  const out = {};
  for (let i = 0; i < L.length - 3; i++) {
    const a = sideOf(L[i]); if (!a) continue;
    let j = i + 1; if (/^\d{1,3}$/.test(L[j])) j++;
    const b = sideOf(L[j] || ''); if (!b || b.id !== a.id || b.side === a.side) continue;
    j++; if (/^\d{1,3}$/.test(L[j])) j++;
    const t = L.slice(j, j + 12); let k = 0; if (/^\+\d{1,3}$/.test(t[0]) && /^([+-]\d{3,5}|EV)$/i.test(t[1] || '')) k = 1;
    const ml1 = price(t[k]), ml2 = price(t[k + 1]);
    const ov = (t[k + 2] || '').match(/^Ov\s+(\d+(?:\.5|½)?)$/i), un = (t[k + 4] || '').match(/^Un\s+(\d+(?:\.5|½)?)$/i);
    const s1 = t[k + 6], p1 = price(t[k + 7]), s2 = t[k + 8], p2 = price(t[k + 9]);
    const r = out[a.id] = { home: {}, away: {}, total: ov ? num(ov[1]) : un ? num(un[1]) : null, over_px: ov ? price(t[k + 3]) : null, under_px: un ? price(t[k + 5]) : null, live: /^\d{1,3}$/.test(L[i + 1]) };
    r[a.side] = { ml: ml1, spread: /^[+-]?\d|^pk$/i.test(s1 || '') ? num(s1) : null, spread_px: p1 };
    r[b.side] = { ml: ml2, spread: /^[+-]?\d|^pk$/i.test(s2 || '') ? num(s2) : null, spread_px: p2 };
    i = j + k + 9;
  }
  return out;
}

async function main() {
  const from = arg('from'), to = arg('to');
  if (!from || !to) { console.error('need --from and --to'); process.exit(1); }
  const MON = 'data/pickem/odds/monitor';
  const snapPath = arg('snap', path.join(MON, newest(MON, /^espn-api-\d{8}-\d{4}pt\.json$/)));
  const snap = JSON.parse(fs.readFileSync(snapPath, 'utf8'));
  const ptDate = (iso) => new Date(new Date(iso).getTime() - 8 * 3600e3).toISOString().slice(0, 10);
  const games = snap.events.filter(e => ptDate(e.date) >= from && ptDate(e.date) <= to).sort((a, b) => a.date.localeCompare(b.date));
  const stdinBook = arg('stdin');
  if (stdinBook) { const t = fs.readFileSync(0, 'utf8'); const f = path.join(BOOKS, `${stdinBook}-${stamp}.txt`); fs.writeFileSync(f, t); argv.push(`--${stdinBook}`, f); }
  const bookFile = (b) => arg(b) || (newest(BOOKS, new RegExp(`^${b}-\\d{8}-\\d{4}pt\\.txt$`)) ? path.join(BOOKS, newest(BOOKS, new RegExp(`^${b}-\\d{8}-\\d{4}pt\\.txt$`))) : null);
  const parsed = {};
  for (const b of ['bkr', 'beo']) { const f = bookFile(b); if (!f) continue; const txt = fs.readFileSync(f, 'utf8'); const board = /\nOv \d/.test(txt) ? parseBkrBoard(txt, games) : {}; parsed[b] = { file: f, lines: Object.keys(board).length ? board : parseBookText(txt, games) }; }
  const fairPath = arg('fair'); const fair = fairPath ? Object.fromEntries(JSON.parse(fs.readFileSync(fairPath, 'utf8')).rows.map(r => [String(r.espn_id), r])) : {};
  const cfbdPath = arg('cfbd'); const cfbd = cfbdPath ? Object.fromEntries(JSON.parse(fs.readFileSync(cfbdPath, 'utf8')).rows.map(r => [String(r.espn_id), r])) : {};
  const kPath = arg('kalshi', newest('data/cfb-bets/kalshi', /^kalshi-.*\.json$/) ? path.join('data/cfb-bets/kalshi', newest('data/cfb-bets/kalshi', /^kalshi-.*\.json$/)) : null);
  const kal = kPath ? Object.fromEntries(JSON.parse(fs.readFileSync(kPath, 'utf8')).rows.map(r => [String(r.espn_id), r])) : {};

  const rows = [];
  for (const g of games) {
    const id = String(g.espn_id); const q = [];
    const dkH = num(g.spread_home?.cur), dkT = num(g.total?.cur);
    if (dkH != null) q.push({ book: 'DK', home: dkH, total: dkT });
    for (const b of cfbd[id]?.books || []) if (!/draftkings/i.test(b.provider)) q.push({ book: b.provider, home: b.spread_home, total: b.total });
    for (const [b, P] of Object.entries(parsed)) { const L = P.lines[id]; if (L) q.push({ book: b.toUpperCase(), home: L.home?.spread ?? (L.away?.spread != null ? -L.away.spread : null), home_px: L.home?.spread_px ?? null, away_px: L.away?.spread_px ?? null, total: L.total, over_px: L.over_px, under_px: L.under_px }); }
    const k = kal[id]; if (k?.status === 'LISTED') { const near = (arr, f) => arr.filter(x => f(x) != null).sort((x, y) => Math.abs(f(x) - 0.5) - Math.abs(f(y) - 0.5))[0]; const s = near(k.spread, x => x.fav_yes_ask); const t = near(k.total, x => x.over_ask); q.push({ book: 'Kalshi', home: s && s.fav_is_home != null ? (s.fav_is_home ? -s.strike : s.strike) : null, total: t?.strike ?? null, note: 'rung nearest 50c (Kalshi has no single line; see kalshi-latest.md for prices)' }); }
    const f = fair[id]; const comp = f?.composite_home_margin ?? null;
    const homeSide = f?.edge_side === g.home.short; // model side
    const best = (side) => q.filter(x => x.home != null).reduce((acc, x) => { const line = side === 'home' ? x.home : -x.home; return !acc || line > acc.line ? { book: x.book, line } : acc; }, null);
    const bH = best('home'), bA = best('away');
    const over = q.filter(x => x.total != null).reduce((a, x) => (!a || x.total < a.total ? x : a), null), under = q.filter(x => x.total != null).reduce((a, x) => (!a || x.total > a.total ? x : a), null);
    const ref = q.find(x => x.book === 'BKR' && x.home != null) || q.find(x => x.book === 'DK');
    const edgeRef = comp != null && ref ? +(Math.abs(comp - -ref.home)).toFixed(2) : null;
    const edgeBest = comp != null ? (homeSide ? (bH ? +(comp + bH.line).toFixed(2) : null) : (bA ? +(-comp + bA.line).toFixed(2) : null)) : null;
    rows.push({ espn_id: id, game: `${g.away.short} @ ${g.home.short}`, quotes: q, best_home: bH, best_away: bA, best_over: over && { book: over.book, total: over.total }, best_under: under && { book: under.book, total: under.total },
      model_side: f?.edge_side ?? null, composite_home_margin: comp, s14_ref_book: ref?.book ?? null, s14_edge_vs_ref: edgeRef, edge_at_best_number: edgeBest, gate_fair: f?.gate ?? null });
  }
  const out = path.join(BOOKS, `best-${stamp}.json`);
  fs.writeFileSync(out, JSON.stringify({ built_pt: stamp, snapshot: snapPath, fair: fairPath || null, books: Object.fromEntries(Object.entries(parsed).map(([b, p]) => [b, p.file])), kalshi: kPath, rows }, null, 1));
  const sg = (x) => (x == null ? '—' : x > 0 ? `+${x}` : `${x}`);
  const L = [`# Best number by game — ${stamp}`, '', `Books: DK (ESPN ${snap.captured_pt}), ${Object.keys(parsed).map(b => `${b.toUpperCase()} (${path.basename(parsed[b].file)})`).join(', ') || 'BKR/BEO not captured'}, CFBD providers${cfbdPath ? '' : ' (none)'}, Kalshi${kPath ? '' : ' (none)'}. S14 edge is vs BKR when captured, else DK (labelled).`, '',
    '| Game | Quotes (home spread / total) | Best home | Best away | Best Over | Best Under | Model side | S14 edge (ref) | Edge @ best |', '|---|---|---|---|---|---|---|---|---|'];
  for (const r of rows) L.push(`| ${r.game} | ${r.quotes.map(x => `${x.book} ${sg(x.home)}/${x.total ?? '—'}`).join('; ')} | ${r.best_home ? `${sg(r.best_home.line)} ${r.best_home.book}` : '—'} | ${r.best_away ? `${sg(r.best_away.line)} ${r.best_away.book}` : '—'} | ${r.best_over ? `${r.best_over.total} ${r.best_over.book}` : '—'} | ${r.best_under ? `${r.best_under.total} ${r.best_under.book}` : '—'} | ${r.model_side ?? '—'} | ${r.s14_edge_vs_ref ?? '—'} (${r.s14_ref_book ?? '—'}) | ${r.edge_at_best_number ?? '—'} |`);
  fs.writeFileSync('reports/cfb-bets/best-number-latest.md', L.join('\n') + '\n');
  console.log(L.join('\n'));
}
if (path.basename(process.argv[1] || '') === 'cfb-book-prices.mjs') await main();
