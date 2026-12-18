#!/usr/bin/env node
/**
 * CFB bets lane: college expert-pick registry (CONTEXT ONLY, S6 — never a reason for a play; graded over the season).
 *   node scripts/cfb-bets/cfb-expert-registry.mjs --ingest reports/cfb-bowls/antigravity-cfb-intel-20261218.md
 *   node scripts/cfb-bets/cfb-expert-registry.mjs --grade            # grade open picks from ESPN finals (free API)
 *   node scripts/cfb-bets/cfb-expert-registry.mjs --report           # rewrite reports/cfb-bets/expert-registry-latest.md
 * Source: the Antigravity intel report's game-by-game table (| # | Bowl | Side Discussed | Classification | Speaker | Source | Paraphrase |).
 * One row per expert per pick. Gradable = explicit pick / lean with a parsed side (Team +/-N, Team ML) or total (Over/Under N).
 * Multi-speaker cells like "McIntyre & Sullivan (CIN); Dant (ALA)" are split by the bracket tag; untagged multi-side
 * cells are kept as needs_review (not graded). Store: data/cfb-bets/expert-picks-2026.json (idempotent on re-ingest).
 */
import fs from 'node:fs';
import path from 'node:path';

const argv = process.argv.slice(2);
const has = (k) => argv.includes(`--${k}`);
const arg = (k, d) => { const i = argv.indexOf(`--${k}`); return i >= 0 && argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[i + 1] : d; };
const STORE = 'data/cfb-bets/expert-picks-2026.json';
const store = fs.existsSync(STORE) ? JSON.parse(fs.readFileSync(STORE, 'utf8')) : { picks: [] };
const MON = 'data/pickem/odds/monitor';
const snapF = fs.readdirSync(MON).filter(f => /^espn-api-\d{8}-\d{4}pt\.json$/.test(f)).sort().pop();
const events = JSON.parse(fs.readFileSync(path.join(MON, snapF), 'utf8')).events;
const norm = (s) => String(s || '').toLowerCase().replace(/&/g, 'and').replace(/\bst\.?(?=\s|$)/g, 'state').replace(/[^a-z0-9]/g, '');
const SHOWS = { BBOC: 'Big Bets On Campus', TCFE: 'The College Football Experience', VSiN: 'VSiN', 'Action Network': 'Action Network' };

const ALIAS = { 'miami (oh)': 'miamioh', uconn: 'uconn', fau: 'floridaatlantic', byu: 'byu', ttu: 'texastech', tenn: 'tennessee', bois: 'boisestate', tex: 'texas', ala: 'alabama', cin: 'cincinnati', ind: 'indiana', mia: 'miami' };
const matchTeam = (text, t) => { const n = norm(text); const a = ALIAS[String(text).toLowerCase().trim()]; const keys = [t.name, t.display, t.short, t.abbr, ...(t.keys || [])].filter(Boolean).map(norm).filter(k => k.length >= 3);
  const tokA = String(text).toLowerCase().split(/[^a-z]+/).map(w => ALIAS[w]).filter(Boolean);
  return (a && keys.includes(a)) || tokA.some(x => keys.includes(x)) || keys.some(k => n === k || n.includes(k)); };
