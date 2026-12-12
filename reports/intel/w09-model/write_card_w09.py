#!/usr/bin/env python3
"""Write the Week 9 Sunday/Monday card block (Week 8 card format) into reports/bets/2026-w09-card.md.

Inputs: reports/intel/w09-model/card-w09-screen.json (build_card_w09.py), the four Platinum Rose
recommendations (master-pitches-2026-w09.json), Andy's standing ticket rules (accepted Wed 11/04).
The block is inserted before '## SuperContest' under a heading containing 'supersedes', so build.py
reads only this block's tickets (card_cur). Re-running replaces the block (between the BEGIN/END markers).
"""
import json, re, datetime
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
S = json.load(open(ROOT / 'reports/intel/w09-model/card-w09-screen.json', encoding='utf-8'))
GL = S['gl']
dec = lambda o: 1 + (o / 100 if o > 0 else 100 / -o)
def am(d): return f"+{round((d - 1) * 100):,}" if d >= 2 else f"{round(-100 / (d - 1))}"
def gl(gid, bet, side, line=None):
    for k, o in GL.items():
        g, b, s, l = k.split('|')
        if g == gid and b == bet and s.lower().startswith(side.lower()) and (line is None or l == str(line)): return o
    raise KeyError((gid, bet, side, line))
TEAM = {'TB': 'Tampa Bay Buccaneers', 'CLE': 'Cleveland Browns', 'IND': 'Indianapolis Colts', 'ARI': 'Arizona Cardinals', 'CAR': 'Carolina Panthers'}
SHORT = {'TB': 'Tampa Bay', 'CLE': 'Cleveland', 'IND': 'Indianapolis', 'ARI': 'Arizona', 'CAR': 'Carolina'}
def head(name, book, stake, legs_odds, est=True):
    d = 1
    for o in legs_odds: d *= dec(o)
    ret = stake * d
    return f"### {name} — {book} — **${stake}** — {am(d)}{' (est.)' if est else ''} — returns about ${ret:,.0f} (to win ${ret - stake:,.2f})", d
def table(rows):
    return ['| Game | Market & line | Book | Price | Tier | Why |', '|---|---|---|---|---|---|'] + [f"| {' | '.join(str(c) for c in r)} |" for r in rows]
L = []
W = L.append
W('<!-- BEGIN W9 SUNDAY CARD (write_card_w09.py) -->')
W('## Week 9 Sunday/Monday card — supersedes the TNF draft above (Sat 11/07 build)')
W('')
W(f"Built {datetime.datetime.now().astimezone().strftime('%Y-%m-%d %H:%M %Z')}. **PROPOSALS ONLY.** Nothing placed, logged, sent or published. Every stake below is a template, not a wager.")
W('')
W('## 1. Freshness and decision gates')
W('')
W('Analytics-first build (Andy, Fri 11/06): fair lines from 0.40 SRS + 0.40 FTN DVOA + 0.20 net yards/play + QB/injury adjustments, every game through the calibrated margin simulator (`reports/intel/w09-model/fair-lines-w09.json`). Experts are a dissent check only. '
  'Prices: Bookmaker Sat 11/07 12:19 PM PT (7,581 rows); BetOnline Sat 6:44 PM PT (1,190 rows; stat props posted for only 4 games; no rushing ladders for Gibbs/Javonte/Walker/Judkins/Marks yet). AN splits Sat 12:51 PM PT. '
  'Player availability refreshed Sat 3:30 PM PT. **No per-game prop syntheses this week:** every prop row is an analytic hit-rate screen (2026 game logs W1-W8 vs the posted line, smoothed, minus the price\'s implied probability, nudged by the opponent\'s allowed-per-game rank). '
  'Rows where the market sits far off the logs are flagged (likely role/injury/script news) and never graded B. Recheck Sunday inactives (early ~8:30 AM PT) before any prop leg.')
W('')
W('## 2. Bills credit / RRs / exposure controls')
W('')
W('Standing ticket rules (Andy, Wed 11/04) apply to every ticket here: cash parlays max 3-4 legs; one read on at most 2-3 cash tickets; rushing lane first, receiving props at the lowest rung; '
  'no totals or same-team stacks on a shaky-QB game before inactives; **no master round robin**; leg floor -350; no full-game spreads/totals inside prop parlays; no INT props at BKR; BKR is single-game parlays only, so cross-game prop tickets are BEO templates. '
  'So, unlike Week 8, there is no Master RR, no 8-leg/13-leg lottery and no Core/Hybrid 8-leg ticket. Bills credit: $17.39 free bet already won and earmarked for BUF futures (Saturday cadence); no credit bet here.')
