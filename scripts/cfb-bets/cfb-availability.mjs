#!/usr/bin/env node
/**
 * CFB bets lane: availability capture + diff (free sources, read-only).
 *   node scripts/cfb-bets/cfb-availability.mjs            # SBD opt-out tracker + CFP availability report, diff vs last snapshot
 *   node scripts/cfb-bets/cfb-availability.mjs --cfp      # CFP only   (--sbd for SBD only)
 *   node scripts/cfb-bets/cfb-availability.mjs --cfp --watch --until 2026-12-19T15:15 --every 5
 *        polls the CFP report every N minutes until the PT time; logs each new posting (the final report lands ~90 min pre-kick).
 * Sources: SBD 2026 bowl opt-out tracker (HTML; h3 per bowl, "Team:" paragraphs) and the CFP Student-Athlete
 *   Availability Report (collegefootballplayoff.com embeds app.hdintelligence.com; public JSON at /api/get-publish-public).
 * Writes data/cfb-bets/availability/{sbd,cfp}-<YYYYMMDD-HHMM>pt.json, appends reports/cfb-bets/availability-<YYYYMMDD>.md,
 *   overwrites reports/cfb-bets/availability-latest.md. Watch list (players that decide a proposal): config/cfb-availability-watch.json.
 * Runs on Windows (the VM/cloud shells cannot reach SBD). Never places or logs a wager.
 */
import fs from 'node:fs';
import path from 'node:path';

const argv = process.argv.slice(2);
const has = (k) => argv.includes(`--${k}`);
const arg = (k, d) => { const i = argv.indexOf(`--${k}`); return i >= 0 && argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[i + 1] : d; };
const doSbd = has('sbd') || !has('cfp');
const doCfp = has('cfp') || !has('sbd');
const SBD_URL = arg('sbd-url', 'https://www.sportsbettingdime.com/news/college-football/2026-bowl-opt-out-tracker-players-injuries/');
const CFP_API = 'https://app.hdintelligence.com/api/get-publish-public';
const DIR = 'data/cfb-bets/availability';
const UA = { 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) NFL_Dashboard-cfb-bets' };
fs.mkdirSync(DIR, { recursive: true });

