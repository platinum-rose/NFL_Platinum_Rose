#!/usr/bin/env node
/**
 * CFB podcast sweep (free): RSS episodes + publisher transcripts -> game-keyed stance excerpts.
 * Kept apart from the NFL podcast datasets: writes only data/podcasts-cfb/ and reports/cfb-bets/.
 *
 *   node scripts/cfb-bets/cfb-podcast-sweep.mjs --since 2026-12-06 --from 2026-12-18 --to 2026-12-19 [--tag 20261217]
 *        [--teams "UConn,FAU"] [--show big-bets-on-campus] [--rescan] [--offline-dir <dir>] [--root <repo>]
 *
 * Network: run on Windows (plain `node`). The Cowork VM shell cannot reach podcast hosts.
 * Sources: config/cfb-podcast-sources.json. A show needs feed_url or apple_id (feed resolved via the free iTunes lookup API).
 * Transcripts: uses the feed's <podcast:transcript> (Omny publishes VTT for Big Bets On Campus). Episodes without one are
 *   listed as needs_transcription for the Antigravity/Parakeet sweep. Nothing paid is called.
 * --offline-dir: read <slug>.rss and <clip-id>.vtt from a folder instead of the network (testing / firecrawl captures).
 * Output is context only (rule S6): expert sides are never a reason for a play; expert totals are a flag only.
 */
import fs from 'node:fs';
import path from 'node:path';

const argv = process.argv.slice(2);
const arg = (k, d) => { const i = argv.indexOf(`--${k}`); return i >= 0 && argv[i + 1] != null && !argv[i + 1].startsWith('--') ? argv[i + 1] : d; };
const has = (k) => argv.includes(`--${k}`);
const ROOT = path.resolve(arg('root', process.cwd()));
const R = (...p) => path.join(ROOT, ...p);
const since = arg('since'); if (!since) { console.error('need --since YYYY-MM-DD'); process.exit(1); }
const from = arg('from'), to = arg('to');
const offline = arg('offline-dir');
const onlyShow = arg('show');
const tag = arg('tag', new Date().toISOString().slice(0, 10).replace(/-/g, ''));
const OUT = R('data', 'podcasts-cfb');
const UA = { 'User-Agent': 'NFL_Dashboard cfb-podcast-sweep (personal research)' };

const cfg = JSON.parse(fs.readFileSync(R('config', 'cfb-podcast-sources.json'), 'utf8'));
const statePath = path.join(OUT, 'sweep-state.json');
const state = fs.existsSync(statePath) ? JSON.parse(fs.readFileSync(statePath, 'utf8')) : { processed: {} };
const manifestPath = path.join(OUT, 'manifest.json');
const manifest = fs.existsSync(manifestPath) ? JSON.parse(fs.readFileSync(manifestPath, 'utf8')) : { episodes: {} };

const decode = (s) => s.replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, '$1').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;|&apos;/g, "'").replace(/&amp;/g, '&');
const strip = (s) => decode(s).replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const tagv = (s, t) => { const m = s.match(new RegExp(`<${t}[^>]*>([\\s\\S]*?)</${t}>`)); return m ? strip(m[1]) : ''; };
const slugify = (s) => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 70);
const ymd = (d) => new Date(d).toISOString().slice(0, 10);

