#!/usr/bin/env node
// scripts/cfb-bets/cfb-article-archive.mjs — bowl-season (2026-27) CFB article intel for the CFB bets lane.
// Andy 2026-12-18: "add article intel related to the NCAA matchups for the entire bowl season, from now until after the new year".
//
// Sources: (1) research_intel_notes since --since (Supabase, READ-ONLY) whose title/summary is college football;
//          (2) Action Network NCAAF archive pages (actionnetwork.com/ncaaf/archive/N);
//          (3) VSiN college-football listing (vsin.com/college-football/).
// Full text is fetched through r.jina.ai (markdown) with a direct-HTML fallback, same as scripts/intel/archive_week_articles.mjs.
// Each article is tagged to the bowl/CFP games it covers (ESPN postseason schedule, team-name matching).
// Output: full text (gitignored) data/cfb-bets/articles/2026-bowls/<source>/<slug>.md + index.json (committed);
//         report reports/cfb-bets/article-intel-latest.md: per upcoming game, articles + the pick/best-bet lines found in them.
// Context only (S6): expert picks never make a play by themselves.
// Windows (r.jina.ai / Supabase are refused from the VM shell). Re-runnable: skips saved files unless --refetch.
// usage: node scripts/cfb-bets/cfb-article-archive.mjs [--since 2026-12-06] [--from <YYYY-MM-DD PT>] [--to 2027-01-27]
//                                                   [--max 40] [--an-pages 4] [--vsin-pages 2] [--refetch] [--report-only]
import 'dotenv/config';
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { createClient } from '@supabase/supabase-js';

const arg = (k, d) => { const i = process.argv.indexOf(k); return i > -1 ? process.argv[i + 1] : d; };
const has = (k) => process.argv.includes(k);
const ptToday = new Date().toLocaleDateString('en-CA', { timeZone: 'America/Los_Angeles' });
const SINCE = arg('--since', '2026-12-06'); const FROM = arg('--from', ptToday); const TO = arg('--to', '2027-01-27');
const MAX = Number(arg('--max', 40)); const AN_PAGES = Number(arg('--an-pages', 4)); const VSIN_PAGES = Number(arg('--vsin-pages', 2));
const REFETCH = has('--refetch'); const REPORT_ONLY = has('--report-only');
const DIR = 'data/cfb-bets/articles/2026-bowls'; fs.mkdirSync(DIR, { recursive: true });
const IDX = path.join(DIR, 'index.json');
const index = fs.existsSync(IDX) ? JSON.parse(fs.readFileSync(IDX, 'utf8')) : {};
const REPORT = 'reports/cfb-bets/article-intel-latest.md';