function teamIn(text, g) {
  if (!g) return null; const h = matchTeam(text, g.home), w = matchTeam(text, g.away);
  if (h && w) { const n = norm(text); const lh = Math.max(...[g.home.name, g.home.short].map(norm).filter(k => n.includes(k)).map(k => k.length), 0), lw = Math.max(...[g.away.name, g.away.short].map(norm).filter(k => n.includes(k)).map(k => k.length), 0); return lh >= lw ? 'home' : 'away'; }
  return h ? 'home' : w ? 'away' : null;
}
function findGame(bowlCell, sideCell) {
  const t = `${bowlCell} ${sideCell}`;
  if (/\b(QF|SF|NC|Semifinal|National Championship)\b/.test(bowlCell)) return null; // futures-style rows: not tied to a window game
  const md = (bowlCell.match(/\((\d{1,2})\/(\d{2})/) || []); const ptD = (iso) => new Date(new Date(iso).getTime() - 8 * 3600e3).toISOString().slice(5, 10);
  const dateOk = (g) => !md[1] || ptD(g.date) === `${md[1].padStart(2, '0')}-${md[2]}`;
  return events.find(g => dateOk(g) && matchTeam(t, g.home) && matchTeam(t, g.away))
    || events.find(g => dateOk(g) && md[1] && (matchTeam(sideCell, g.home) || matchTeam(sideCell, g.away))) || null;
}
function parseSide(s, g) {
  const x = s.trim();
  let m = x.match(/^(Over|Under)\s+(\d+(?:\.5)?)/i); if (m) return { market: 'total', pick: m[1].toLowerCase(), line: +m[2] };
  m = x.match(/^(1H|First Half)\s+(Over|Under)/i); if (m) return { market: '1h-total', pick: m[2].toLowerCase(), line: null, gradable: false };
  m = x.match(/^(.+?)\s+([+-]\d+(?:\.5)?)\b/); if (m && g) { const side = teamIn(m[1], g); if (side) return { market: 'spread', side, team: g[side].short, line: +m[2] }; }
  m = x.match(/^(.+?)\s+ML\b/i); if (m && g) { const side = teamIn(m[1], g); if (side) return { market: 'ml', side, team: g[side].short, line: null }; }
  return null;
}

function ingest(file) {
  const lines = fs.readFileSync(file, 'utf8').split(/\r?\n/).filter(l => /^\|\s*\d+\s*\|/.test(l));
  const date = (path.basename(file).match(/(\d{8})/) || [])[1] || null;
  let added = 0;
  for (const l of lines) {
    const c = l.split('|').slice(1, -1).map(s => s.trim());
    if (c.length < 7) continue;
    const [num, bowl, sideCell, cls, speakerCell, source, para] = c;
    const classification = cls.replace(/`/g, '');
    if (!/explicit pick|lean/i.test(classification)) continue;
    const g = findGame(bowl, sideCell);
    const sides = sideCell.split(/\s*\/\s*|\s+&\s+(?=Over|Under)/).map(s => s.trim()).filter(s => s.length > 2);
    const parsedSides = sides.map(s => ({ raw: s, p: parseSide(s, g) }));
    const show = Object.keys(SHOWS).find(k => source.includes(k)) || source.split(/[ (]/)[0];
    const ts = (source.match(/\b\d{1,3}:\d{2}(?:[–-]\d{1,3}:\d{2})?\b/) || [])[0] || null;
    // Speaker groups: split on ';' and ',' outside parentheses; a trailing (tag) applies to that name and to the untagged names before it.
    const parts = []; let depth = 0, cur = '';
    for (const ch of speakerCell) { if (ch === '(') depth++; if (ch === ')') depth--; if ((ch === ';' || ch === ',') && depth === 0) { parts.push(cur); cur = ''; } else cur += ch; }
    parts.push(cur);
    const groups = []; let pending = [];
    for (const raw of parts.map(x => x.trim()).filter(Boolean)) {
      const tag = (raw.match(/\(([^)]+)\)\s*$/) || [])[1] || null;
      const names = raw.replace(/\([^)]*\)/g, '').split(/\s*(?:&|\band\b)\s*/).map(x => x.trim()).filter(x => x && !/^(BBOC|TCFE|VSiN)$/.test(x) && /^[A-Z]/.test(x));
      pending.push(...names);
      if (tag || raw === parts[parts.length - 1]?.trim()) { groups.push({ names: pending, tag }); pending = []; }
    }
    if (pending.length) groups.push({ names: pending, tag: null });
    const tagMatch = (tag, ps) => tag.split(/\s*(?:&|\/)\s*/).some(tt => {
      const t = tt.trim(); if (!t || /^(pass|lean|graded)/i.test(t)) return false;
      if (/^(over|under)/i.test(t)) return ps.p?.market === 'total' && ps.p.pick === t.slice(0, 5).toLowerCase().replace(/r$/, 'r');
      if (/^[+-]?\d/.test(t)) return norm(ps.raw).includes(norm(t));
      if (/^(fg|full game)$/i.test(t)) return ps.p?.market === 'spread';
      if (/^1h$/i.test(t)) return /1h/i.test(ps.raw);
      if (/^tt over$/i.test(t) || /tt over/i.test(t)) return /tt over/i.test(ps.raw);
      return !!(g && ps.p?.side && matchTeam(t.replace(/\s*[+-]\d.*$/, ''), g[ps.p.side])) || norm(ps.raw).startsWith(norm(t));
    });
    for (const { names, tag } of groups) {
      let mine = parsedSides, review = false;
      if (tag) { const tagged = parsedSides.filter(ps => tagMatch(tag, ps)); if (tagged.length) mine = tagged; else review = parsedSides.length > 1; }
      else review = parsedSides.filter(ps => ps.p?.market === 'spread' || ps.p?.market === 'ml').map(ps => ps.p.side).filter((v, i, a) => a.indexOf(v) === i).length > 1;
      for (const expert of names) for (const ps of mine) {
        const id = `${g?.espn_id || bowl}|${norm(expert)}|${norm(ps.raw)}`;
        if (store.picks.some(p => p.id === id)) continue;
        store.picks.push({ id, ingested_from: file, source_date: date, bowl_no: +num, bowl, espn_id: g?.espn_id || null, game: g ? `${g.away.short} @ ${g.home.short}` : null,
          expert, show: SHOWS[show] || show, source, ts, classification: /explicit/i.test(classification) ? 'pick' : 'lean', raw: ps.raw,
          ...(ps.p || { market: 'unparsed' }), needs_review: review || !ps.p || ps.p.gradable === false, paraphrase: para, result: null });
        added++;
      }
    }
  }
  console.log(`ingested ${added} new expert rows from ${file} (store: ${store.picks.length})`);
}

async function grade() {
  const ids = [...new Set(store.picks.filter(p => p.result == null && p.espn_id && !p.needs_review).map(p => p.espn_id))];
  let graded = 0;
  for (const id of ids) {
    const r = await fetch(`https://site.api.espn.com/apis/site/v2/sports/football/college-football/summary?event=${id}`, { signal: AbortSignal.timeout(25000) });
    if (!r.ok) continue; const d = await r.json();
    const comp = d.header?.competitions?.[0]; if (!comp?.status?.type?.completed) continue;
    const sc = Object.fromEntries(comp.competitors.map(t => [t.homeAway, Number(t.score)]));
    for (const p of store.picks.filter(p => p.espn_id === id && p.result == null && !p.needs_review)) {
      const margin = p.side === 'home' ? sc.home - sc.away : sc.away - sc.home;
      if (p.market === 'spread') { const v = margin + p.line; p.result = v > 0 ? 'W' : v < 0 ? 'L' : 'P'; }
      else if (p.market === 'ml') p.result = margin > 0 ? 'W' : 'L';
      else if (p.market === 'total' && p.line != null) { const t = sc.home + sc.away; p.result = t === p.line ? 'P' : (t > p.line) === (p.pick === 'over') ? 'W' : 'L'; }
      else continue;
      p.final = `${sc.away}-${sc.home}`; graded++;
    }
  }
  console.log(`graded ${graded} picks`);
}

function report() {
  const by = {};
  for (const p of store.picks) { const k = `${p.expert} (${p.show})`; by[k] ||= { W: 0, L: 0, P: 0, open: 0, review: 0 }; if (p.needs_review) by[k].review++; else if (p.result) by[k][p.result]++; else by[k].open++; }
  const L = ['# CFB expert-pick registry 2026 (context only, S6)', '', `Store: ${STORE} · ${store.picks.length} rows · ATS/total/ML graded from ESPN finals (picks graded at the line the expert quoted).`, '',
    '| Expert | W-L-P | Open | Needs review |', '|---|---|---|---|'];
  for (const [k, v] of Object.entries(by).sort((a, b) => (b[1].W - b[1].L) - (a[1].W - a[1].L))) L.push(`| ${k} | ${v.W}-${v.L}-${v.P} | ${v.open} | ${v.review} |`);
  L.push('', '## Open picks by game', '');
  const games = [...new Set(store.picks.filter(p => !p.result).map(p => p.game || p.bowl))];
  for (const g of games) {
    const ps = store.picks.filter(p => (p.game || p.bowl) === g && !p.result);
    L.push(`- **${g}**: ${ps.map(p => `${p.expert} ${p.market === 'total' ? `${p.pick} ${p.line}` : p.market === 'spread' ? `${p.team} ${p.line > 0 ? '+' : ''}${p.line}` : p.market === 'ml' ? `${p.team} ML` : `"${p.raw}"`}${p.classification === 'lean' ? ' (lean)' : ''}${p.needs_review ? ' [review]' : ''}`).join(' · ')}`);
  }
  fs.writeFileSync('reports/cfb-bets/expert-registry-latest.md', L.join('\n') + '\n');
  console.log(L.slice(0, 30).join('\n'));
}

if (arg('ingest')) ingest(arg('ingest'));
if (has('grade')) await grade();
fs.mkdirSync('data/cfb-bets', { recursive: true });
fs.writeFileSync(STORE, JSON.stringify(store, null, 1));
if (has('report') || arg('ingest') || has('grade')) report();