async function getText(url) {
  const r = await fetch(url, { headers: UA, redirect: 'follow' });
  if (!r.ok) throw new Error(`${r.status} ${url}`);
  return r.text();
}
async function feedFor(show) {
  if (offline) return fs.readFileSync(path.join(offline, `${show.slug}.rss`), 'utf8');
  let url = show.feed_url;
  if (!url && show.apple_id) {
    const j = JSON.parse(await getText(`https://itunes.apple.com/lookup?id=${show.apple_id}`));
    url = j.results?.[0]?.feedUrl; if (!url) throw new Error(`no feedUrl for apple id ${show.apple_id}`);
  }
  return getText(url);
}
function parseItems(xml) {
  return [...xml.matchAll(/<item>([\s\S]*?)<\/item>/g)].map(([, it]) => {
    const tr = [...it.matchAll(/<podcast:transcript\s+([^>]*?)\/?>/g)].map(([, a]) => ({
      url: decode((a.match(/url="([^"]+)"/) || [])[1] || ''), type: (a.match(/type="([^"]+)"/) || [])[1] || '' }));
    return { title: tagv(it, 'title'), pub: tagv(it, 'pubDate'), link: tagv(it, 'link'), guid: tagv(it, 'guid'),
      desc: tagv(it, 'description'), duration: tagv(it, 'itunes:duration'),
      audio: decode((it.match(/<enclosure[^>]*url="([^"]+)"/) || [])[1] || ''),
      transcript: tr.find(t => /vtt/i.test(t.type)) || tr.find(t => /srt|subrip/i.test(t.type)) || null };
  });
}
// VTT or SRT -> cues [{s, speaker, text}]
function parseCaptions(txt) {
  const cues = [];
  for (const block of txt.replace(/\r/g, '').split(/\n\n+/)) {
    const m = block.match(/(\d+):(\d\d):(\d\d)[.,]\d+\s*-->[^\n]*\n([\s\S]*)/); if (!m) continue;
    const s = (+m[1]) * 3600 + (+m[2]) * 60 + (+m[3]);
    const sp = (m[4].match(/<v ([^>]+)>/) || [])[1] || '?';
    const text = m[4].replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
    if (text) cues.push({ s, speaker: sp, text });
  }
  return cues;
}
function toTurns(cues) {
  const turns = []; let cur = null;
  for (const c of cues) { if (cur && cur.speaker === c.speaker) cur.text += ' ' + c.text; else { cur = { ...c }; turns.push(cur); } }
  return turns;
}
const esc = (k) => k.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const mmss = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;

// Teams for the window: from the newest DK snapshot (cfb-bowl-line-monitor.mjs), plus --teams.
function windowGames() {
  const games = [];
  if (from && to) {
    const dir = R('data', 'pickem', 'odds', 'monitor');
    const f = fs.readdirSync(dir).filter(x => /^espn-api-\d{8}-\d{4}pt\.json$/.test(x)).sort().pop();
    const snap = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8'));
    const ptDate = (iso) => new Date(new Date(iso).getTime() - 8 * 3600e3).toISOString().slice(0, 10);
    const all = [...new Set(snap.events.flatMap(e => [e.away.name, e.home.name, e.away.display, e.home.display]))].filter(Boolean);
    for (const e of snap.events.filter(e => ptDate(e.date) >= from && ptDate(e.date) <= to)) {
      const names = (t) => [t.name, t.short, t.display?.split(' ').slice(-1)[0]].filter(k => k && k.length > 2);
      const keys = [...new Set([...names(e.away), ...names(e.home)])];
      const own = new Set([e.away.name, e.home.name, e.away.display, e.home.display]);
      // Longer names of OTHER teams that contain a key (South Alabama, Texas Tech, Miami (OH)) are blanked before matching.
      const conflicts = all.filter(n => !own.has(n) && keys.some(k => new RegExp(`\\b${esc(k)}\\b`, 'i').test(n) && n.toLowerCase() !== k.toLowerCase()));
      games.push({ label: `${e.away.short} @ ${e.home.short}`, bowl: e.bowl, keys, conflicts });
    }
  }
  const extra = (arg('teams', '') || '').split(',').map(s => s.trim()).filter(Boolean);
  if (extra.length) games.push({ label: 'extra teams', bowl: '', keys: extra });
  return games;
}
const STANCE = /(best bet|i'm on |i am on|i'm taking|give me|i like|i love|i took|i bet |i played|i'd take|i would take|i'd play|lean|i'll take|my bet|my pick|i'm playing|i'm betting|i'm passing|pass on|i'm going (to|with)|i grabbed|i have (it|them)|money ?line|moneyline|under|the over|first half|team total|opt(ed)?[ -]?out|portal|ineligible|injur|out for|won't play|not playing|quarterback|\bqb\b)/i;
const FIRST = /\b(i|i'm|i'd|i'll|me|my)\b/i;
const NEWS = /(opt(ed)?[ -]?out|in the portal|ineligible|injur|out for the|won't play|not playing|suspend|interim)/i;
const CFB = /(bowl|cfp|college football|playoff|opt.?out|portal|ncaaf)/i, HOOPS = /(college basketball|hoops|march madness)/i;

const games = windowGames();
fs.mkdirSync(OUT, { recursive: true });
const report = [];
const summary = { shows: [], kept: 0, transcripts: 0, needs_transcription: [] };
for (const show of cfg.shows.filter(s => s.enabled !== false && (!onlyShow || s.slug === onlyShow))) {
  let items;
  try { items = parseItems(await feedFor(show)); } catch (e) { summary.shows.push({ slug: show.slug, error: String(e.message || e) }); continue; }
  const kept = items.filter(i => i.pub && ymd(i.pub) >= since && CFB.test(`${i.title} ${i.desc}`) && !HOOPS.test(i.title));
  summary.shows.push({ slug: show.slug, items: items.length, kept: kept.length });
  for (const ep of kept) {
    const id = ep.guid || ep.link || ep.title; const base = `${ymd(ep.pub)}-${slugify(ep.title)}`;
    const dir = path.join(OUT, show.slug); fs.mkdirSync(dir, { recursive: true });
    const txtPath = path.join(dir, `${base}.txt`);
    let turns = null;
    if (fs.existsSync(txtPath) && !has('rescan')) {
      turns = JSON.parse(fs.readFileSync(path.join(dir, `${base}.turns.json`), 'utf8'));
    } else if (ep.transcript?.url) {
      try {
        const clip = (ep.transcript.url.match(/clips\/([0-9a-f-]{36})/) || [])[1];
        const raw = offline ? fs.readFileSync(path.join(offline, `${clip}.vtt`), 'utf8') : await getText(ep.transcript.url);
        fs.writeFileSync(path.join(dir, `${base}.vtt`), raw);
        turns = toTurns(parseCaptions(raw));
        fs.writeFileSync(path.join(dir, `${base}.turns.json`), JSON.stringify(turns));
        fs.writeFileSync(txtPath, turns.map(t => `[${mmss(t.s)} ${t.speaker}] ${t.text}`).join('\n') + '\n');
      } catch (e) { ep.transcript_error = String(e.message || e); }
    }
    manifest.episodes[id] = { show: show.slug, title: ep.title, published: ymd(ep.pub), link: ep.link, audio: ep.audio, duration_s: +ep.duration || null,
      transcript_source: ep.transcript?.url ? 'publisher' : null, transcript_file: turns ? path.relative(ROOT, txtPath).replace(/\\/g, '/') : null,
      needs_transcription: !turns, chapters: (ep.desc.match(/\d{1,2}:\d\d(?::\d\d)? - [A-Z0-9 .&'-]+/g) || []), swept_utc: new Date().toISOString() };
    state.processed[id] = new Date().toISOString();
    summary.kept += 1;
    if (!turns) { summary.needs_transcription.push(`${show.name}: ${ep.title} (${ymd(ep.pub)})`); continue; }
    summary.transcripts += 1;
    // Stance excerpts per game: sentences in turns near a team mention.
    for (const g of games) {
      const keyRe = new RegExp(`\\b(${g.keys.map(esc).join('|')})\\b`, 'i');
      const ALIAS = { 'Miami (OH)': ['Miami of Ohio', 'Miami Ohio', 'Miami \\(OH\\)', 'Miami-Ohio'] };
      const conf = (g.conflicts || []).flatMap(n => (ALIAS[n] || []).concat(esc(n)));
      const conflictRe = conf.length ? new RegExp(conf.map(n => `\\b${n}`).join('|'), 'gi') : null;
      const mentions = (txt) => keyRe.test(conflictRe ? txt.replace(conflictRe, ' ') : txt);
      const hitIdx = turns.map((t, i) => (mentions(t.text) ? i : -1)).filter(i => i >= 0);
      if (!hitIdx.length) continue;
      const near = new Set(hitIdx); // same speaker turn only (neighbouring turns pulled in other games' talk)
      const lines = [];
      for (const i of [...near].sort((a, b) => a - b)) {
        const sents = turns[i].text.split(/(?<=[.?!])\s+/);
        const hit = sents.map((x, j) => (mentions(x) ? j : -1)).filter(j => j >= 0);
        sents.forEach((sent, j) => {
          if (!hit.some(h => Math.abs(h - j) <= 3)) return; // within 3 sentences of a team mention, same speaker turn
          if (sent.length > 30 && STANCE.test(sent) && (FIRST.test(sent) || NEWS.test(sent))) lines.push({ ts: mmss(turns[i].s), speaker: turns[i].speaker, text: sent.slice(0, 200), news: NEWS.test(sent) });
        });
      }
      if (lines.length) report.push({ game: g.label, bowl: g.bowl, show: show.name, episode: ep.title, published: ymd(ep.pub), link: ep.link, mentions: hitIdx.length, lines: lines.slice(0, 14) });
    }
  }
}
fs.writeFileSync(statePath, JSON.stringify(state, null, 1));
fs.writeFileSync(manifestPath, JSON.stringify(manifest, null, 1));

const md = [`# CFB podcast intel — ${from || since}${to ? `..${to}` : ''} (tag ${tag})`, '',
  `Built ${new Date().toISOString()} by scripts/cfb-bets/cfb-podcast-sweep.mjs (since ${since}). CONTEXT ONLY (S6): never a reason for a play; expert totals are a flag.`,
  'Lines are machine-picked sentences from publisher transcripts (ASR, speaker labels generic) near a team mention: verify against the audio/transcript file before relying on one.', '',
  `Shows: ${summary.shows.map(s => s.error ? `${s.slug} ERROR ${s.error}` : `${s.slug} ${s.kept}/${s.items}`).join(' · ')}`,
  `Episodes kept: ${summary.kept} · with transcript: ${summary.transcripts} · need transcription: ${summary.needs_transcription.length}`, ''];
for (const g of [...new Set(report.map(r => r.game))]) {
  md.push(`## ${g}`);
  for (const r of report.filter(x => x.game === g)) {
    md.push(`**${r.show} — ${r.episode} (${r.published})** ${r.link} · ${r.mentions} mentions`);
    for (const l of r.lines) md.push(`- [${l.ts} ${l.speaker}]${l.news ? ' NEWS' : ''} ${l.text}`);
    md.push('');
  }
}
if (summary.needs_transcription.length) md.push('## Needs transcription (Antigravity / Parakeet)', ...summary.needs_transcription.map(s => `- ${s}`), '');
const repPath = R('reports', 'cfb-bets', `podcast-intel-${tag}.md`);
fs.mkdirSync(path.dirname(repPath), { recursive: true });
fs.writeFileSync(repPath, md.join('\n') + '\n');
console.log(JSON.stringify({ report: path.relative(ROOT, repPath), ...summary, games: games.length, excerpt_blocks: report.length }));
