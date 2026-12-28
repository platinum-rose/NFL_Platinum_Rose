#!/usr/bin/env node
/**
 * generate-live-tracker-mobile.mjs — phone edition of the Live Tracker.
 *
 * Grades every open REAL ticket (user-placed-wagers-2026.json, paper excluded)
 * against ESPN at build time and writes one self-contained page with the
 * results baked in. The page makes no network calls (it is published as a
 * private claude.ai artifact, whose sandbox blocks fetches), so freshness comes
 * from re-running this script and republishing to the same link.
 *
 *   node scripts/generate-live-tracker-mobile.mjs --week 7
 *   node scripts/generate-live-tracker-mobile.mjs --week 7 --season 2026 --no-paper
 *
 * Writes:
 *   public/live-tracker-mobile.html        page (artifact fragment: no <html>/<head>)
 *   public/live-tracker-mobile-state.json  per-leg grading, for settling tickets
 *   public/hedge-alerts.json               hedge spots (see scripts/lib/hedge-alerts.mjs);
 *                                          new ones print as "ALERT: ..." lines
 *
 * Shows only tickets that are still alive. Settled/burnt tickets, the paper
 * AI card and SuperContest stay on the desktop tracker.
 */
import { readFile, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { buildHedgeAlerts, alertMessage, hedgeDirectionsConflict } from './lib/hedge-alerts.mjs';
import { ESPN_API_BASE, fetchEspnJson } from './lib/espn-http.mjs';
import { wagerSplit } from './lib/wager-splits.mjs';
import { prepareTrackerWagers } from './lib/tracker-wagers.mjs';
import { extractTeamScoringCounts, gradeTeamCountLeg } from './lib/team-scoring-counts.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const args = process.argv.slice(2);
const argVal = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
// --week N, or --week auto to use ESPN's current regular-season week (for scheduled runs).
let WEEK = argVal('--week', 'auto');
let SEASON = argVal('--season', null);
const NO_PAPER = args.includes('--no-paper');
const NO_LIVE = args.includes('--no-live');
const OUT_HTML = path.join(ROOT, argVal('--out', 'public/live-tracker-mobile.html'));
const OUT_STATE = path.join(ROOT, 'public/live-tracker-mobile-state.json');
const OUT_ALERTS = path.join(ROOT, 'public/hedge-alerts.json');
const TZ = 'America/Los_Angeles';

// ---------- team helpers ----------
const ABBR_FIX = { WAS: 'WSH', LVR: 'LV', JAC: 'JAX', LA: 'LAR', OAK: 'LV', SD: 'LAC', ARZ: 'ARI', GNB: 'GB', KAN: 'KC', NWE: 'NE', NOR: 'NO', SFO: 'SF', TAM: 'TB' };
const normAbbr = (a) => { const u = String(a || '').toUpperCase().trim(); return ABBR_FIX[u] || u; };
const NICK = {
  cardinals: 'ARI', falcons: 'ATL', ravens: 'BAL', bills: 'BUF', panthers: 'CAR', bears: 'CHI', bengals: 'CIN', browns: 'CLE',
  cowboys: 'DAL', broncos: 'DEN', lions: 'DET', packers: 'GB', texans: 'HOU', colts: 'IND', jaguars: 'JAX', chiefs: 'KC',
  raiders: 'LV', chargers: 'LAC', rams: 'LAR', dolphins: 'MIA', vikings: 'MIN', patriots: 'NE', saints: 'NO', giants: 'NYG',
  jets: 'NYJ', eagles: 'PHI', steelers: 'PIT', '49ers': 'SF', niners: 'SF', seahawks: 'SEA', buccaneers: 'TB', titans: 'TEN',
  commanders: 'WSH', washington: 'WSH',
};
function teamFromText(text) {
  const t = String(text || '').toLowerCase();
  for (const [nick, ab] of Object.entries(NICK)) if (new RegExp(`\\b${nick}\\b`).test(t)) return ab;
  return null;
}
function parseGame(g) {
  const m = String(g || '').match(/([A-Za-z]{2,4})\s*@\s*([A-Za-z]{2,4})/);
  return m ? { away: normAbbr(m[1]), home: normAbbr(m[2]) } : null;
}
const nameKey = (s) => String(s || '').toLowerCase().replace(/[.'’]/g, '').replace(/\b(jr|sr|ii|iii|iv|v)\b/g, '').replace(/[^a-z ]/g, ' ').replace(/\s+/g, ' ').trim();

// ---------- ESPN ----------
async function loadEvents(weeks) {
  const events = [];
  for (const w of weeks) {
    try {
      const seasonQuery = SEASON ? `dates=${encodeURIComponent(SEASON)}&` : '';
      const sb = await fetchEspnJson(`${ESPN_API_BASE}/scoreboard?${seasonQuery}seasontype=2&week=${w}`);
      if (sb.events != null && !Array.isArray(sb.events)) throw new Error('scoreboard events field is not an array');
      if (!sb.events?.length) console.warn(`scoreboard week ${w}: no events returned`);
      for (const e of sb.events || []) {
        const c = e.competitions[0];
        const side = (ha) => c.competitors.find((x) => x.homeAway === ha);
        const st = c.status;
        events.push({
          id: e.id, week: w, date: e.date,
          away: normAbbr(side('away').team.abbreviation), home: normAbbr(side('home').team.abbreviation),
          awayScore: Number(side('away').score || 0), homeScore: Number(side('home').score || 0),
          awayLines: (side('away').linescores || []).map((l) => Number(l?.value ?? l?.displayValue) || 0),
          homeLines: (side('home').linescores || []).map((l) => Number(l?.value ?? l?.displayValue) || 0),
          halftime: st.type.name === 'STATUS_HALFTIME' || st.type.description === 'Halftime',
          state: st.type.state, // pre | in | post
          completed: !!st.type.completed,
          detail: st.type.shortDetail || st.type.detail || '',
          period: st.period, clock: st.displayClock,
          oddsLine: c.odds?.[0]?.details || '', overUnder: c.odds?.[0]?.overUnder ?? null,
        });
      }
    } catch (err) {
      throw new Error(`scoreboard week ${w} failed; refusing to write tracker output: ${err.message}`, { cause: err });
    }
  }
  return events;
}
const boxCache = new Map();
async function loadBox(ev) {
  if (boxCache.has(ev.id)) return boxCache.get(ev.id);
  let players = null;
  if (ev.state !== 'pre') {
    try {
      const sum = await fetchEspnJson(`${ESPN_API_BASE}/summary?event=${ev.id}`);
      players = new Map();
      players.teamScoringCounts = extractTeamScoringCounts(sum, ev.id);
      for (const t of sum.boxscore?.players || []) {
        const team = normAbbr(t.team?.abbreviation);
        for (const g of t.statistics || []) {
          for (const a of g.athletes || []) {
            const k = nameKey(a.athlete?.displayName);
            if (!k) continue;
            const rec = players.get(k) || { name: a.athlete.displayName, team, groups: {} };
            const vals = {};
            (g.keys || []).forEach((key, i) => { vals[key] = a.stats?.[i]; });
            rec.groups[g.name] = vals;
            players.set(k, rec);
          }
        }
      }
      // First touchdown of the game (scorer is the text before the first yardage number).
      const firstTd = (sum.scoringPlays || []).find((p) => /touchdown/i.test(p.type?.text || '') || /\bTD\b/.test(p.type?.abbreviation || ''));
      players.firstTd = firstTd ? { text: firstTd.text || '', scorer: nameKey(String(firstTd.text || '').split(/\s\d+\s*(yd|yard)/i)[0]) } : null;
    } catch (err) {
      throw new Error(`ESPN box score ${ev.id} failed; refusing to write tracker output: ${err.message}`, { cause: err });
    }
  }
  boxCache.set(ev.id, players);
  return players;
}
// Pregame line from ESPN's pickcenter (DraftKings first). After kickoff this is the closing line.
const oddsCache = new Map();
async function loadOdds(ev) {
  if (oddsCache.has(ev.id)) return oddsCache.get(ev.id);
  let odds = null;
  try {
    const sum = await fetchEspnJson(`${ESPN_API_BASE}/summary?event=${ev.id}`);
    const p = (sum.pickcenter || []).find((x) => /draft/i.test(x.provider?.name || '')) || (sum.pickcenter || [])[0];
    if (p && p.spread != null) {
      odds = {
        provider: p.provider?.name || 'Book', home: ev.home, away: ev.away,
        spreadHome: Number(p.spread), spreadOddsHome: p.homeTeamOdds?.spreadOdds ?? null, spreadOddsAway: p.awayTeamOdds?.spreadOdds ?? null,
        homeML: p.homeTeamOdds?.moneyLine ?? null, awayML: p.awayTeamOdds?.moneyLine ?? null,
        ou: Number(p.overUnder), overOdds: p.overOdds ?? null, underOdds: p.underOdds ?? null,
      };
    }
  } catch (err) {
    throw new Error(`ESPN odds summary ${ev.id} failed; refusing to write tracker output: ${err.message}`, { cause: err });
  }
  oddsCache.set(ev.id, odds);
  return odds;
}

const num = (v) => { const n = parseFloat(String(v ?? '').split(/[/-]/)[0]); return Number.isFinite(n) ? n : 0; };
const frac = (v, i) => { const p = String(v ?? '').split('/'); return Number.isFinite(parseFloat(p[i])) ? parseFloat(p[i]) : 0; };

function findPlayer(players, leg) {
  if (!players) return null;
  const k = nameKey(leg.player || String(leg.selection || '').replace(/\(.*?\).*$/, '').replace(/\s(over|under|\d).*$/i, ''));
  if (players.has(k)) return players.get(k);
  const ALIAS = { 'zonovan knight': 'bam knight', 'cameron skattebo': 'cam skattebo', 'chigoziem okonkwo': 'chig okonkwo' };
  if (ALIAS[k] && players.has(ALIAS[k])) return players.get(ALIAS[k]);
  const [first, ...rest] = k.split(' ');
  const last = rest.join(' ');
  for (const [pk, p] of players) {
    if (last && pk.endsWith(' ' + last) && pk[0] === first?.[0]) return p;
  }
  return null;
}

const STAT = {
  receptions: (g) => num(g.receiving?.receptions),
  receiving_yards: (g) => num(g.receiving?.receivingYards),
  rushing_yards: (g) => num(g.rushing?.rushingYards),
  rushing_receiving_yards: (g) => num(g.rushing?.rushingYards) + num(g.receiving?.receivingYards),
  carries: (g) => num(g.rushing?.rushingAttempts),
  passing_yards: (g) => num(g.passing?.passingYards),
  pass_completions: (g) => frac(g.passing?.['completions/passingAttempts'], 0),
  pass_attempts: (g) => frac(g.passing?.['completions/passingAttempts'], 1),
  passing_touchdowns: (g) => num(g.passing?.passingTouchdowns),
  pass_rush_td: (g) => num(g.passing?.passingTouchdowns) + num(g.rushing?.rushingTouchdowns),
  pass_interceptions: (g) => num(g.passing?.interceptions),
  tackles_assists: (g) => num(g.defensive?.totalTackles),
  sacks: (g) => num(g.defensive?.sacks),
  field_goals_made: (g) => frac(g.kicking?.['fieldGoalsMade/fieldGoalAttempts'], 0),
  kicking_points: (g) => num(g.kicking?.totalKickingPoints),
  sacks_taken: (g) => num(g.passing?.['sacks-sackYardsLost']),
  longest_reception: (g) => num(g.receiving?.longReception),
  touchdowns: (g) => num(g.rushing?.rushingTouchdowns) + num(g.receiving?.receivingTouchdowns)
    + num(g.kickReturns?.kickReturnTouchdowns) + num(g.puntReturns?.puntReturnTouchdowns)
    + num(g.interceptions?.interceptionTouchdowns) + num(g.defensive?.defensiveTouchdowns),
};
const MARKET_STAT = {
  anytime_touchdown: 'touchdowns', touchdowns_2plus: 'touchdowns', touchdowns: 'touchdowns',
  anytime_td: 'touchdowns', two_plus_touchdowns: 'touchdowns', touchdowns_2_plus: 'touchdowns',
  pass_td: 'passing_touchdowns', passing_tds: 'passing_touchdowns',
  completions: 'pass_completions',
  tackles_assists: 'tackles_assists', pass_interceptions: 'pass_interceptions', interceptions_thrown: 'pass_interceptions',
  interceptions: 'pass_interceptions',
  tackles_combined: 'tackles_assists', kicker_points: 'kicking_points',
  rushing_attempts: 'carries', rush_attempts: 'carries',
};
const STAT_LABEL = {
  receptions: 'rec', receiving_yards: 'rec yds', rushing_yards: 'rush yds', carries: 'carries', passing_yards: 'pass yds',
  rushing_receiving_yards: 'rush+rec yds',
  pass_completions: 'cmp', pass_attempts: 'att', passing_touchdowns: 'pass TD', pass_rush_td: 'pass+rush TD', pass_interceptions: 'INT',
  tackles_assists: 'tkl+ast', sacks: 'sacks', field_goals_made: 'FG', kicking_points: 'kick pts', touchdowns: 'TD',
  sacks_taken: 'sacks taken', longest_reception: 'long rec',
};

// Over/under outcome for any counting number (props, team counts, game counts).
function overUnder(out, v, line, dir, final, label) {
  if (dir === 'over') {
    if (v > line) return { ...out, status: 'WON', now: `${v} ${label}`, locked: true, value: v };
    if (final) return { ...out, status: v === line ? 'PUSH' : 'LOST', now: `${v} ${label}`, locked: true, value: v };
    return { ...out, status: 'LIVE', lean: 'behind', now: `${v} ${label} · needs ${Math.floor(line) + 1 - v} more`, locked: false, value: v };
  }
  if (v > line) return { ...out, status: 'LOST', now: `${v} ${label}`, locked: true, value: v };
  if (final) return { ...out, status: v === line ? 'PUSH' : 'WON', now: `${v} ${label}`, locked: true, value: v };
  return { ...out, status: 'LIVE', lean: 'ahead', now: `${v} ${label} · ${Math.ceil(line) - 1 - v} to spare`, locked: false, value: v };
}

// ---------- grading ----------
function findEvent(events, leg) {
  const g = parseGame(leg.game);
  if (!g) return null;
  const cands = events.filter((e) => (e.away === g.away && e.home === g.home) || (e.away === g.home && e.home === g.away));
  if (cands.length <= 1) return cands[0] || null;
  const want = Date.parse(String(leg.game_start || '').replace(' @ ', ' ')) || Date.now();
  return cands.sort((a, b) => Math.abs(Date.parse(a.date) - want) - Math.abs(Date.parse(b.date) - want))[0];
}
const fmtLine = (n) => (n > 0 ? `+${n}` : `${n}`);
const kickoffPT = (iso) => new Date(iso).toLocaleString('en-US', { timeZone: TZ, weekday: 'short', hour: 'numeric', minute: '2-digit' });

// 1H / 2H legs: grade sides and totals off the quarter linescores (2H = Q3 + Q4 + OT)
const HALF_RE = /^(first_half|second_half|1h|2h)_/;
function legHalf(leg) {
  const p = String(leg.period || '').toUpperCase();
  if (p === '1H' || p === '2H') return p;
  const m = String(leg.market || '').replace(/^sgp_/, '');
  return /^(first_half|1h)_/.test(m) ? '1H' : /^(second_half|2h)_/.test(m) ? '2H' : '';
}
function halfView(ev, half) {
  const sum = (arr, from, to) => (arr || []).slice(from, to).reduce((s, v) => s + (Number(v) || 0), 0);
  if (half === '1H') {
    const done = ev.completed || ev.halftime || Number(ev.period) >= 3;
    return { ...ev, awayScore: sum(ev.awayLines, 0, 2), homeScore: sum(ev.homeLines, 0, 2), completed: done };
  }
  const started = ev.completed || (Number(ev.period) >= 3 && !ev.halftime);
  if (!started) return null;
  return { ...ev, awayScore: sum(ev.awayLines, 2), homeScore: sum(ev.homeLines, 2) };
}

async function gradeLeg(leg, events) {
  const preset = String(leg.status || '').toUpperCase();
  if (['WON', 'LOST', 'PUSH', 'VOID'].includes(preset)) return { status: preset, now: leg.grading_note ? 'graded' : '', locked: true };
  if (leg.market === 'open_slot' || preset === 'OPEN') {
    return { status: 'OPEN', now: 'Reserved for a future game', locked: false };
  }
  const half = legHalf(leg);
  if (half) {
    const fullEv = findEvent(events, leg);
    if (!fullEv) return { status: 'CHECK', now: 'game not found on ESPN', locked: false };
    if (fullEv.state === 'pre') return { eventId: fullEv.id, status: 'PENDING', now: kickoffPT(fullEv.date), locked: false };
    const hv = halfView(fullEv, half);
    if (!hv) return { eventId: fullEv.id, status: 'PENDING', now: '2nd half · after halftime', locked: false };
    const m = String(leg.market || '').replace(/^sgp_/, '').replace(HALF_RE, '');
    const r = await gradeLeg({ ...leg, market: m, period: '' }, events.map((e) => (e.id === fullEv.id ? hv : e)));
    return { ...r, now: r.now ? `${half} · ${r.now}` : half };
  }
  const ev = findEvent(events, leg);
  if (String(leg.grading || '').startsWith('manual:') && !['team_touchdowns', 'team_field_goals'].includes(leg.market)) return { eventId: ev?.id, status: 'CHECK', now: leg.grading, locked: false };
  if (!ev) return { status: 'CHECK', now: 'game not found on ESPN', locked: false };
  const out = { eventId: ev.id };
  if (ev.state === 'pre') return { ...out, status: 'PENDING', now: kickoffPT(ev.date), locked: false };
  const final = ev.completed;
  const market = String(leg.market || '').replace(/^sgp_/, '').replace(/^alternate_/, '').replace(/^(first_td|first_touchdown_scorer)$/, 'first_touchdown');
  const sel = String(leg.selection || '');
  const total = ev.awayScore + ev.homeScore;

  if (market === 'team_touchdowns' || market === 'team_field_goals') {
    const players = await loadBox(ev);
    return { ...out, ...gradeTeamCountLeg({ ...leg, eventId: ev.id }, players?.teamScoringCounts) };
  }

  if (market === 'spread' || market === 'moneyline') {
    const team = normAbbr(leg.team) || teamFromText(sel);
    if (team !== ev.away && team !== ev.home) return { ...out, status: 'CHECK', now: 'team not matched', locked: false };
    const mine = team === ev.home ? ev.homeScore : ev.awayScore;
    const theirs = team === ev.home ? ev.awayScore : ev.homeScore;
    const line = market === 'spread' ? Number(leg.line ?? 0) : 0;
    const adj = mine - theirs + line;
    const now = market === 'spread' ? `${team} ${mine}-${theirs} · ${adj > 0 ? 'covering by ' + adj : adj === 0 ? 'on the number' : 'short by ' + -adj}` : `${team} ${mine}-${theirs}`;
    if (final) return { ...out, status: adj > 0 ? 'WON' : adj === 0 ? 'PUSH' : 'LOST', now, locked: true };
    return { ...out, status: 'LIVE', lean: adj > 0 ? 'ahead' : 'behind', now, locked: false };
  }
  if (market === 'total' || market === 'total_points') {
    const line = Number(leg.line);
    const dir = leg.direction || (/\bu(nder)?\s?\d/i.test(sel) ? 'under' : 'over');
    if (dir === 'over') {
      if (total > line) return { ...out, status: 'WON', value: total, now: `total ${total}`, locked: true };
      if (final) return { ...out, status: total === line ? 'PUSH' : 'LOST', value: total, now: `total ${total}`, locked: true };
      return { ...out, status: 'LIVE', lean: 'behind', value: total, now: `total ${total} · needs ${Math.floor(line) + 1 - total} more`, locked: false };
    }
    if (total > line) return { ...out, status: 'LOST', value: total, now: `total ${total}`, locked: true };
    if (final) return { ...out, status: total === line ? 'PUSH' : 'WON', value: total, now: `total ${total}`, locked: true };
    return { ...out, status: 'LIVE', lean: 'ahead', value: total, now: `total ${total} · ${Math.ceil(line) - 1 - total} pts of room`, locked: false };
  }

  // game- and team-level counts from the box score
  if (market === 'game_field_goals' || market === 'first_touchdown') {
    const players = await loadBox(ev);
    if (!players) return { ...out, status: 'CHECK', now: 'box score unavailable', locked: false };
    const line = Number(leg.line ?? 0.5);
    const dir = leg.direction || 'over';
    if (market === 'game_field_goals') {
      let fg = 0;
      for (const p of players.values()) fg += STAT.field_goals_made(p.groups);
      return overUnder(out, fg, line, dir, final, 'FG (both teams)');
    }
    // first_touchdown
    const ft = players.firstTd;
    if (!ft) return final ? { ...out, status: 'LOST', now: 'no touchdowns scored', locked: true } : { ...out, status: 'LIVE', lean: 'behind', now: 'no TD scored yet', locked: false };
    const me = nameKey(leg.player || sel.replace(/\sfirst\s+td.*$/i, ''));
    const hit = ft.scorer === me || (me && ft.scorer.endsWith(me.split(' ').slice(1).join(' ')) && ft.scorer[0] === me[0]);
    return { ...out, status: hit ? 'WON' : 'LOST', now: `first TD: ${String(ft.text).slice(0, 60)}`, locked: true };
  }

  // player props
  const statKey = MARKET_STAT[leg.market] || leg.target_stat || leg.market;
  const getter = STAT[MARKET_STAT[statKey] || statKey];
  if (!getter) return { ...out, status: 'CHECK', now: `grade by hand (${leg.market})`, locked: false };
  const players = await loadBox(ev);
  const p = findPlayer(players, leg);
  const label = STAT_LABEL[MARKET_STAT[statKey] || statKey] || statKey;
  if (!p) {
    if (final) return { ...out, status: 'CHECK', now: 'not in final box score (inactive?)', locked: false };
    return { ...out, status: 'LIVE', lean: 'behind', now: `0 ${label} · not in box score yet`, locked: false, value: 0 };
  }
  const value = getter(p.groups);
  // A receipt's "0.5+ Total Sacks" includes a shared half-sack. Keep ordinary
  // over/under sack lines separate: those still use the strict comparison below.
  const sacksAtLeast = market === 'sacks' && (leg.direction || 'over') === 'over'
    ? sel.match(/\b(\d+(?:\.\d+)?)\+\s+(?:total\s+)?sacks?\b/i) : null;
  if (sacksAtLeast) {
    const threshold = Number(sacksAtLeast[1]);
    if (value >= threshold) return { ...out, status: 'WON', now: `${value} ${label}`, locked: true, value };
    if (final) return { ...out, status: 'LOST', now: `${value} ${label}`, locked: true, value };
    return { ...out, status: 'LIVE', lean: 'behind', now: `${value} ${label} · needs ${threshold - value} more`, locked: false, value };
  }
  return overUnder(out, value, Number(leg.line ?? 0.5), leg.direction || 'over', final, label);
}

const legTeams = (leg) => {
  const t = normAbbr(leg.team) || teamFromText(leg.selection);
  return t ? [t] : [];
};

function summarizeTicket(t, graded) {
  const legs = graded;
  const counts = { WON: 0, LOST: 0, PUSH: 0, LIVE: 0, PENDING: 0, CHECK: 0, VOID: 0, OPEN: 0 };
  legs.forEach((g) => { counts[g.status] = (counts[g.status] || 0) + 1; });
  if (t.round_robin?.combinations?.length) {
    const byTeam = new Map();
    const byNum = new Map();
    t.legs.forEach((l, i) => { legTeams(l).forEach((tm) => byTeam.set(tm, legs[i])); byNum.set(Number(l.leg_num ?? i + 1), legs[i]); });
    let alive = 0; let cashed = 0; let wonUsd = 0; let maxUsd = 0;
    for (const c of t.round_robin.combinations) {
      const gs = c.leg_nums?.length ? c.leg_nums.map((n) => byNum.get(Number(n))) : c.teams.map((tm) => byTeam.get(normAbbr(tm)));
      if (gs.some((g) => !g)) { alive++; maxUsd += c.to_win_usd + c.stake_usd; continue; }
      if (gs.some((g) => g.status === 'LOST')) continue;
      if (gs.every((g) => ['WON', 'PUSH', 'VOID'].includes(g.status))) { cashed++; wonUsd += c.to_win_usd + c.stake_usd; maxUsd += c.to_win_usd + c.stake_usd; continue; }
      alive++; maxUsd += c.to_win_usd + c.stake_usd;
    }
    const total = t.round_robin.combinations.length;
    const state = alive > 0 ? 'open' : cashed > 0 ? 'cashed' : 'burnt';
    return { kind: 'rr', state, counts, alive, cashed, total, returnedUsd: +wonUsd.toFixed(2), maxProfitUsd: +(maxUsd - Number(t.stake_usd || 0)).toFixed(2) };
  }
  const state = counts.LOST > 0 ? 'burnt' : legs.every((g) => ['WON', 'PUSH', 'VOID'].includes(g.status)) ? 'cashed' : 'open';
  return { kind: 'parlay', state, counts };
}

// ---------- page (styled to match the desktop Live Tracker: navy cards, blue/green accents) ----------
const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const usd = (n) => `$${Number(n || 0).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
const BOOK_SHORT_NAME = { Bookmaker: 'BKR', BetOnline: 'BEO', 'DraftKings Predictions': 'DKP', DraftKings: 'DK', FanDuel: 'FD', Bovada: 'BOV' };
const STATUS_ORDER = { LIVE: 0, CHECK: 1, PENDING: 2, LOST: 3, WON: 4, PUSH: 5, VOID: 6, OPEN: 7 };
const TEAM_NAME = {};
for (const [nick, ab] of Object.entries(NICK)) if (!TEAM_NAME[ab] && nick !== 'niners' && nick !== 'washington') TEAM_NAME[ab] = nick === '49ers' ? '49ers' : nick[0].toUpperCase() + nick.slice(1);
const TEAM_COLOR = {
  ARI: '#97233F', ATL: '#A71930', BAL: '#5B3FBF', BUF: '#1F5BD6', CAR: '#0085CA', CHI: '#C83803', CIN: '#FB4F14', CLE: '#FF3C00',
  DAL: '#2D5BD1', DEN: '#FB4F14', DET: '#0076B6', GB: '#FFB612', HOU: '#A71930', IND: '#1F5BD6', JAX: '#006778', KC: '#E31837',
  LAC: '#0080C6', LAR: '#2D5BD1', LV: '#A5ACAF', MIA: '#008E97', MIN: '#4F2683', NE: '#C60C30', NO: '#D3BC8D', NYG: '#1F4BD6',
  NYJ: '#125740', PHI: '#004C54', PIT: '#FFB612', SEA: '#69BE28', SF: '#AA0000', TB: '#D50A0A', TEN: '#4B92DB', WSH: '#5A1414',
};
const DARK_TEXT = new Set(['GB', 'LV', 'NO', 'PIT', 'SEA']);
const teamChip = (ab) => `<span class="tchip" style="background:${TEAM_COLOR[ab] || '#334155'};color:${DARK_TEXT.has(ab) ? '#0B1120' : '#fff'}">${esc(ab)}</span>`;
const timePT = (iso) => new Date(iso).toLocaleString('en-US', { timeZone: TZ, hour: 'numeric', minute: '2-digit' }) + ' PT';

function clockChip(ev) {
  if (!ev) return '';
  if (ev.state === 'pre') return `<span class="chip time">${esc(timePT(ev.date))}</span>`;
  if (ev.state === 'in') return `<span class="chip live"><i class="pulse"></i>${esc(ev.detail)}</span>`;
  return `<span class="chip final">${esc(ev.detail || 'Final')}</span>`;
}

function legName(leg) {
  const sel = String(leg.selection || '');
  const p = String(leg.player || '');
  if (p && sel.startsWith(p)) {
    const rest = sel.slice(p.length).trim();
    return `<b>${esc(p)}</b>${rest ? ` • ${esc(rest)}` : ''}`;
  }
  return `<b>${esc(sel)}</b>`;
}

function legRow(leg, g, ev) {
  const cls = { WON: 'hit', PUSH: 'push', VOID: 'push', LOST: 'burnt', LIVE: 'live', PENDING: 'pending', CHECK: 'check' }[g.status] || 'pending';
  const mark = { hit: '✓', push: '=', burnt: '✕', check: '!' }[cls] || '';
  const hasNum = Number.isFinite(g.value) && leg.line != null && !/spread|moneyline/.test(String(leg.market));
  let progress = '';
  if (hasNum) {
    const line = Number(leg.line);
    const over = (leg.direction || 'over') === 'over';
    const target = over ? Math.floor(line) + 1 : line;
    const pct = Math.max(0, Math.min(100, (g.value / (target || 1)) * 100));
    const tail = cls === 'hit' ? ' ✅' : cls === 'burnt' ? ' ❌' : '';
    const fill = cls === 'hit' ? 'green' : cls === 'burnt' ? 'red' : over ? 'blue' : 'amber';
    progress = `<div class="prog-row"><span>Stat Progress${over ? '' : ' (under)'}</span><b>${g.value} / ${leg.team_market && over ? target : line}${tail}</b></div>
      <div class="pbar"><i class="${fill}" style="width:${pct.toFixed(0)}%"></i></div>`;
  } else if (g.status === 'OPEN') {
    progress = `<div class="prog-row"><span>Open spot</span><b class="${cls}">${esc(g.now)}</b></div>`;
  } else if (g.status !== 'PENDING' || !ev) {
    progress = `<div class="prog-row"><span>${g.status === 'CHECK' ? 'Needs a hand grade' : 'Score'}</span><b class="${cls}">${esc(g.now || '')}</b></div>`;
  }
  return `<div class="leg-item ${cls}">
    <span class="chk" aria-hidden="true">${mark}</span>
    <div class="leg-body">
      <div class="leg-name">${legName(leg)}</div>
      <div class="leg-meta">${clockChip(ev)}<span class="leg-game">${esc(leg.game)}</span></div>
      ${progress}
    </div></div>`;
}

function ticketCard(t, graded, sum, evById) {
  const order = t.legs.map((l, i) => i).sort((a, b) => (STATUS_ORDER[graded[a].status] ?? 9) - (STATUS_ORDER[graded[b].status] ?? 9));
  const c = sum.counts;
  const left = c.LIVE + c.PENDING + c.CHECK;
  const done = c.WON + c.PUSH + (c.VOID || 0);
  const fixedLegs = t.legs.length - c.OPEN;
  const openSpots = c.OPEN ? ` · ${c.OPEN} open spot${c.OPEN === 1 ? '' : 's'}` : '';
  const line = sum.state === 'burnt' ? `Burnt · ${c.LOST} missed · ${done} hit` : sum.state === 'cashed' ? `Cashed · ${done} hit` : sum.kind === 'rr'
    ? `${sum.alive} of ${sum.total} combos alive${sum.cashed ? ` · ${sum.cashed} cashed (${usd(sum.returnedUsd)} back)` : ''}`
    : `${done} of ${fixedLegs} hit · ${left} to go${c.LIVE ? ` · ${c.LIVE} live` : ''}${openSpots}`;
  const toWin = sum.kind === 'rr' ? sum.maxProfitUsd : t.potential_profit_usd;
  let title = String(t.game_title || t.game || t.ticket_type || t.id).replace(/^Platinum Rose AI paper:\s*/, '');
  if (title.length > 90 && title.includes(':')) title = title.slice(0, title.indexOf(':'));
  const legsLabel = sum.kind === 'rr' ? `Round robin (${t.legs.length} picks)` : `${t.category || 'Parlay'} (${t.legs.length} legs)`;
  const funding = String(t.funding_type || 'cash').toUpperCase();
  const pct = sum.kind === 'rr' ? (sum.cashed / sum.total) * 100 : (done / t.legs.length) * 100;
  const tid = t.ticket_number || t.id;
  const badges = t.is_paper
    ? `<span class="badge badge-paper">📝 Imaginary</span>${t.card_section ? `<span class="badge badge-id">Card §${esc(t.card_section)}</span>` : ''}`
    : `<span class="badge badge-cash">${esc(funding)}</span><span class="badge badge-id">${t.ticket_number ? '#' + esc(t.ticket_number) : 'Ticket # not supplied'}</span>`;
  return `<details class="bet-card${t.is_paper ? ' paper' : ''}" id="t-${esc(tid)}">
  <summary>
    <div class="card-header"><div class="card-title" title="${esc(t.game_title || t.game || title)}">${esc(title)}</div><span class="chev" aria-hidden="true">▾</span></div>
    <div class="card-subtitle">${esc(t.book)} • ${esc(legsLabel)}</div>
    <div class="badges">${badges}${c.CHECK ? '<span class="badge badge-check">check leg</span>' : ''}</div>
    ${t.owner && t.ownership_type === 'solo' ? `<div class="badge">${esc(t.owner)} SOLO</div>` : ''}
    ${t.historical_backfill ? `<p class="card-line">Historical ${esc(t.date)} snapshot · added after kickoff · reference prices</p>` : ''}
    ${(t.priced_components || []).filter(c => c.type === 'sgp').map(c => `<p class="card-line">${c.leg_nums.length}-leg SGP ${esc(c.price)}: ${c.leg_nums.map(n => esc(t.legs.find(l => l.leg_num === n)?.selection || 'Leg ' + n)).join(' + ')}</p>`).join('')}
    ${t.is_split ? `<div class="badge">🤝 ${esc(wagerSplit(t).label)}</div><p class="card-line">${esc(wagerSplit(t).note)}</p>` : ''}
    <div class="money-row">
      <div><small>Stake:</small><b>${usd(t.stake_usd)}</b></div>
      <div><small>Odds:</small><b class="odds">${esc(t.odds_american || (sum.kind === 'rr' ? 'RR' : '—'))}</b></div>
      <div><small>To Win:</small><b class="towin">${t.payout_status === 'pending_confirmation' ? 'Pending confirmation' : usd(toWin)}</b></div>
    </div>
    <div class="progress-bar-wrap"><div class="progress-fill" style="width:${pct.toFixed(0)}%"></div></div>
    <div class="card-line">${esc(line)}</div>
  </summary>
  <div class="card-legs">${order.map((i) => legRow(t.legs[i], graded[i], evById.get(graded[i].eventId))).join('')}</div>
</details>`;
}

function gameCard(e) {
  const pre = e.state === 'pre';
  const lead = (ab, mine, theirs) => (!pre && mine > theirs ? ' lead' : '');
  const odds = [e.oddsLine, e.overUnder != null ? `O/U ${e.overUnder}` : ''].filter(Boolean).join(' • ');
  return `<a class="game-card ${e.state}" href="https://www.espn.com/nfl/game/_/gameId/${e.id}" target="_blank" rel="noopener">
    <div class="gc-top">${clockChip(e)}</div>
    <div class="gc-team${lead(e.away, e.awayScore, e.homeScore)}">${teamChip(e.away)}<span>${esc(TEAM_NAME[e.away] || e.away)}</span><b>${pre ? '' : e.awayScore}</b></div>
    <div class="gc-team${lead(e.home, e.homeScore, e.awayScore)}">${teamChip(e.home)}<span>${esc(TEAM_NAME[e.home] || e.home)}</span><b>${pre ? '' : e.homeScore}</b></div>
    ${odds ? `<div class="gc-odds">${esc(odds)}</div>` : ''}
  </a>`;
}

function paperRow(o, evById) {
  const r = o.sum.state === 'cashed' ? 'hit' : 'burnt';
  const title = String(o.t.game_title || '').replace(/^Platinum Rose AI paper:\s*/, '');
  return `<div>${ticketCard(o.t, o.graded, o.sum, evById)}<div class="paper-row"><span class="pr-title">Paper P&amp;L</span><span class="pr-pl ${r}">${o.pl == null ? 'Payout unknown' : (o.pl >= 0 ? '+' : '−') + usd(Math.abs(o.pl))}</span></div></div>`;
}

function paperSection(paper, evById) {
  if (!paper.all.length) return '';
  const pl = paper.settled.reduce((a, o) => a + o.pl, 0);
  const unpriced = paper.settled.filter(o => o.pl == null).length;
  return `<details class="paper-wrap" id="paper-section" open>
  <summary class="slips-h paper-h"><span class="dot purple" aria-hidden="true"></span><span>📝 Imaginary · Platinum AI Card (${paper.all.length} total · ${paper.open.length} live)</span><span class="chev" aria-hidden="true">▾</span></summary>
  <p class="paper-note">Not placed. Kept out of Cash Risk and Potential Win. Paper record so far: ${paper.settled.filter((o) => o.sum.state === 'cashed').length} cashed, ${paper.settled.filter((o) => o.sum.state === 'burnt').length} burnt, <b class="${pl >= 0 ? 'hit' : 'burnt'}">${pl >= 0 ? '+' : '−'}${usd(Math.abs(pl))}</b> known paper P&amp;L.${unpriced ? ` ${unpriced} settled slip(s) have an unknown payout and are excluded from P&amp;L.` : ''} Open paper risk ${usd(paper.risk)} to win ${usd(paper.toWin)} where priced.</p>
  <div class="list" id="paper-list">${paper.open.map((o) => ticketCard(o.t, o.graded, o.sum, evById)).join('\n') || '<div class="empty">Every paper ticket has settled.</div>'}</div>
  ${paper.settled.length ? `<details class="paper-settled" id="paper-settled"><summary>Settled paper tickets (${paper.settled.length}) — expand for slips and legs</summary><div class="paper-rows">${paper.settled.map(o => paperRow(o, evById)).join('')}</div></details>` : ''}
</details>`;
}

const money = (n) => `$${Math.round(Number(n) || 0).toLocaleString('en-US')}`;
const pct = (p) => `${Math.round((p || 0) * 100)}%`;
function alertsSection(alerts, evById) {
  if (!alerts.length) return '';
  const byGame = new Map();
  for (const a of alerts) { if (!byGame.has(a.eventId)) byGame.set(a.eventId, []); byGame.get(a.eventId).push(a); }
  const cards = [...byGame.entries()].map(([evId, list]) => {
    const ev = evById.get(evId);
    const gap = list.find((a) => a.type === 'game_gap');
    const singles = list.filter((a) => a.type === 'last_game');
    const line = (gap || singles[0]).line || '';
    let html = `<div class="alert-card">
      <div class="ac-top">${clockChip(ev)}<b>${esc((gap || singles[0]).game)}</b>${line ? `<span class="ac-line">${esc(line)}</span>` : ''}</div>`;
    if (gap) {
      const rows = [...new Set(gap.table.map((c) => c.margin))];
      const cell = (c) => `<td class="${c.dead ? 'dead' : ''}"><b>${money(c.avgReturn)}</b><small>${pct(c.prob)}</small></td>`;
      html += `<p class="ac-lead"><b>${pct(gap.pDead)}</b> chance this game pays back under ${money(gap.deadLine)} of a possible ${money(gap.maxReturn)} (expected ${money(gap.expectedReturn)}).</p>
      <div class="ac-table"><table><thead><tr><th>Result</th><th>${esc(gap.table[0].total)}</th><th>${esc(gap.table[1].total)}</th></tr></thead><tbody>
      ${rows.map((r) => { const cs = gap.table.filter((c) => c.margin === r); return `<tr><th>${esc(r)}</th>${cell(cs[0])}${cell(cs[1])}</tr>`; }).join('')}
      </tbody></table></div>
      <div class="ac-hedge"><span class="ac-k">Best cover</span><b>${esc(gap.hedge.market)} (${esc(gap.hedge.price)}${gap.hedge.priceSource === 'est' ? ', est.' : ''})</b>
        <span>Half ${money(gap.hedge.half.stake)} → +${money(gap.hedge.half.ifHedge)} if it hits · Full ${money(gap.hedge.full.stake)} → +${money(gap.hedge.full.ifHedge)}</span>
        <span class="ac-cost">Covers ${pct(gap.hedge.covers)} of the dead results. Full size costs about ${money(gap.hedge.evCost)} on average.</span></div>
      ${gap.propsRiding.length ? `<p class="ac-note">Also riding on this game (props, not modelled): ${gap.propsRiding.map((t) => esc(t.title)).join('; ')}.</p>` : ''}`;
    }
    html += singles.map((a) => {
      const conflict = gap && hedgeDirectionsConflict(a.hedge?.market, gap.hedge.market);
      const h = a.hedge || {};
      return `<div class="ac-ticket">
        <div class="ac-t1"><b>${esc(a.book)} ${money(a.pay)}</b> needs ${esc(a.needs.join(' + '))}${a.pHit != null ? ` · ${pct(a.pHit)} to hit` : ''}</div>
        <div class="ac-t2">${esc(a.ticket)}</div>
        ${h.market ? `<div class="ac-t3">Hedge <b>${esc(h.market)} (${esc(h.price)}${h.priceSource === 'est' ? ', est.' : h.priceSource === 'assumed' ? ', assumed' : ''})</b>: ${money(h.full.stake)} locks ${money(h.full.ifHedge)} either way · half ${money(h.half.stake)} → ${money(h.half.ifTicket)} / ${money(h.half.ifHedge)}</div>` : ''}
        ${h.note ? `<div class="ac-note">${esc(h.note)}</div>` : ''}
        ${conflict ? '<div class="ac-warn">This points the opposite way from the game cover above. Pick one direction; stacking both cancels out.</div>' : ''}
      </div>`;
    }).join('');
    return html + '</div>';
  }).join('');
  return `<section class="alerts" aria-label="Hedge alerts">
    <div class="alerts-h"><span>⚠️ Hedge Watch (${alerts.length})</span></div>
    ${cards}
    <p class="ac-foot">Lines are ESPN's DraftKings pregame/closing numbers; "est." is a model price for an alt line, so check your book. In live games, use the live line. Hedges trade a little expected value for a smaller worst case.</p>
  </section>`;
}

function page({ open, settledCounts, games, builtAt, totals, evById, paper, alerts = [] }) {
  const builtIso = builtAt.toISOString();
  const builtLabel = 'Graded ' + builtAt.toLocaleString('en-US', { timeZone: TZ, hour: 'numeric', minute: '2-digit' });
  return `<!DOCTYPE html>
<title>Platinum Rose Road Tracker</title>
<meta name="claude:search" content="A phone-sized tracker for open sports bets: each ticket lists its legs with live scores, stat progress bars and won or lost marks. It shows cash at risk and potential winnings, and re-reads box scores during games on a timer or with a refresh button. Similar to a sportsbook's my-bets screen.">
<meta charset="UTF-8">
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
/* Layout: desktop Live Tracker palette on one phone column: header panel, game board strip, slip cards with leg boxes. Single dark look, same as desktop. */
:root {
  --bg-main: #0B1120; --bg-card: #151F32; --bg-leg: #111A2B; --bg-chip: #1E293B; --border: #273752;
  --blue: #3B82F6; --green: #10B981; --gold: #F59E0B; --cyan: #38BDF8; --purple: #818CF8; --red: #EF4444;
  --text: #F8FAFC; --muted: #94A3B8;
  --font: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  color-scheme: dark;
}
* { box-sizing: border-box; }
body { background: var(--bg-main); color: var(--text); font: 14px/1.5 var(--font); -webkit-tap-highlight-color: transparent; }
body::before { content: ""; position: fixed; inset: 0 0 auto; height: env(safe-area-inset-top, 0px); z-index: 10; background: var(--bg-main); }
.wrap { padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); max-width: 640px; margin: 0 auto; }
.top { position: sticky; top: env(safe-area-inset-top, 0px); z-index: 5; background: var(--bg-main); padding-block: 10px 6px; }
.panel { background: linear-gradient(180deg, #16213A, var(--bg-card)); border: 1px solid var(--border); border-radius: 12px; padding: 12px 14px; display: grid; gap: 10px; box-shadow: 0 8px 24px rgba(0,0,0,.35); }
.title-row { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.title-row h1 { margin: 0; font-size: 17px; font-weight: 800; letter-spacing: -.01em; }
.dot { width: 9px; height: 9px; border-radius: 50%; background: var(--green); box-shadow: 0 0 0 3px rgba(16,185,129,.2); flex: 0 0 auto; }
.fresh { font-size: 12px; color: var(--muted); }
.fresh.stale { color: var(--gold); }
#live-status.ok { color: var(--green); } #live-status.warn { color: var(--gold); }
.kpis { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }
.kpi small { display: block; font-size: 10.5px; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; color: var(--muted); }
.kpi b { font-size: 19px; font-weight: 800; font-variant-numeric: tabular-nums; }
.kpi b.blue { color: var(--blue); } .kpi b.green { color: var(--green); }
.board-h, .slips-h { display: flex; align-items: center; justify-content: space-between; gap: 8px; margin: 14px 0 8px; font-size: 13px; font-weight: 800; letter-spacing: .04em; text-transform: uppercase; }
.board-h span:last-child { color: var(--muted); font-weight: 600; text-transform: none; letter-spacing: 0; font-size: 12px; }
.slips-h { justify-content: flex-start; }
.games { display: flex; gap: 8px; overflow-x: auto; padding-bottom: 4px; scrollbar-width: none; }
.games::-webkit-scrollbar { display: none; }
.game-card { flex: 0 0 auto; width: 168px; display: grid; gap: 6px; padding: 10px; border-radius: 10px; background: var(--bg-card); border: 1px solid var(--border); color: var(--text); text-decoration: none; }
.game-card.in { border-color: rgba(245,158,11,.55); }
.gc-team { display: grid; grid-template-columns: auto 1fr auto; align-items: center; gap: 8px; font-size: 13px; color: var(--muted); }
.gc-team.lead { color: var(--text); }
.gc-team b { font-size: 15px; font-weight: 800; color: var(--text); font-variant-numeric: tabular-nums; }
.gc-odds { font-size: 11px; color: var(--muted); border-top: 1px solid var(--border); padding-top: 6px; }
.tchip { font-size: 10.5px; font-weight: 800; padding: 1px 5px; border-radius: 4px; min-width: 32px; text-align: center; letter-spacing: .02em; }
.chip { display: inline-flex; align-items: center; gap: 5px; font-size: 11px; font-weight: 700; padding: 2px 8px; border-radius: 6px; white-space: nowrap; }
.chip.time { background: rgba(59,130,246,.15); color: #93C5FD; border: 1px solid rgba(59,130,246,.4); }
.chip.live { background: rgba(245,158,11,.14); color: var(--gold); border: 1px solid rgba(245,158,11,.45); }
.chip.final { background: var(--bg-chip); color: var(--muted); border: 1px solid var(--border); }
.pulse { width: 7px; height: 7px; border-radius: 50%; background: var(--gold); animation: pulse 1.4s ease-in-out infinite; }
@keyframes pulse { 50% { opacity: .25; } }
.slips-h .dot { animation: pulse 1.8s ease-in-out infinite; }
.list { display: grid; gap: 12px; padding-bottom: 20px; }
.bet-card { background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; overflow: hidden; }
.bet-card > summary { list-style: none; cursor: pointer; padding: 14px; display: grid; gap: 6px; }
.bet-card > summary::-webkit-details-marker { display: none; }
.bet-card > summary:focus-visible { outline: 2px solid var(--blue); outline-offset: -2px; border-radius: 12px; }
.card-header { display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; }
.card-title { flex: 1; min-width: 0; font-size: 15px; font-weight: 700; line-height: 1.35; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.chev { color: var(--muted); transition: transform .2s; padding-top: 2px; }
.bet-card[open] .chev { transform: rotate(180deg); }
.card-subtitle { font-size: 12px; color: var(--muted); }
.badges { display: flex; flex-wrap: wrap; gap: 6px; }
.badge { font-size: 10.5px; font-weight: 700; padding: 2px 6px; border-radius: 4px; text-transform: uppercase; }
.badge-cash { background: var(--bg-chip); color: #E2E8F0; }
.badge-id { background: transparent; color: var(--muted); border: 1px solid var(--border); text-transform: none; font-variant-numeric: tabular-nums; }
.badge-check { background: rgba(245,158,11,.15); color: var(--gold); }
.money-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 4px; }
.money-row small { display: block; font-size: 12px; color: var(--text); opacity: .85; }
.money-row b { font-size: 15px; font-weight: 800; font-variant-numeric: tabular-nums; }
.money-row b.odds { color: var(--cyan); } .money-row b.towin { color: var(--green); }
.progress-bar-wrap { background: var(--bg-chip); border-radius: 999px; height: 6px; overflow: hidden; margin-top: 4px; }
.progress-fill { background: var(--blue); height: 100%; }
.card-line { font-size: 12px; color: var(--muted); }
.card-legs { display: grid; gap: 8px; padding: 0 12px 12px; }
.leg-item { display: grid; grid-template-columns: 20px 1fr; gap: 10px; padding: 10px 12px; border-radius: 10px; background: var(--bg-leg); border: 1px solid var(--border); }
.leg-item.hit { border-color: rgba(16,185,129,.45); }
.leg-item.burnt { border-color: rgba(239,68,68,.45); opacity: .8; }
.leg-item.live { border-color: rgba(245,158,11,.45); }
.chk { width: 18px; height: 18px; border-radius: 50%; border: 2px solid #CBD5E1; background: #E2E8F0; margin-top: 2px; display: grid; place-items: center; font-size: 11px; font-weight: 900; color: #fff; line-height: 1; }
.leg-item.hit .chk, .leg-item.push .chk { background: var(--green); border-color: var(--green); }
.leg-item.burnt .chk { background: var(--red); border-color: var(--red); }
.leg-item.live .chk { background: transparent; border-color: var(--gold); }
.leg-item.check .chk { background: var(--gold); border-color: var(--gold); color: #0B1120; }
.leg-body { min-width: 0; display: grid; gap: 6px; }
.leg-name { font-size: 13.5px; line-height: 1.35; overflow-wrap: anywhere; }
.leg-name b { font-weight: 700; }
.leg-meta { display: flex; flex-wrap: wrap; align-items: center; gap: 6px 8px; }
.leg-game { font-size: 11.5px; color: var(--muted); }
.prog-row { display: flex; justify-content: space-between; gap: 10px; font-size: 12px; color: var(--muted); }
.prog-row b { color: var(--text); font-weight: 700; font-variant-numeric: tabular-nums; text-align: right; overflow-wrap: anywhere; }
.prog-row b.hit { color: var(--green); } .prog-row b.burnt { color: var(--red); } .prog-row b.live { color: var(--gold); }
.pbar { background: var(--bg-chip); border-radius: 999px; height: 5px; overflow: hidden; margin-top: -2px; }
.pbar i { display: block; height: 100%; background: var(--blue); }
.pbar i.green { background: var(--green); } .pbar i.red { background: var(--red); } .pbar i.amber { background: var(--gold); }
.empty { padding: 28px 16px; text-align: center; color: var(--muted); background: var(--bg-card); border: 1px dashed var(--border); border-radius: 12px; }
footer { color: var(--muted); font-size: 12px; padding-block: 4px 32px; display: grid; gap: 6px; }
.badge-paper { background: rgba(129,140,248,.16); color: var(--purple); border: 1px solid rgba(129,140,248,.45); text-transform: none; }
.bet-card.paper { border-color: rgba(129,140,248,.35); border-style: dashed; }
.dot.purple { background: var(--purple); box-shadow: 0 0 0 3px rgba(129,140,248,.2); }
.paper-wrap > summary { list-style: none; cursor: pointer; }
.paper-wrap > summary::-webkit-details-marker, .paper-settled > summary::-webkit-details-marker { display: none; }
.paper-h { color: var(--purple); justify-content: flex-start; }
.paper-h .chev { margin-left: auto; }
.paper-wrap[open] > summary .chev { transform: rotate(180deg); }
.paper-note { margin: 0 0 10px; font-size: 12px; color: var(--muted); }
.paper-note b.hit, .pr-pl.hit { color: var(--green); } .paper-note b.burnt, .pr-pl.burnt { color: var(--red); }
.paper-settled { background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; margin-bottom: 20px; }
.paper-settled > summary { list-style: none; cursor: pointer; padding: 12px 14px; font-size: 13px; font-weight: 700; color: var(--muted); }
.paper-rows { display: grid; padding: 0 14px 10px; }
.paper-row { display: flex; justify-content: space-between; gap: 12px; padding-block: 8px; border-top: 1px solid var(--border); font-size: 13px; }
.pr-title { min-width: 0; overflow-wrap: anywhere; }
.pr-pl { font-weight: 800; font-variant-numeric: tabular-nums; white-space: nowrap; }
.alerts { margin-top: 14px; display: grid; gap: 10px; }
.alerts-h { font-size: 13px; font-weight: 800; letter-spacing: .04em; text-transform: uppercase; color: var(--gold); }
.alert-card { background: linear-gradient(180deg, rgba(245,158,11,.08), var(--bg-card) 60%); border: 1px solid rgba(245,158,11,.55); border-radius: 12px; padding: 12px 14px; display: grid; gap: 10px; }
.ac-top { display: flex; flex-wrap: wrap; align-items: center; gap: 6px 8px; font-size: 14px; }
.ac-line { font-size: 12px; color: var(--muted); }
.ac-lead { margin: 0; font-size: 13.5px; }
.ac-lead b { color: var(--gold); }
.ac-table { overflow-x: auto; }
.ac-table table { width: 100%; border-collapse: collapse; font-size: 12px; font-variant-numeric: tabular-nums; }
.ac-table th, .ac-table td { padding: 5px 6px; border-bottom: 1px solid var(--border); text-align: left; }
.ac-table thead th { color: var(--muted); font-weight: 600; }
.ac-table tbody th { font-weight: 600; white-space: nowrap; }
.ac-table td b { display: block; font-size: 13px; }
.ac-table td small { color: var(--muted); }
.ac-table td.dead { background: rgba(239,68,68,.14); }
.ac-table td.dead b { color: var(--red); }
.ac-hedge { display: grid; gap: 3px; padding: 10px; border-radius: 10px; background: var(--bg-leg); border: 1px solid var(--border); font-size: 13px; }
.ac-hedge b { color: var(--green); font-size: 14px; }
.ac-k, .ac-cost { font-size: 11.5px; color: var(--muted); }
.ac-k { text-transform: uppercase; letter-spacing: .06em; font-weight: 700; }
.ac-ticket { display: grid; gap: 3px; padding: 10px; border-radius: 10px; background: var(--bg-leg); border: 1px solid var(--border); font-size: 13px; }
.ac-t2 { font-size: 12px; color: var(--muted); overflow-wrap: anywhere; }
.ac-t3 b { color: var(--green); }
.ac-note { margin: 0; font-size: 12px; color: var(--muted); }
.ac-warn { font-size: 12px; color: var(--gold); }
.ac-foot { margin: 0; font-size: 11.5px; color: var(--muted); }
@media (prefers-reduced-motion: reduce) { .pulse, .slips-h .dot { animation: none; } .chev { transition: none; } }
</style>

<div class="top"><div class="wrap"><div class="panel">
  <div class="title-row"><span class="dot" aria-hidden="true"></span><h1>🏈 NFL Live Tracker • Week ${WEEK}</h1></div>
  <div class="fresh" id="fresh" data-built="${builtIso}">${esc(builtLabel)}</div>
  <div class="live-bar" id="live-bar" hidden style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:6px 0 2px;font-size:12px;color:var(--muted)"><button id="live-refresh" type="button" style="background:var(--bg-chip);color:var(--text);border:1px solid var(--border);border-radius:8px;padding:5px 10px;font-size:12px">↻ Live refresh</button><span id="live-status"></span></div>
  <div class="kpis">
    <div class="kpi"><small>Cash risk</small><b>${usd(totals.risk)}</b></div>
    <div class="kpi"><small>Potential win</small><b class="blue">${usd(totals.toWin)}</b></div>
    <div class="kpi"><small>Total cashed</small><b class="green">${usd(settledCounts.cashedUsd)}</b></div>
  </div>
</div></div></div>

<main class="wrap">
  ${alertsSection(alerts, evById)}
  ${games.length ? `<div class="board-h"><span>📅 Game Board</span><span>${games.length} games · tap for ESPN</span></div>
  <nav class="games" aria-label="Games your open tickets depend on">${games.map(gameCard).join('')}</nav>` : ''}
  <div class="slips-h"><span class="dot" aria-hidden="true"></span><span>⚡ Live Active Slips (${open.length} Live)</span></div>
  <div class="list" id="open-list">
    ${open.length ? open.map((o) => ticketCard(o.t, o.graded, o.sum, evById)).join('\n') : '<div class="empty">No open tickets right now. Everything for this week has settled.</div>'}
  </div>
  ${paperSection(paper, evById)}
  <footer>
    <span>Real tickets are listed closest to cashing first. Week ${WEEK} so far: ${settledCounts.cashed} real tickets cashed, ${settledCounts.burnt} burnt (hidden). SuperContest is on the desktop tracker.</span>
    <span>Scores are as of the time shown up top. Tap a game for ESPN's live gamecast.</span>
  </footer>
</main>

<script>
(function () {
  var el = document.getElementById('fresh');
  var built = Date.parse(el.dataset.built);
  var label = el.textContent;
  function tick() {
    var m = Math.round((Date.now() - built) / 60000);
    el.textContent = label + (m < 1 ? ' · just now' : ' · ' + (m < 60 ? m + ' min ago' : Math.floor(m / 60) + ' h ' + (m % 60) + ' min ago'));
    el.classList.toggle('stale', m >= 45);
  }
  tick(); setInterval(tick, 30000);
  var KEY = 'pr-mobile-open';
  var openSet = {};
  try { openSet = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { openSet = {}; }
  document.querySelectorAll('details.bet-card, details.paper-settled').forEach(function (d) {
    if (openSet[d.id]) d.open = true;
    d.addEventListener('toggle', function () {
      if (d.open) openSet[d.id] = 1; else delete openSet[d.id];
      try { localStorage.setItem(KEY, JSON.stringify(openSet)); } catch (e) {}
    });
  });
})();
</script>
`;
}


// ---------- live layer (2026-12-12, Andy): the page re-grades open legs from ESPN box scores read through the
// viewer's Firecrawl connector (artifact `mcp` capability), so the phone sees prop totals move between rebuilds.
// The grading/rendering code is this file's own functions, serialized with toString(), so live and baked grades
// match. Data: ESPN CDN box score (boxscore + header, ~220 KB; no scoringPlays, so First-TD and team-TD-count
// legs keep their baked grade until the next rebuild).
function liveEngineSource() {
  const fnSrc = (f) => f.toString();
  return [
    `const TZ = ${JSON.stringify(TZ)};`,
    `const ABBR_FIX = ${JSON.stringify(ABBR_FIX)};`,
    `const normAbbr = ${fnSrc(normAbbr)};`,
    `const NICK = ${JSON.stringify(NICK)};`,
    fnSrc(teamFromText), fnSrc(parseGame),
    `const nameKey = ${fnSrc(nameKey)};`,
    `const num = ${fnSrc(num)};`, `const frac = ${fnSrc(frac)};`,
    fnSrc(findPlayer),
    `const STAT = {${Object.entries(STAT).map(([k, f]) => `${JSON.stringify(k)}: ${fnSrc(f)}`).join(',\n')}};`,
    `const MARKET_STAT = ${JSON.stringify(MARKET_STAT)};`,
    `const STAT_LABEL = ${JSON.stringify(STAT_LABEL)};`,
    fnSrc(overUnder), fnSrc(findEvent),
    `const fmtLine = ${fnSrc(fmtLine)};`, `const kickoffPT = ${fnSrc(kickoffPT)};`,
    `const HALF_RE = ${HALF_RE.toString()};`, fnSrc(legHalf), fnSrc(halfView),
    `const legTeams = ${fnSrc(legTeams)};`,
    fnSrc(summarizeTicket),
    `const esc = ${fnSrc(esc)};`, `const usd = ${fnSrc(usd)};`, `const timePT = ${fnSrc(timePT)};`,
    `const STATUS_ORDER = ${JSON.stringify(STATUS_ORDER)};`,
    fnSrc(clockChip), fnSrc(legName), fnSrc(legRow), fnSrc(ticketCard),
    fnSrc(extractTeamScoringCounts), fnSrc(gradeTeamCountLeg), fnSrc(wagerSplit),
    fnSrc(gradeLeg),
  ].join('\n');
}

const LIVE_KEEP_BAKED = /^(sgp_)?(first_td|first_touchdown|first_touchdown_scorer|team_touchdowns|team_field_goals)$/;

function liveLayer({ events, open, paperOpen }) {
  const pack = (o) => ({ t: o.t, graded: o.graded });
  const data = { week: WEEK, season: SEASON, builtAt: new Date().toISOString(), events, open: open.map(pack), paper: paperOpen.map(pack) };
  const json = JSON.stringify(data).replace(/</g, '\\u003c');
  return `
<script type="application/json" id="live-data">${json}</script>
<script>
(function () {
'use strict';
${liveEngineSource()}
const KEEP_BAKED = ${LIVE_KEEP_BAKED.toString()};
const DATA = JSON.parse(document.getElementById('live-data').textContent);
const events = DATA.events;
const evIndex = new Map(events.map((e) => [e.id, e]));
const boxCache = new Map();
const AUTO_EVERY_MS = 4.5 * 60 * 1000;   // auto re-read cadence while the page is visible
const AUTO_DAILY_CAP = 450;              // Firecrawl free plan = 1,000 credits/month
const dayKey = new Date().toLocaleDateString('en-CA', { timeZone: 'America/Los_Angeles' });
const LS_BOX = 'pr-live-box-' + DATA.season + '-w' + DATA.week;
const LS_READS = 'pr-live-reads-' + dayKey;
const FATAL = { needs_reauth: 'Reconnect Firecrawl in claude.ai Settings → Connectors.', server_not_connected: "Firecrawl isn't connected for this account (claude.ai Settings → Connectors).",
  not_in_manifest: 'Live reads are turned off for this page.', blocked_by_policy: 'Firecrawl is unavailable to this page.', approval_required: 'Tap Live refresh to allow Firecrawl reads.',
  not_granted: 'Live reads are not available in this view.', capability_disabled: 'Live reads are not available in this view.', capability_removed: 'Live reads are not available in this view.',
  held_export: 'Live reads are not available in this view.', selection_required: 'Choose which Firecrawl connector to use when prompted.' };
let mcp = null; let busy = false; let lastRound = 0; let stopped = '';
const bar = document.getElementById('live-bar');
const statusEl = document.getElementById('live-status');
const btn = document.getElementById('live-refresh');
const reads = () => { try { return Number(localStorage.getItem(LS_READS) || 0); } catch (e) { return 0; } };
const addRead = () => { try { localStorage.setItem(LS_READS, String(reads() + 1)); } catch (e) {} };
function setStatus(text, cls) { if (!statusEl) return; statusEl.textContent = text; statusEl.className = cls || ''; }

function packBox(players) { return { players: [...players.entries()], teamScoringCounts: players.teamScoringCounts || null, firstTd: players.firstTd || null }; }
function unpackBox(b) { const m = new Map(b.players || []); m.teamScoringCounts = b.teamScoringCounts; m.firstTd = b.firstTd; return m; }
try {
  const saved = JSON.parse(localStorage.getItem(LS_BOX) || '{}');
  for (const [id, v] of Object.entries(saved)) {
    if (!evIndex.has(id)) continue;
    boxCache.set(id, unpackBox(v.box));
    Object.assign(evIndex.get(id), v.ev);
  }
} catch (e) {}
function persistFinal(id) {
  try {
    const saved = JSON.parse(localStorage.getItem(LS_BOX) || '{}');
    saved[id] = { box: packBox(boxCache.get(id)), ev: evIndex.get(id) };
    localStorage.setItem(LS_BOX, JSON.stringify(saved));
  } catch (e) {}
}

// gradeLeg() calls loadBox(); live data comes from the cache filled by each round.
async function loadBox(ev) { return boxCache.get(ev.id) || null; }

function extract(x, depth) {
  depth = depth || 0;
  if (x == null || depth > 6) return null;
  if (typeof x === 'string') {
    const s = x.trim();
    if (s[0] !== '{' && s[0] !== '[') return null;
    try { return extract(JSON.parse(s), depth + 1); } catch (e) { return null; }
  }
  if (typeof x !== 'object') return null;
  if (x.gamepackageJSON) return x.gamepackageJSON;
  if (x.boxscore && x.header) return x;
  if (typeof x.rawHtml === 'string') return extract(x.rawHtml, depth + 1);
  for (const v of Object.values(x)) { if (v && (typeof v === 'object' || (typeof v === 'string' && v.length > 200))) { const f = extract(v, depth + 1); if (f) return f; } }
  return null;
}
async function fetchBox(id) {
  const input = { url: 'https://cdn.espn.com/core/nfl/boxscore?xhr=1&gameId=' + id, formats: ['rawHtml'], maxAge: 0, onlyMainContent: false,
    objective: "Live NFL box score so Andy's mobile bet tracker can grade open legs." };
  const r = await mcp.callTool('Firecrawl', 'firecrawl_scrape', input, { cache: false });
  addRead();
  let gp = extract(r && r.payload);
  if (!gp && r && Array.isArray(r.content)) for (const c of r.content) { if (c && c.type === 'text') { gp = extract(c.text); if (gp) break; } }
  if (!gp || !gp.boxscore || !gp.header) throw Object.assign(new Error('box score not in the reply'), { code: 'parse_error' });
  return gp;
}
function applyHeader(id, header) {
  const e = evIndex.get(id); const c = header && header.competitions && header.competitions[0];
  if (!e || !c) return;
  const side = (ha) => (c.competitors || []).find((x) => x.homeAway === ha) || {};
  const st = c.status || {}; const ty = st.type || {};
  e.awayScore = Number(side('away').score || 0); e.homeScore = Number(side('home').score || 0);
  e.awayLines = (side('away').linescores || []).map((l) => Number(l && (l.value != null ? l.value : l.displayValue)) || 0);
  e.homeLines = (side('home').linescores || []).map((l) => Number(l && (l.value != null ? l.value : l.displayValue)) || 0);
  e.halftime = ty.name === 'STATUS_HALFTIME' || ty.description === 'Halftime';
  if (ty.state) e.state = ty.state;
  e.completed = !!ty.completed;
  e.detail = ty.shortDetail || ty.detail || e.detail;
  e.period = st.period; e.clock = st.displayClock;
}
function buildPlayers(gp) {
  const players = new Map();
  players.teamScoringCounts = null; players.firstTd = null;
  for (const t of (gp.boxscore && gp.boxscore.players) || []) {
    const team = normAbbr(t.team && t.team.abbreviation);
    for (const g of t.statistics || []) {
      for (const a of g.athletes || []) {
        const k = nameKey(a.athlete && a.athlete.displayName);
        if (!k) continue;
        const rec = players.get(k) || { name: a.athlete.displayName, team, groups: {} };
        const vals = {};
        (g.keys || []).forEach((key, i) => { vals[key] = a.stats && a.stats[i]; });
        rec.groups[g.name] = vals;
        players.set(k, rec);
      }
    }
  }
  return players;
}
function neededEvents() {
  const need = new Set(); const now = Date.now();
  for (const o of [...DATA.open, ...DATA.paper]) o.graded.forEach((g) => { if (!g.locked && g.eventId) need.add(g.eventId); });
  return [...need].filter((id) => {
    const e = evIndex.get(id);
    if (!e) return false;
    if (e.state === 'in') return true;
    if (e.state === 'pre') return now >= Date.parse(e.date) - 5 * 60 * 1000;
    return !boxCache.has(id);   // finished since the last rebuild: read it once
  });
}
async function regrade() {
  for (const o of [...DATA.open, ...DATA.paper]) {
    const g = [];
    for (let i = 0; i < o.t.legs.length; i++) {
      const leg = o.t.legs[i]; const base = o.graded[i];
      if (base.locked || KEEP_BAKED.test(String(leg.market || ''))) { g.push(base); continue; }
      try { g.push(await gradeLeg(leg, events)); } catch (e) { g.push(base); }
    }
    o.graded = g; o.sum = summarizeTicket(o.t, g);
  }
}
const closeness = (a, b) => {
  const la = a.graded.filter((g) => !g.locked).length; const lb = b.graded.filter((g) => !g.locked).length;
  const pa = a.sum.kind === 'rr' ? a.sum.maxProfitUsd : a.t.potential_profit_usd || 0; const pb = b.sum.kind === 'rr' ? b.sum.maxProfitUsd : b.t.potential_profit_usd || 0;
  const sa = a.sum.state === 'open' ? 0 : 1; const sb = b.sum.state === 'open' ? 0 : 1;
  return sa - sb || la - lb || pb - pa;
};
function restoreOpen() {
  let openSet = {};
  try { openSet = JSON.parse(localStorage.getItem('pr-mobile-open') || '{}') || {}; } catch (e) {}
  document.querySelectorAll('#open-list details.bet-card, #paper-list details.bet-card').forEach((d) => {
    if (openSet[d.id]) d.open = true;
    d.addEventListener('toggle', () => {
      if (d.open) openSet[d.id] = 1; else delete openSet[d.id];
      try { localStorage.setItem('pr-mobile-open', JSON.stringify(openSet)); } catch (e) {}
    });
  });
}
function render() {
  const ol = document.getElementById('open-list');
  if (ol && DATA.open.length) ol.innerHTML = DATA.open.slice().sort(closeness).map((o) => ticketCard(o.t, o.graded, o.sum, evIndex)).join('\\n');
  const pl = document.getElementById('paper-list');
  if (pl && DATA.paper.length) pl.innerHTML = DATA.paper.slice().sort(closeness).map((o) => ticketCard(o.t, o.graded, o.sum, evIndex)).join('\\n');
  restoreOpen();
}
const fmtTime = (d) => d.toLocaleTimeString('en-US', { timeZone: 'America/Los_Angeles', hour: 'numeric', minute: '2-digit' });
async function round(manual) {
  if (busy || !mcp) return;
  if (stopped && !manual) return;
  const ids = neededEvents();
  if (!ids.length) { setStatus(manual ? 'No games in progress with open legs right now · ' + reads() + ' reads today' : 'Live: waiting for kickoff · ' + reads() + ' reads today'); return; }
  if (!manual && reads() >= AUTO_DAILY_CAP) { setStatus('Auto refresh paused (daily read cap ' + AUTO_DAILY_CAP + '); tap Live refresh', 'warn'); return; }
  busy = true; stopped = ''; if (btn) btn.disabled = true;
  setStatus('Reading ' + ids.length + ' box score' + (ids.length === 1 ? '' : 's') + '…');
  let ok = 0; const failed = [];
  for (const id of ids) {
    try {
      const gp = await fetchBox(id);
      applyHeader(id, gp.header);
      boxCache.set(id, buildPlayers(gp));
      if (evIndex.get(id).completed) persistFinal(id);
      ok++;
    } catch (err) {
      const code = (err && err.code) || 'upstream_error';
      if (FATAL[code]) { stopped = FATAL[code]; break; }
      const e = evIndex.get(id); failed.push(e ? e.away + '@' + e.home : id);
    }
  }
  if (ok) { await regrade(); render(); }
  lastRound = Date.now();
  busy = false; if (btn) btn.disabled = false;
  if (stopped) setStatus(stopped + ' Showing the ' + fmtTime(new Date(DATA.builtAt)) + ' snapshot.', 'warn');
  else setStatus('Live · updated ' + fmtTime(new Date()) + ' · ' + ok + ' game' + (ok === 1 ? '' : 's') + (failed.length ? ' · missed ' + failed.join(', ') : '') + ' · ' + reads() + ' reads today', failed.length ? 'warn' : 'ok');
}
if (btn) btn.addEventListener('click', () => round(true));
document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible' && Date.now() - lastRound > 2 * 60 * 1000) round(false); });
setInterval(() => { if (document.visibilityState === 'visible' && Date.now() - lastRound >= AUTO_EVERY_MS) round(false); }, 60 * 1000);
if (bar) bar.hidden = false;
setStatus('Live updates: connecting…');
function waitClaude(ms) {
  return new Promise((resolve) => {
    const t0 = Date.now();
    (function poll() {
      if (window.claude && typeof window.claude.use === 'function') return resolve(window.claude);
      if (Date.now() - t0 > ms) return resolve(null);
      setTimeout(poll, 250);
    })();
  });
}
waitClaude(10000).then((c) => {
  if (!c) { setStatus('Live updates need the Claude app; showing the snapshot.', 'warn'); if (btn) btn.disabled = true; return undefined; }
  return c.use('mcp');
}).then((m) => {
  if (m === undefined) return;
  mcp = m;
  if (!mcp) { setStatus('Live updates are not available in this view; showing the snapshot.', 'warn'); if (btn) btn.disabled = true; return; }
  if (boxCache.size) { regrade().then(render); }
  round(false);
}).catch(() => { setStatus('Live updates are not available in this view; showing the snapshot.', 'warn'); if (btn) btn.disabled = true; });
})();
</script>`;
}

// ---------- main ----------
const wagers = JSON.parse(await readFile(path.join(ROOT, 'data/official-picks/user-placed-wagers-2026.json'), 'utf8'));
if (WEEK === 'auto' || !SEASON) {
  const current = await fetchEspnJson(`${ESPN_API_BASE}/scoreboard`);
  if (!SEASON) SEASON = Number(current.season?.year);
  if (!Number.isFinite(Number(SEASON))) throw new Error('could not read the current season from ESPN; pass --season YYYY');
  if (WEEK === 'auto') {
    WEEK = Number(current.week?.number);
    if (!Number.isFinite(WEEK)) throw new Error('could not read the current week from ESPN; pass --week N');
    console.log(`week auto → ${WEEK}`);
  }
}
SEASON = Number(SEASON);
if (!Number.isInteger(SEASON)) throw new Error('invalid --season; pass a season year such as 2026');
WEEK = Number(WEEK);
// Cross-week tickets (Andy 2026-11-23): a ticket shows in every week one of its legs is played,
// keyed off the leg game_id (nfl_<season>_2_wNN_...); its other weeks' events are loaded too.
const legWeek = (l) => { const m = String(l?.game_id || '').match(/_w(\d{2})_/); return m ? Number(m[1]) : null; };
const touchesWeek = (w) => Number(w.week) === WEEK || (w.legs || []).some((l) => legWeek(l) === WEEK);
const weekTickets = await prepareTrackerWagers(wagers.filter((w) => (touchesWeek(w) || String(w.status).toUpperCase() === 'PENDING') && !w.is_paper && (w.legs || []).length), ROOT);
const pending = weekTickets.filter((w) => String(w.status).toUpperCase() === 'PENDING');
const paperWagers = NO_PAPER ? [] : JSON.parse(await readFile(path.join(ROOT, 'data/official-picks/paper-wagers-2026.json'), 'utf8'));
const paperAll = paperWagers.filter((w) => touchesWeek(w) && (w.legs || []).length && String(w.status).toUpperCase() === 'PENDING');
const extraWeeks = [...new Set([...weekTickets, ...paperAll].flatMap((w) => (w.legs || []).map(legWeek)).filter((n) => n && n > WEEK))];
const events = await loadEvents([WEEK - 1, WEEK, ...extraWeeks]);
if (!events.some((event) => event.week === WEEK) && (pending.length || paperAll.length)) {
  throw new Error(`ESPN returned no events for Week ${WEEK} while tickets are pending; refusing to write a CHECK-only tracker`);
}

const graded = [];
for (const t of pending) {
  const g = [];
  for (const leg of t.legs) g.push(await gradeLeg(leg, events));
  graded.push({ t, graded: g, sum: summarizeTicket(t, g) });
}
const open = graded.filter((o) => o.sum.state === 'open')
  .sort((a, b) => {
    const la = a.graded.filter((g) => !g.locked).length; const lb = b.graded.filter((g) => !g.locked).length;
    return la - lb || (b.sum.kind === 'rr' ? b.sum.maxProfitUsd : b.t.potential_profit_usd) - (a.sum.kind === 'rr' ? a.sum.maxProfitUsd : a.t.potential_profit_usd);
  });
// Paper (imaginary) AI card tickets: graded the same way, never in cash totals.
const paperGraded = [];
for (const t of paperAll) {
  const g = [];
  for (const leg of t.legs) g.push(await gradeLeg(leg, events));
  const sum = summarizeTicket(t, g);
  const stake = Number(t.stake_usd || 0);
  const pl = sum.kind === 'rr' ? sum.returnedUsd - stake : sum.state === 'cashed' ? (t.potential_profit_usd == null ? null : Number(t.potential_profit_usd)) : -stake;
  paperGraded.push({ t, graded: g, sum, pl: pl == null ? null : +pl.toFixed(2) });
}
const byCloseness = (a, b) => {
  const la = a.graded.filter((g) => !g.locked).length; const lb = b.graded.filter((g) => !g.locked).length;
  return la - lb || (b.sum.kind === 'rr' ? b.sum.maxProfitUsd : b.t.potential_profit_usd || 0) - (a.sum.kind === 'rr' ? a.sum.maxProfitUsd : a.t.potential_profit_usd || 0);
};
const paperOpen = paperGraded.filter((o) => o.sum.state === 'open').sort(byCloseness);
const paper = {
  all: paperGraded, open: paperOpen,
  settled: paperGraded.filter((o) => o.sum.state !== 'open').sort((a, b) => b.pl - a.pl),
  risk: paperOpen.reduce((s, o) => s + Number(o.t.stake_usd || 0), 0),
  toWin: paperOpen.reduce((s, o) => s + Number(o.sum.kind === 'rr' ? o.sum.maxProfitUsd : o.t.potential_profit_usd || 0), 0),
};

const settledToday = weekTickets.filter((w) => String(w.status).toUpperCase() !== 'PENDING');
const settledCounts = {
  cashed: graded.filter((o) => o.sum.state === 'cashed').length + settledToday.filter((w) => /won|win|cash/i.test(String(w.result))).length,
  burnt: graded.filter((o) => o.sum.state === 'burnt').length + settledToday.filter((w) => /lost|loss/i.test(String(w.result))).length,
  cashedUsd: settledToday.filter((w) => /won|win|cash/i.test(String(w.result))).reduce((a, w) => a + Number(w.settled_payout_usd || 0), 0),
};
const totals = {
  risk: open.reduce((s, o) => s + Number(o.t.cash_risk_usd ?? (o.t.is_promo_credit || o.t.funding_type === 'promo_credit' ? 0 : o.t.stake_usd) ?? 0), 0),
  toWin: open.reduce((s, o) => s + Number(o.sum.kind === 'rr' ? o.sum.maxProfitUsd : o.t.potential_profit_usd || 0), 0),
};
const gameIds = new Set();
[...open, ...paperOpen].forEach((o) => o.graded.forEach((g) => { if (!g.locked && g.eventId) gameIds.add(g.eventId); }));
const stateRank = { in: 0, pre: 1, post: 2 };
const games = events.filter((e) => gameIds.has(e.id)).sort((a, b) => stateRank[a.state] - stateRank[b.state] || Date.parse(a.date) - Date.parse(b.date));

// ---------- hedge alerts (real tickets only) ----------
const classifyLeg = (leg, ev) => {
  const market = String(leg.market || '').replace(/^sgp_/, '').replace(/^alternate_/, '');
  if (market === 'spread' || market === 'moneyline') {
    const team = normAbbr(leg.team) || teamFromText(leg.selection);
    if (ev && (team === ev.home || team === ev.away)) return { kind: 'side', team, line: market === 'spread' ? Number(leg.line || 0) : 0 };
  }
  if ((market === 'total' || market === 'total_points') && leg.line != null) {
    return { kind: 'total', dir: leg.direction || (/\bu(nder)?\s?\d/i.test(String(leg.selection)) ? 'under' : 'over'), line: Number(leg.line) };
  }
  return { kind: 'prop', dir: leg.direction || 'over' };
};
const evMap = new Map(events.map((e) => [e.id, { ...e, label: `${e.away} @ ${e.home}` }]));
const hedgeTickets = [];
for (const o of open) {
  const openIdx = o.graded.map((g, i) => (g.locked ? -1 : i)).filter((i) => i >= 0);
  const legModel = (i) => ({ ...classifyLeg(o.t.legs[i], evMap.get(o.graded[i].eventId)), eventId: o.graded[i].eventId, selection: o.t.legs[i].selection });
  const tk = {
    id: o.t.ticket_number || o.t.id, book: BOOK_SHORT_NAME[o.t.book] || o.t.book, title: o.t.game_title, stake: Number(o.t.stake_usd || 0),
    pay: Number(o.t.stake_usd || 0) + Number(o.t.potential_profit_usd || 0), open: openIdx.map(legModel),
  };
  if (o.t.round_robin?.combinations?.length) {
    const numToIdx = new Map(o.t.legs.map((l, i) => [Number(l.leg_num ?? i + 1), i]));
    const teamToIdx = new Map(); o.t.legs.forEach((l, i) => { const tm = normAbbr(l.team) || teamFromText(l.selection); if (tm) teamToIdx.set(tm, i); });
    let banked = 0;
    const combos = [];
    for (const c of o.t.round_robin.combinations) {
      const idx = c.leg_nums?.length ? c.leg_nums.map((n) => numToIdx.get(Number(n))) : c.teams.map((tm) => teamToIdx.get(normAbbr(tm)));
      const ret = Number(c.stake_usd || 0) + Number(c.to_win_usd || 0);
      if (idx.some((i) => i == null)) continue;
      if (idx.some((i) => o.graded[i].status === 'LOST')) continue;
      const ol = idx.filter((i) => !o.graded[i].locked);
      if (!ol.length) { banked += ret; continue; }
      combos.push({ ret, openLegs: ol.map(legModel) });
    }
    tk.rr = { banked, combos };
    tk.pay = banked + combos.reduce((a, c) => a + c.ret, 0);
  }
  if (tk.open.length) hedgeTickets.push(tk);
}
const oddsById = new Map();
for (const id of new Set(hedgeTickets.flatMap((tk) => tk.open.map((l) => l.eventId)).filter(Boolean))) {
  const ev = evMap.get(id);
  if (ev && ev.state !== 'post') { const od = await loadOdds(ev); if (od) oddsById.set(id, od); }
}
// --alerts-demo <file.json> renders saved alerts (e.g. a replay) without touching the alerts file.
const DEMO = argVal('--alerts-demo', null);
const alerts = DEMO ? JSON.parse(await readFile(path.resolve(DEMO), 'utf8')) : buildHedgeAlerts(hedgeTickets, evMap, oddsById);
let seenIds = [];
try { seenIds = JSON.parse(await readFile(OUT_ALERTS, 'utf8')).seen || []; } catch { /* first run */ }
const fresh = alerts.filter((a) => !seenIds.includes(a.id));

const builtAt = new Date();
const evById = new Map(events.map((e) => [e.id, e]));
await writeFile(OUT_HTML, page({ open, settledCounts, games, builtAt, totals, evById, paper, alerts }) + (NO_LIVE ? '' : liveLayer({ events, open, paperOpen })), 'utf8');
await writeFile(OUT_STATE, JSON.stringify({
  built_at: builtAt.toISOString(), week: WEEK,
  tickets: [...graded, ...paperGraded].map((o) => ({
    id: o.t.id, owner: o.t.owner || null, split: wagerSplit(o.t), paper: !!o.t.is_paper, ticket_number: o.t.ticket_number || o.t.id, book: o.t.book, title: o.t.game_title, state: o.sum.state, summary: o.sum,
    legs: o.t.legs.map((l, i) => ({ leg_num: l.leg_num, selection: l.selection, game: l.game, ...o.graded[i] })),
  })),
}, null, 2), 'utf8');

console.log(`W${WEEK}: ${pending.length} pending tickets → ${open.length} open, ${graded.filter((o) => o.sum.state === 'cashed').length} now cashed, ${graded.filter((o) => o.sum.state === 'burnt').length} now burnt`);
for (const o of graded) {
  const flags = o.graded.filter((g) => g.status === 'CHECK').length;
  console.log(`  ${o.sum.state.padEnd(6)} ${String(o.t.ticket_number || o.t.id).padEnd(11)} ${JSON.stringify(o.sum.counts)}${flags ? '  CHECK×' + flags : ''}`);
}
console.log(`paper: ${paperAll.length} pending → ${paperOpen.length} open, ${paper.settled.length} decided (paper P&L ${paper.settled.reduce((a, o) => a + o.pl, 0).toFixed(2)})`);
for (const o of paperGraded) {
  const flags = o.graded.filter((g) => g.status === 'CHECK').map((g, i) => g.now);
  console.log(`  ${o.sum.state.padEnd(6)} ${String(o.t.id).slice(9, 60).padEnd(52)} ${JSON.stringify(o.sum.counts)}${flags.length ? '  CHECK: ' + flags.join(' | ') : ''}`);
}
if (!DEMO) await writeFile(OUT_ALERTS, JSON.stringify({
  built_at: builtAt.toISOString(), week: WEEK, alerts,
  seen: [...new Set([...seenIds, ...alerts.map((a) => a.id)])].slice(-500),
}, null, 2), 'utf8');
console.log(`hedge alerts: ${alerts.length} active, ${fresh.length} new`);
for (const a of fresh) console.log('ALERT: ' + alertMessage(a));
console.log('wrote', path.relative(ROOT, OUT_HTML));