W('')
recs = [('NYJ@KC', 'Under 48', gl('NYJ@KC', 'total', 'Under', 48), '1 (C)', 'Simulated 57.2% under 48; fair total 45.7; opened 46; NYJ without Garrett Wilson; KC offense #1 by DVOA is the failure path.'),
        ('NYG@PHI', 'Over 38.5', gl('NYG@PHI', 'total', 'Over', 38.5), '1 (C)', 'Simulated 57.4% over 38.5 (Joe Milton III starts for PHI); fair 41.0; both defenses bottom half by DVOA; 75% of tickets on the Over moved it from 40 to 38.5.'),
        ('TB@CHI', 'Tampa Bay +6', gl('TB@CHI', 'spread', 'Tampa', 6), '1 (B)', 'Fair CHI -3.4, simulated cover 57.2%; TB defense DVOA #1, rush D #4; Mayfield back; 66% of tickets/71% of money on CHI.'),
        ('CLE@NO', 'Cleveland +3', gl('CLE@NO', 'spread', 'Cleveland', 3), '1 (B)', 'Fair NO -1.1, simulated cover 55.4% ex-push; NO defense DVOA #31; Sanders starts (-1 adj); line back to 3 from 3.5.')]
W(f'## 3. Singles — $20 each')
W('')
for gid, mkt, o, tier, why in recs:
    W(f"### Single {gid} {mkt} — BKR — **$20** — {o:+d} — to win ${20 * (dec(o) - 1):.2f}")
    W('')
    L.extend(table([[gid, mkt, 'BKR', f"{o:+d}", tier, why]]))
    W('')
    W(f"Flags: Platinum Rose recommendation (analytics bar: ≥55% simulated cover and ≥1 pt edge for sides, ≥56% for totals). Saved Saturday Bookmaker price; re-price before placing.")
    W('')
W('## 4. Optional game-market parlay templates — $10 each')
W('')
W('Sides only (totals stay as singles: NYG@PHI has a backup-QB question until inactives). TB and CLE each appear on three tickets at most (single, this parlay, the dog RR).')
W('')
legs = [('TB@CHI', 'Tampa Bay +6', gl('TB@CHI', 'spread', 'Tampa', 6), '1 (B)', 'Platinum Rose single; fair CHI -3.4.'),
        ('CLE@NO', 'Cleveland +3', gl('CLE@NO', 'spread', 'Cleveland', 3), '1 (B)', 'Platinum Rose single; fair NO -1.1.'),
        ('DAL@IND', 'Indianapolis +4.5', gl('DAL@IND', 'spread', 'Indianapolis', 4.5), '2 (C)', 'SuperContest pick; simulated cover 55.0% at the contest line; IND model side.')]
h, d = head('Model Sides Parlay (3 legs)', 'BKR', 10, [x[2] for x in legs])
W(h); W('')
L.extend(table([[g, m, 'BKR', f"{o:+d}", t, w] for g, m, o, t, w in legs])); W('')
W('Flags: Two B singles plus one C SuperContest side, three separate games, all underdogs. Reference product, no live combo quote. An alternative to the singles, not an addition to them.')
W('')
W('## 4b. Round robins (optional templates)')
W('')
dogs = [('ARI@SEA', 'ARI', 'Simulated cover 60.1% at +12.5 contest line; SEA moved from -12.5 to -9; SEA #2 defense is the failure path.'),
        ('TB@CHI', 'TB', 'TB defense DVOA #1; fair CHI -3.4; public heavily on CHI.'),
        ('CLE@NO', 'CLE', 'NO defense DVOA #31; fair NO -1.1.'),
        ('DAL@IND', 'IND', 'Model side IND; simulated 55.0% at +5.5.'),
        ('DEN@CAR', 'CAR', 'SuperContest alternate; model side CAR at +2.5 (52.9%).')]
drows = []
for gid, t, why in dogs:
    o = gl(gid, 'moneyline', TEAM[t].split()[0])
    drows.append([gid, f"{t} ML", 'BKR', f"{o:+d}", '2 (C)', why])