const ptNow = () => { const d = new Date(Date.now() - 8 * 3600e3).toISOString(); return { iso: d.slice(0, 16), stamp: d.slice(0, 16).replace(/[-:]/g, '').replace('T', '-') + 'pt', day: d.slice(0, 10).replace(/-/g, '') }; };
const decode = (s) => s.replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&rsquo;|&#8217;/g, "'").replace(/&lsquo;|&#8216;/g, "'")
  .replace(/&ldquo;|&rdquo;|&#8220;|&#8221;|&quot;/g, '"').replace(/&#8211;|&ndash;/g, '-').replace(/&#8212;|&mdash;/g, '—').replace(/&#(\d+);/g, (_, n) => String.fromCharCode(+n)).replace(/\s+/g, ' ').trim();
const latest = (prefix) => fs.readdirSync(DIR).filter(f => f.startsWith(prefix) && f.endsWith('.json')).sort().pop();
const watch = fs.existsSync('config/cfb-availability-watch.json') ? JSON.parse(fs.readFileSync('config/cfb-availability-watch.json', 'utf8')).players || [] : [];
const norm = (s) => String(s || '').toLowerCase().replace(/[^a-z0-9 ]/g, '').replace(/\s+/g, ' ').trim();

// ---------- SBD ----------
export function parseSbd(html) {
  const updated = (html.match(/Updated:\s*([^<]+)</) || [])[1]?.trim() || null;
  const start = html.indexOf('prose-content'); const body = start >= 0 ? html.slice(start) : html;
  const entries = []; let section = null, h4team = null;
  for (const m of body.matchAll(/<(h2|h3|h4|p|li)[^>]*>([\s\S]*?)<\/\1>/g)) {
    const tag = m[1], txt = decode(m[2]);
    if (!txt) continue;
    if (tag === 'h2' || tag === 'h3') { section = txt; h4team = null; continue; }
    if (tag === 'h4') { h4team = txt; continue; }
    const team = (m[2].match(/^\s*<strong>([^<:]{2,40}):\s*<\/strong>/) || m[2].match(/^\s*<strong>([^<]{2,40})<\/strong>\s*:/) || [])[1];
    if (!section || !/bowl|playoff|cfp|round|quarterfinal|semifinal|championship/i.test(section)) continue;
    const letters = txt.replace(/[^A-Za-z]/g, ''); const caps = letters.replace(/[^A-Z]/g, '').length / Math.max(1, letters.length);
    if (/CLAIM PROMO|T&Cs|&middot;|·|^Select a bowl|Find your bowl/i.test(txt) || (letters.length > 20 && caps > 0.6) || /^\S?\s?[A-Z0-9-]{1,3}\s.*Bowl$/.test(txt)) continue;
    entries.push({ section, team: h4team || (team ? decode(team) : null), text: txt });
  }
  return { updated, entries };
}
function diffSbd(prev, cur) {
  const key = (e) => `${e.section}||${e.team || ''}||${e.text}`;
  const P = new Set((prev?.entries || []).map(key)), C = new Set(cur.entries.map(key));
  return { added: cur.entries.filter(e => !P.has(key(e))), removed: (prev?.entries || []).filter(e => !C.has(key(e))) };
}

// ---------- CFP ----------
export function parseCfp(json) {
  const games = [];
  for (const [id, r] of Object.entries(json || {})) {
    const P = (v) => (typeof v === 'string' ? JSON.parse(v) : v);
    const teams = (P(r.games) || []).map(t => ({
      team: t.teamDisplayName || t.teamName,
      listed: (t.rows || []).filter(x => x.status && !/^(available|exempt)$/i.test(x.status)).map(x => ({ player: x.name, status: x.status })),
    }));
    const ft = P(r.footer) || {};
    games.push({ id, report: r.ReportType, posted: `${r.publishDate} ${r.postedTime} ${r.conferenceTimeZone || ''}`.trim(), kick: `${ft.date} ${ft.time} ${r.conferenceTimeZone || ''}`.trim(), venue: ft.venueName || null, teams });
  }
  return { games };
}
function diffCfp(prev, cur) {
  const m = (s) => Object.fromEntries((s?.games || []).flatMap(g => g.teams.flatMap(t => t.listed.map(x => [`${t.team}|${x.player}`, { ...x, team: t.team, report: g.report }]))));
  const A = m(prev), B = m(cur); const out = [];
  for (const [k, v] of Object.entries(B)) if (!A[k]) out.push(`NEW  ${v.team}: ${v.player} — ${v.status}`); else if (A[k].status !== v.status) out.push(`MOVE ${v.team}: ${v.player} — ${A[k].status} -> ${v.status}`);
  for (const [k, v] of Object.entries(A)) if (!B[k]) out.push(`OFF  ${v.team}: ${v.player} (was ${v.status}; now available/unlisted)`);
  const reports = (cur.games || []).map(g => `${g.teams.map(t => t.team).join(' @ ')}: ${g.report} (${g.posted})`);
  const prevReports = new Set((prev?.games || []).map(g => `${g.id}|${g.report}|${g.posted}`));
  const newPostings = (cur.games || []).filter(g => !prevReports.has(`${g.id}|${g.report}|${g.posted}`)).map(g => g.id);
  return { changes: out, reports, newPostings };
}
function watchLines(cfp) {
  const lines = [];
  for (const w of watch) {
    const teamOf = (g) => g.teams.find(t => norm(t.team) === norm(w.team)) || null;
    const g = cfp?.games?.find(teamOf);
    if (!g) { lines.push(`- ${w.name} (${w.team}): no CFP report found for this game (bowl games use SBD/news).`); continue; }
    const t = teamOf(g);
    const hit = t.listed.find(x => norm(x.player).includes(norm(w.name)));
    const st = hit ? hit.status : 'Available (not listed)';
    const final = /final|game ?day|pre-?game/i.test(g.report || '');
    const verdict = /^out/i.test(st) ? `OUT -> ${w.if_out}` : /available/i.test(st) ? `IN -> ${w.if_in}` : `${st} -> undecided; wait for the final (~90 min pre-kick)`;
    lines.push(`- **${w.name}** (${w.pos}, ${w.team}) — ${st} on "${g.report}" posted ${g.posted}${final ? ' [FINAL]' : ''}. ${w.decides}: ${verdict}`);
  }
  return lines;
}

async function runOnce() {
  const now = ptNow(); const md = [`## Availability run ${now.iso} PT`];
  if (doSbd) {
    try {
      const r = await fetch(SBD_URL, { headers: UA, signal: AbortSignal.timeout(30000) });
      if (!r.ok) throw new Error(`SBD HTTP ${r.status}`);
      const cur = parseSbd(await r.text());
      const prevF = latest('sbd-'); const prev = prevF ? JSON.parse(fs.readFileSync(path.join(DIR, prevF), 'utf8')) : null;
      const d = diffSbd(prev, cur);
      fs.writeFileSync(path.join(DIR, `sbd-${now.stamp}.json`), JSON.stringify({ captured_pt: now.iso, url: SBD_URL, ...cur }, null, 1));
      md.push(`### SBD opt-out tracker (page updated ${cur.updated || '?'}; ${cur.entries.length} entries; vs ${prevF || 'no prior snapshot'})`);
      if (!prev) md.push(`- First snapshot (baseline, ${cur.entries.length} entries saved); later runs list only changes.`);
      else for (const e of d.added) md.push(`- NEW [${e.section}] ${e.team ? `**${e.team}:** ` : ''}${e.text.slice(0, 400)}`);
      for (const e of d.removed) md.push(`- GONE [${e.section}] ${e.team ? `${e.team}: ` : ''}${e.text.slice(0, 200)}`);
      if (prev && !d.added.length && !d.removed.length) md.push('- No change.');
    } catch (e) { md.push(`### SBD: FAILED (${e.message})`); }
  }
  let cfpCur = null, newPostings = [];
  if (doCfp) {
    try {
      const r = await fetch(CFP_API, { method: 'POST', headers: { ...UA, 'content-type': 'application/json' }, body: JSON.stringify({ sport: 'Football', organization: 'CFP', conference: 'CFP' }), signal: AbortSignal.timeout(30000) });
      if (!r.ok) throw new Error(`CFP HTTP ${r.status}`);
      cfpCur = parseCfp(await r.json());
      const prevF = latest('cfp-'); const prev = prevF ? JSON.parse(fs.readFileSync(path.join(DIR, prevF), 'utf8')) : null;
      const d = diffCfp(prev, cfpCur); newPostings = d.newPostings;
      fs.writeFileSync(path.join(DIR, `cfp-${now.stamp}.json`), JSON.stringify({ captured_pt: now.iso, source: CFP_API, ...cfpCur }, null, 1));
      md.push(`### CFP availability report (${cfpCur.games.length} games; vs ${prevF || 'no prior snapshot'})`);
      for (const x of d.reports) md.push(`- ${x}`);
      for (const g of cfpCur.games) for (const t of g.teams) md.push(`  - ${t.team}: ${t.listed.map(x => `${x.player} (${x.status})`).join('; ') || 'nobody listed'}`);
      md.push(d.changes.length ? '**Changes:**' : (prev ? '- No status changes.' : '- First snapshot.'));
      for (const c of d.changes) md.push(`- ${c}`);
    } catch (e) { md.push(`### CFP: FAILED (${e.message})`); }
  }
  if (watch.length) { md.push('### Watch list (decides proposals)'); md.push(...watchLines(cfpCur)); }
  const text = md.join('\n') + '\n';
  fs.appendFileSync(`reports/cfb-bets/availability-${now.day}.md`, text + '\n');
  fs.writeFileSync('reports/cfb-bets/availability-latest.md', `# CFB availability — latest run\n\n${text}`);
  console.log(text);
  return { newPostings };
}

if (has('watch')) {
  const until = arg('until'); const every = Number(arg('every', 5));
  if (!until) { console.error('--watch needs --until YYYY-MM-DDTHH:MM (PT)'); process.exit(1); }
  const untilMs = new Date(`${until}:00-08:00`).getTime();
  while (Date.now() < untilMs) {
    const { newPostings } = await runOnce();
    if (newPostings.length) console.log(`>>> new CFP posting(s): ${newPostings.join(', ')}`);
    await new Promise(s => setTimeout(s, every * 60e3));
  }
} else await runOnce();