// ---------- schedule (ESPN postseason, FBS) ----------
const sb = await (await fetch('https://site.api.espn.com/apis/site/v2/sports/football/college-football/scoreboard?seasontype=3&week=1&groups=80&limit=300')).json();
const games = [];
for (const e of sb.events || []) {
  const c = e.competitions[0]; const bowl = (c.notes || [])[0]?.headline || e.name;
  const teams = c.competitors.map((x) => {
    const t = x.team || {};
    const names = [t.displayName, t.shortDisplayName, t.location, t.abbreviation, t.nickname && t.name ? `${t.nickname} ${t.name}` : null]
      .filter((n) => n && n !== 'TBD' && n.length >= 3);
    return { abbr: t.abbreviation, name: t.displayName, short: t.shortDisplayName || t.location, homeAway: x.homeAway, names: [...new Set(names)] };
  });
  const ptDate = new Date(e.date).toLocaleDateString('en-CA', { timeZone: 'America/Los_Angeles' });
  games.push({ id: e.id, date: e.date, ptDate, bowl, state: e.status?.type?.state, short: e.shortName, teams,
    tbd: teams.some((t) => !t.names.length || /TBD/.test(t.name || '')) });
}
// Short school names that collide with NFL cities or common words: only count them with a college cue or the mascot.
const AMBIG = new Set(['Miami', 'Texas', 'Washington', 'Houston', 'Indiana', 'Arizona', 'Carolina', 'Tennessee', 'Florida', 'Georgia', 'Iowa', 'Oregon', 'Utah', 'Kansas', 'USC', 'Army', 'Navy', 'Duke', 'Penn State', 'Ohio State', 'Notre Dame']);
const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
function teamHits(t, text) {
  let n = 0;
  for (const nm of t.names) {
    const re = new RegExp(`(^|[^A-Za-z])${esc(nm)}([^A-Za-z]|$)`, 'g');
    const m = text.match(re); if (!m) continue;
    if (nm === t.short && AMBIG.has(nm) && t.names.length > 1) n += Math.min(m.length, 2) * 0.5; else n += m.length;
  }
  return n;
}
function tagGames(title, text) {
  // Headline first: if the title names both teams of a game (or one team + its bowl), tag only those games.
  // (12/18: Action Network sidebars put CFP teams near the top of unrelated pages, over-tagging IU@BYU.)
  const titleGames = games.filter((g) => !g.tbd && (() => {
    const [ta, tb] = g.teams.map((t) => teamHits(t, title || ''));
    const bowlKey = (g.bowl.match(/(\w+) Bowl\b/) || [])[1];
    return (ta >= 1 && tb >= 1) || ((ta >= 1 || tb >= 1) && bowlKey && new RegExp(`\\b${esc(bowlKey)} Bowl`, 'i').test(title || ''));
  })()).map((g) => g.id);
  if (titleGames.length) return titleGames;
  const head = (title || '') + '\n' + (text || '').slice(0, 6000);
  const out = [];
  for (const g of games) {
    if (g.tbd) {   // CFP quarterfinal+ before teams are set: match on the bowl name only
      const bw = g.bowl.replace(/^.*?(at the |Presented by .*$)/i, '').replace(/Presented by.*$/i, '').trim();
      const key = (g.bowl.match(/(Orange|Sugar|Rose|Cotton|Fiesta|Peach) Bowl|National Championship/i) || [])[0];
      if (key && new RegExp(esc(key), 'i').test(head)) out.push(g.id);
      continue;
    }
    const [a, b] = g.teams.map((t) => teamHits(t, head));
    const ta = teamHits(g.teams[0], title || ''), tb = teamHits(g.teams[1], title || '');
    const bowlKey = (g.bowl.match(/([A-Z][A-Za-z&.' ]+ Bowl)/) || [])[1];
    const bowlHit = bowlKey && new RegExp(esc(bowlKey.replace(/^.*?\b(\w+ Bowl)$/, '$1')), 'i').test(head);
    // Body-only evidence must beat a single sidebar link ("BYU vs. Indiana Picks"): 2+ mentions of each team.
    if ((a >= 2 && b >= 2) || ((ta >= 1 || tb >= 1) && (a + b) >= 3) || (bowlHit && (a + b) >= 2)) out.push(g.id);
  }
  return out;
}

// ---------- fetch helpers (same approach as scripts/intel/archive_week_articles.mjs) ----------
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0 Safari/537.36';
function jina(url) {
  try {
    const out = execFileSync('curl', ['-sS', '-m', '45', '-H', 'X-Return-Format: markdown', `https://r.jina.ai/${url}`], { maxBuffer: 20 * 1024 * 1024 }).toString('utf8');
    if (/^\s*\{"data":null/.test(out) || /AbuseAlleviationError|"code":\s*4\d\d/.test(out.slice(0, 400))) return null;
    return out;
  } catch { return null; }
}
function direct(url) {
  let html;
  try { html = execFileSync('curl', ['-sS', '-L', '-m', '45', '-A', UA, '-H', 'Accept: text/html', url], { maxBuffer: 40 * 1024 * 1024 }).toString('utf8'); } catch { return null; }
  const title = (html.match(/<title>([\s\S]*?)<\/title>/i) || [])[1] || '';
  let body = (html.match(/<article[\s\S]*?<\/article>/i) || html.match(/<main[\s\S]*?<\/main>/i) || [html])[0];
  body = body.replace(/<(script|style|nav|header|footer|aside|form|svg|noscript)[^>]*>[\s\S]*?<\/\1>/gi, ' ')
    .replace(/<h([1-4])[^>]*>/gi, (m, n) => '\n\n' + '#'.repeat(Number(n)) + ' ').replace(/<\/h[1-4]>/gi, '\n')
    .replace(/<li[^>]*>/gi, '\n- ').replace(/<(p|br|div|tr)[^>]*>/gi, '\n').replace(/<\/(td|th)>/gi, ' | ')
    .replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&#0?38;|&amp;/g, '&').replace(/&#8217;|&rsquo;/g, "'").replace(/&#8220;|&#8221;|&quot;/g, '"').replace(/&#8211;|&#8212;/g, '-').replace(/&[a-z]+;/g, ' ')
    .replace(/[ \t]+/g, ' ').replace(/\n\s*\n\s*\n+/g, '\n\n');
  const pub = (html.match(/"datePublished"\s*:\s*"([^"]+)"/) || [])[1];
  const au = (html.match(/"author"\s*:\s*\[?\s*\{[^}]*?"name"\s*:\s*"([^"]+)"/) || [])[1];
  return { title: title.replace(/\s*[|\-–].*$/, '').trim(), text: body.trim(), published: pub, author: au };
}
function clean(md, title) {
  const body = md.split('Markdown Content:')[1] || md;
  const t = (title || '').replace(/\s*\.\.\.$/, '').slice(0, 40);
  const lines = body.split('\n');
  let start = 0;
  if (t) { const i = lines.findIndex((l) => l.includes(t) && !/^\s*\*?\s*\[/.test(l)); if (i > -1) start = i; }
  let end = lines.length;
  const stop = lines.findIndex((l, i) => i > start + 5 && /^(#+\s*)?(Related (Articles|Content)|More (College|from|Stories)|Popular (Articles|Now)|Recommended|Trending|Most Popular|Sign up for|Previous article)/i.test(l.trim()));
  if (stop > -1) end = stop;
  return lines.slice(start, end).join('\n').replace(/\n{3,}/g, '\n\n').trim();
}
function meta(md) {
  const m = {};
  const pt = md.match(/^Published Time:\s*(.+)$/m); if (pt) m.published = pt[1].trim();
  const ti = md.match(/^Title:\s*(.+)$/m); if (ti) m.title = ti[1].trim();
  const au = md.match(/\n(?:By\s+)?\[?([A-Z][a-zA-Z.'\- ]{3,40})\]?\(https:\/\/www\.actionnetwork\.com\/article\/author\//) || md.match(/\bBy\s+([A-Z][a-zA-Z.'\-]+(?: [A-Z][a-zA-Z.'\-]+){1,2})\b/);
  if (au) m.author = au[1].trim();
  return m;
}
const slug = (u) => u.replace(/^https?:\/\//, '').replace(/[?#].*$/, '').split('/').filter(Boolean).slice(1).join('-').replace(/[^a-z0-9\-]+/gi, '-').slice(0, 120) || 'index';
const srcDir = (s) => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const CFB_RE = /college football|\bcfb\b|\bncaaf?\b|\bbowl\b|\bcfp\b|college football playoff|heisman|transfer portal|opt(s|ed)? out|bowl game/i;
const NFL_RE = /\bNFL\b|super bowl|nfl playoff|wild card|fantasy football/i;
// Noise seen in the first run (12/18): promos, bracket/how-to pieces, FCS, NFL-site items that only mention college in passing.
const SKIP_TITLE = /promo|bonus code|polymarket|bracket|how to build|\bFCS\b|nba|mock draft|draft stock|stock up|nfl expands|final score|confidence pool rankings? (?=.*nfl)/i;
const NFL_SITES = /^(Pro Football Talk|ESPN NFL|Rotowire NFL|PFF|Walter Football)$/;
const STRONG_CFB_RE = /college football|\bcfb\b|\bncaaf?\b|bowl game|\bcfp\b|college football playoff|heisman|transfer portal|opt(s|ed)? out of|\b\w+ bowl\b/i;
const STRONG_CFB = { test: (t) => STRONG_CFB_RE.test(t) && !(/super bowl/i.test(t) && !/college|ncaa|cfp/i.test(t)) };

// ---------- candidates ----------
const cand = new Map();
if (!REPORT_ONLY) {
  const s = createClient(process.env.SUPABASE_URL || process.env.VITE_SUPABASE_URL, process.env.SUPABASE_SERVICE_ROLE_KEY || process.env.VITE_SUPABASE_ANON_KEY);
  let from = 0;
  for (;;) {
    const { data, error } = await s.from('research_intel_notes').select('source,title,summary,url,published_at,captured_at,body').gte('captured_at', `${SINCE}T08:00:00Z`).range(from, from + 999);
    if (error) { console.error('supabase:', error.message); break; }
    for (const n of data) {
      const t = `${n.title || ''} ${n.summary || ''}`;
      if (!n.url || !CFB_RE.test(t) || SKIP_TITLE.test(n.title || '') || (NFL_RE.test(n.title || '') && !/college|ncaa|bowl game|cfp/i.test(n.title || ''))) continue;
      if (NFL_SITES.test(n.source || '') && !STRONG_CFB.test(n.title || '')) continue;   // NFL outlets: only clearly college headlines
      cand.set(n.url, { source: n.source, title: n.title, url: n.url, published: n.published_at, sbBody: n.body || '', origin: 'supabase' });
    }
    if (data.length < 1000) break; from += 1000;
  }
  for (let p = 1; p <= AN_PAGES; p++) {
    const md = jina(`https://www.actionnetwork.com/ncaaf/archive/${p}`); if (!md) continue;
    for (const m of md.matchAll(/\[([^\]]{10,250})\]\((https:\/\/www\.actionnetwork\.com\/ncaaf\/[a-z0-9\-]+)\)/g)) {
      const [, title, u] = m;
      if (/\/ncaaf\/(odds|props|picks|teams|archive|futures|weather|injury-report|public-betting|projections|prop-projections|against-the-spread|against-the-spread-standings|rankings|betting-promos)$/.test(u) || SKIP_TITLE.test(title)) continue;
      if (!cand.has(u)) cand.set(u, { source: 'Action Network', title: title.replace(/!\[[^\]]*\]\([^)]*\)/g, '').trim(), url: u, published: null, sbBody: '', origin: 'an-ncaaf-archive' });
    }
  }
  for (let p = 1; p <= VSIN_PAGES; p++) {
    const md = jina(p === 1 ? 'https://vsin.com/college-football/' : `https://vsin.com/college-football/page/${p}/`); if (!md) continue;
    for (const m of md.matchAll(/\[([^\]]{10,250})\]\((https:\/\/vsin\.com\/college-football\/[a-z0-9\-]+\/?)\)/g)) {
      const [, title, u] = m;
      if (/!\[/.test(title) || /\/(page|tag|category)\//.test(u) || SKIP_TITLE.test(title)) continue;
      if (!cand.has(u)) cand.set(u, { source: 'VSiN', title: title.trim(), url: u, published: null, sbBody: '', origin: 'vsin-cfb' });
    }
  }
}

// ---------- fetch + save ----------
let fetched = 0, kept = 0;
const sinceTs = Date.parse(`${SINCE}T00:00:00-08:00`);
for (const c of cand.values()) {
  const file = path.join(DIR, srcDir(c.source), slug(c.url) + '.md');
  if (index[c.url] && (index[c.url].file ? fs.existsSync(index[c.url].file) : index[c.url].how?.startsWith('skipped')) && !REFETCH) continue;
  let text = '', how = '', m = {};
  if (fetched < MAX) {
    const md = jina(c.url); fetched++;
    if (md && md.length > 500) { m = meta(md); text = clean(md, m.title || c.title); how = 'r.jina.ai markdown'; }
    if (!text || text.length < 1500) {
      const d = direct(c.url);
      if (d && d.text.length > (text || '').length && d.text.length > 1500) { text = d.text; m = { title: d.title || m.title, author: d.author || m.author, published: d.published || m.published }; how = 'direct html'; }
    }
  } else if (!c.sbBody) continue;   // over the fetch budget: next run
  if (!text && c.sbBody) { text = c.sbBody; how = 'supabase body' + (c.sbBody.length >= 20000 ? ' (TRUNCATED at 20,000)' : ''); }
  const title = m.title || c.title; const pub = m.published || c.published || null;
  if (!text) { index[c.url] = { source: c.source, title, url: c.url, published: pub, origin: c.origin, file: null, chars: 0, how: 'not fetched', games: [] }; continue; }
  if (pub && Date.parse(pub) < sinceTs) { index[c.url] = { source: c.source, title, url: c.url, published: pub, origin: c.origin, file: null, chars: 0, how: `skipped: published before ${SINCE}`, games: [] }; continue; }
  fs.mkdirSync(path.dirname(file), { recursive: true });
  const fm = ['---', `source: ${JSON.stringify(c.source)}`, `title: ${JSON.stringify(title)}`, `author: ${JSON.stringify(m.author || '')}`, `url: ${c.url}`,
    `published: ${pub || ''}`, `fetched_at: ${new Date().toISOString()}`, `fetched_via: ${how}`, `chars: ${text.length}`, '---', ''].join('\n');
  fs.writeFileSync(file, fm + text + '\n', 'utf8'); kept++;
  index[c.url] = { source: c.source, title, author: m.author || '', url: c.url, published: pub, origin: c.origin, file: file.replace(/\\/g, '/'), chars: text.length, how, games: [] };
  if (fetched % 5 === 0) fs.writeFileSync(IDX, JSON.stringify(index, null, 1), 'utf8');
}

// Drop saved entries that the tightened filters now reject (files stay on disk; they just leave the index/report).
for (const [u, r] of Object.entries(index)) {
  if (SKIP_TITLE.test(r.title || '') || (NFL_SITES.test(r.source || '') && !STRONG_CFB.test(r.title || ''))
      || /\/ncaaf\/(prop-projections|against-the-spread-standings|betting-promos)$/.test(u)) { r.excluded = 'filtered (noise)'; }
}
// ---------- tag every saved article to games, extract pick lines ----------
const PICK = /(\bpick\b\s*:|\bbest bet\b|\bbet\s*:|\bprediction\s*:|\bthe play\s*:|\bi('|’)m (on|taking|backing)\b|\bplay(ing)?\s*:|\blean\s*:|\bpicks?\s+(&|and)\s+predictions?\b.*:)/i;
const LINEISH = /([+-]\d{1,2}(\.5)?\b|\bover\b|\bunder\b|\b[ou]\d{2}(\.5)?\b|\bmoneyline\b|\bML\b|[+-]\d{3}\b)/i;
for (const r of Object.values(index)) {
  if (!r.file || !fs.existsSync(r.file) || r.excluded) { if (r.excluded) r.games = []; continue; }
  const txt = fs.readFileSync(r.file, 'utf8').split('\n---\n').slice(1).join('\n---\n');
  r.games = tagGames(r.title, txt);
  r.pick_lines = txt.split('\n').map((l) => l.replace(/\*\*|__|#+\s*/g, '').trim())
    .filter((l) => l.length > 8 && l.length < 260 && PICK.test(l) && LINEISH.test(l) && !/\]\(http/.test(l)).slice(0, 12);
}
fs.writeFileSync(IDX, JSON.stringify(index, null, 1), 'utf8');

// ---------- report ----------
const rows = Object.values(index).filter((r) => r.file && !r.excluded);
// In a multi-game column, show under a game only the pick lines that name one of its teams.
const linesFor = (r, g) => {
  const pl = r.pick_lines || [];
  if ((r.games || []).length <= 1 || g.tbd) return pl;
  return pl.filter((l) => g.teams.some((t) => teamHits(t, l) > 0));
};
const upcoming = games.filter((g) => g.ptDate >= FROM && g.ptDate <= TO).sort((a, b) => a.date.localeCompare(b.date));
const L = [`# CFB bowl-season article intel — ${new Date().toLocaleString('en-US', { timeZone: 'America/Los_Angeles' })} PT`, '',
  `Built by \`scripts/cfb-bets/cfb-article-archive.mjs\` (articles since ${SINCE}; games ${FROM}..${TO}). Full text local-only under \`${DIR}/\`. `
  + 'Context only (S6): expert picks never make a play on their own; expert totals that oppose a lean are a flag. Pick lines are machine-matched: verify against the article before citing.', '',
  `Indexed ${Object.keys(index).length} · saved ${rows.length} · tagged to a game ${rows.filter((r) => r.games.length).length} · this run: candidates ${cand.size}, fetched ${fetched}, saved ${kept}`, ''];
L.push('| Game (PT) | Bowl | Articles | With pick lines |', '|---|---|---|---|');
for (const g of upcoming) {
  const a = rows.filter((r) => r.games.includes(g.id));
  L.push(`| ${g.ptDate} ${g.short} | ${g.bowl} | ${a.length} | ${a.filter((r) => linesFor(r, g).length).length} |`);
}
for (const g of upcoming) {
  const a = rows.filter((r) => r.games.includes(g.id)).sort((x, y) => String(y.published || '').localeCompare(String(x.published || '')));
  if (!a.length) continue;
  L.push('', `## ${g.ptDate} — ${g.short} — ${g.bowl}${g.state === 'post' ? ' (final)' : ''}`);
  for (const r of a) {
    L.push(`- **${r.source}**${r.author ? ` (${r.author})` : ''} ${String(r.published || '').slice(0, 10)} — [${(r.title || '').replace(/\|/g, '/').slice(0, 110)}](${r.url}) · ${r.chars} chars`);
    for (const pl of linesFor(r, g).slice(0, 6)) L.push(`  - ${pl}`);
  }
}
const general = rows.filter((r) => !r.games.length).sort((x, y) => String(y.published || '').localeCompare(String(x.published || '')));
if (general.length) {
  L.push('', '## Not tagged to one game (multi-game columns, news, CFP-wide)');
  for (const r of general.slice(0, 60)) L.push(`- **${r.source}** ${String(r.published || '').slice(0, 10)} — [${(r.title || '').replace(/\|/g, '/').slice(0, 110)}](${r.url}) · ${r.chars} chars${r.pick_lines?.length ? ` · ${r.pick_lines.length} pick lines` : ''}`);
}
fs.writeFileSync(REPORT, L.join('\n') + '\n', 'utf8');
console.log(`games ${games.length} (window ${upcoming.length}) · candidates ${cand.size} · fetched ${fetched} · saved ${kept} · indexed ${Object.keys(index).length} · tagged ${rows.filter((r) => r.games.length).length}/${rows.length} -> ${REPORT}`);