W('### Dog ML Round Robin (by 2s) — BKR — **$20** — 10 two-team combos × $2 — returns: 2 wins ~$12–$27; 3 wins ~$40–$70; 4 wins ~$91–$121; all 5 ~$182')
W('')
L.extend(table(drows)); W('')
W('Flags: Model-side underdogs packaged as two-team combinations ($2 × 10 = $20). Two winners returns $12–$27 on $20, so it needs the right pair or three winners to profit. These are price plays: the model favors each side against the spread, not necessarily the outright win. Not a master RR.')
W('')
W('## 5. Prop pool and cross-game templates')
W('')
W('BEO templates (BKR is single-game parlays only). Prices are BKR references unless a BEO price is shown. One leg per game; max 4 legs; rushing lane first; receiving only at the lowest rung. No calibrated prop probability exists, so product odds are price arithmetic, not win forecasts.')
W('')
s1 = [('DET@MIA', 'Jahmyr Gibbs rush yds 79+', -240, '2 (C)', '5 of 7 over 78.5 (last: 52/99/46/151/116/153); avg 110.4; MIA allows 105.9 RB rush yds/g (#9 most)'),
      ('DAL@IND', 'Javonte Williams rush yds 61+', -229, '2 (C)', '3 of 8 over 60.5 (last: 98/62/45/41/155/56); avg 66.0; IND allows 103.4 RB rush yds/g (#11 most); screen does NOT support -229'),
      ('NYJ@KC', 'Kenneth Walker III rush yds 71+', -301, '2 (C)', '4 of 7 over 70.5 (last: 117/70/177/128/36/69); avg 110.0; NYJ allows 104.8 RB rush yds/g (#10 most); screen does NOT support -301')]
h, _ = head('7a Rushing Lane 3-Leg (S1, BEO template)', 'BEO', 10, [x[2] for x in s1])
W(h); W(''); L.extend(table([[g, m, 'BEO', f"{o:+d} BKR ref", t, w] for g, m, o, t, w in s1])); W('')
W('Flags: Andy\'s S1 rushing ladder (logged Fri), re-priced at the Saturday BKR rungs. **The hit-rate screen grades all three legs C:** each hit-rate is below the price\'s implied probability (Gibbs 5/7 vs 71% implied; Javonte 3/8 vs 70%; Walker 4/7 vs 75%). BEO had no rushing lines for these players at 2:10 PM.')
W('')
s2 = [('CLE@NO', 'Quinshon Judkins rush yds 59+', -218, '2 (C)', '2 of 7 over 58.5 (last: 21/70/53/44/96/25); avg 48.9; NO allows 120.4 RB rush yds/g (#2 most); screen does NOT support -218'),
      ('HOU@LAC', 'Woody Marks rush yds 51+', -229, '2 (C)', '3 of 7 over 50.5 (last: 8/15/22/62/56/66); avg 38.7; LAC allows 108.3 RB rush yds/g (#8 most); screen does NOT support -229')]
h, _ = head('7b Rushing Lane 2-Leg (S2, BEO template)', 'BEO', 10, [x[2] for x in s2])
W(h); W(''); L.extend(table([[g, m, 'BEO', f"{o:+d} BKR ref", t, w] for g, m, o, t, w in s2])); W('')
W('Flags: Andy\'s S2 (logged Fri). **Screen grades both legs C** (2/7 and 3/7 vs ~69% implied): the matchups are good (NO #2, LAC #8 most RB rush yds allowed) but the logs say these rungs are rich. Irving (TB) was not posted at BKR.')
W('')
used_g = {'DET@MIA', 'DAL@IND', 'NYJ@KC', 'CLE@NO', 'HOU@LAC'}
used_p = {'Jahmyr Gibbs', 'Javonte Williams', 'Kenneth Walker III', 'Quinshon Judkins', 'Woody Marks'}
pick = []
order = sorted([c for c in S['pool'] if c['grade'] == 'B' and not c['far'] and -170 <= c['odds'] <= 140], key=lambda c: (c['mk'] not in ('rush_yds', 'carries'), -c['edge']))
for c in order:
    if c['gid'] in used_g or c['player'] in used_p: continue
    if c['mk'] in ('rec', 'rec_yds') and not (c['side'] == 'Under' or (c['line'] or 99) <= 2.5): continue   # receiving: lowest rung only
    pick.append(c); used_g.add(c['gid']); used_p.add(c['player'])
    if len(pick) == 4: break
h, _ = head('7c Hit-Rate Screen 4-Leg (BEO template)', 'BEO', 10, [c['beo'] or c['odds'] for c in pick])
W(h); W('')
L.extend(table([[c['gid'], f"{c['player']} {c['txt'].lower().replace('carries', 'rush attempts')}", 'BEO', (f"{c['beo']:+d}" if c['beo'] else f"{c['odds']:+d} BKR ref"), f"2 ({c['grade']})", c['why'].split('; hit-rate edge')[0]] for c in pick])); W('')
W('Flags: Top B-grade rows from the hit-rate screen, rushing/QB first, one per game, none on the S1/S2 games or players. Game logs only; no role-change model. Verify each player is active.')
W('')
atd = sorted([a for a in S['atd'] if a['n'] >= 5 and -200 <= a['odds'] <= 250 and a['edge'] > 0], key=lambda a: -a['edge'])
pa, gs = [], set()
for a in atd:
    if a['gid'] in gs or a['player'] in used_p: continue
    pa.append(a); gs.add(a['gid'])
    if len(pa) == 3: break
h, _ = head('7e Anytime TD 3-Leg (BEO template)', 'BEO', 10, [a.get('beo') or a['odds'] for a in pa])
W(h); W('')
L.extend(table([[a['gid'], f"{a['player']} anytime TD", 'BEO', (f"{a['beo']:+d}" if a.get('beo') else f"{a['odds']:+d} {a.get('book', 'BKR')} ref"), '2 (C)',
                 f"TD in {a['hits']} of {a['n']} games ({a['tds']:g} TD); edge {a['edge'] * 100:+.0f} pts vs price"] for a in pa])); W('')
W('Flags: C lottery. Best hit-rate edges among priced anytime-TD options, three games. TD rates on 5-8 games are noisy; no TD model.')
W('')
ftd = [r for r in S['rows7gf'] if r[1] != '—']
ftd = sorted(ftd, key=lambda r: int(r[2]))[:3]
h, _ = head('8a First TD 3-Leg (BEO template)', 'BEO', 10, [int(r[2]) for r in ftd])
W(h); W('')
L.extend(table([[r[0], f"{r[1].split(' (')[0]} first TD", 'BEO', f"{r[2]} BKR ref", '2 (C)', r[6]] for r in ftd])); W('')
W('Flags: C lottery. Shortest first-TD prices on the Saturday BKR board, three games. No first-score model; a no-TD drive or any other scorer loses the leg.')
W('')
W('## 7f. Player props by position — every game (reference menu)')
W('')
W(f"At least two options per position (QB, RB, WR, TE) for all 14 Sunday/Monday games ({len(S['rows7f'])} total rows), plus kicker and IDP rows. **Tier 2** rows come from the hit-rate screen (B = edge ≥10 pts, ≥5 games, ≥70% hit, not flagged); **Tier 3** rows are board references. K rows are BEO kicker fantasy-point lines where posted; IDP rows are unpriced watchlist rows (no IDP props at BKR or BEO Saturday).")
W('')
W('| Game | Pos | Player | Prop | Price | Book | Tier | Source | Why / flag |')
W('|---|---|---|---|---|---|---|---|---|')
for r in S['rows7f']: W('| ' + ' | '.join(str(c).replace('|', '/') for c in r) + ' |')
W('')
W('## 7g. One anytime TD per team, one first TD per game (reference menu)')
W('')
W('Best hit-rate edge among priced anytime-TD options per team (BKR first, BEO where BKR had no board); first TD is the shortest priced active scorer per game. Teams with no priced option are listed as not posted.')
W('')
W('### Anytime TD — one per team (28 teams)')
W('')
W('| Game | Team | Player | Price | Book | Tier | Source | Why / flag |')
W('|---|---|---|---|---|---|---|---|')
for r in S['rows7g']: W('| ' + ' | '.join(str(c) for c in r) + ' |')
W('')
W('### First TD — one per game (14 games)')
W('')
W('| Game | Player | Price | Book | Tier | Source | Why / flag |')
W('|---|---|---|---|---|---|---|')
for r in S['rows7gf']: W('| ' + ' | '.join(str(c) for c in r) + ' |')
W('')
W('## 9. Left off / why')
W('')
W('- Sides below the bar stay leans: HOU -4.5 (53.9%), CAR +2.5 (52.9%), CIN -3 (52.6%); SF -10 and ARI +9 at Bookmaker are SuperContest reads at contest numbers, not cash singles.')
W('- CIN@ATL Under withdrawn Saturday (superseded proposal).')
W('- No Master RR, no 8+ leg lottery tickets (standing rules, Wed 11/04).')
W('- No IDP or kicking ticket: no player IDP/kicking lines posted beyond BEO kicker fantasy points.')
W('- CoversJLo fades ARI and CLE (one source, below the 3-source dissent bar); noted, not acted on.')
W('<!-- END W9 SUNDAY CARD -->')
W('')
block = '\n'.join(L)
cp = ROOT / 'reports/bets/2026-w09-card.md'
card = cp.read_text(encoding='utf-8')
card = re.sub(r'<!-- BEGIN W9 SUNDAY CARD.*?<!-- END W9 SUNDAY CARD -->\n*', '', card, flags=re.S)
i = card.index('\n## SuperContest')
card = card[:i + 1] + block + '\n' + card[i + 1:]
cp.write_text(card, encoding='utf-8')
print('card block written:', len(L), 'lines;', 'tickets:', block.count('— **$'))
