"""M7 report: writes m7/HEDGE-NETWORK.md from live-book.json, scenario-map.json, strata-map.json, hedge-network.json (+ Kalshi quotes).
Usage (repo root, after m7_design.py): python3 reports/futures/endgame-2026/m7/m7_report.py"""
import os, json, glob, collections
R = os.getcwd(); M7 = os.path.join(R, 'reports/futures/endgame-2026/m7')
B = json.load(open(os.path.join(M7, 'live-book.json'))); M = json.load(open(os.path.join(M7, 'scenario-map.json')))
ST = json.load(open(os.path.join(M7, 'strata-map.json'))); J = json.load(open(os.path.join(M7, 'hedge-network.json')))
KQ = json.load(open(sorted(glob.glob(os.path.join(M7, 'raw/kalshi-quotes-*.json')))[-1]))['quotes']
kq = lambda suf: next((f"{v['yes_bid']}/{v['yes_ask']}c" for k, v in KQ.items() if k.endswith(suf)), 'n/a')
sc = J['scenarios']; P = {p['id']: p for p in J['pieces']}; L = J['legs']; br = J['w15_branches']; bf, an, al = J['book_before'], J['book_after_new_pieces'], J['book_after_incl_legacy']
pc = lambda x: f"{100 * x:.1f}%"; C = ['S2', 'S1b', 'S1a', 'S1c', 'S3', 'fine']; CP = J['columns']
def lg(k): v = L[k]; return f"{v['am']} (floor {v['floor']}; p {v['p_mkt'] if v['p_mkt'] is not None else v['p_model']}{'' if v['p_mkt'] is not None else ' model'})"
o = []; w = o.append
w('# M7 open-slot hedge network, W16-W18 (futures endgame), 2026-12-15 PM PT. Proposal only; Andy places every ticket.')
w('Scripts (m7/): m7_fetch_kalshi.py, m7_scenarios.py, m7_strata.py, m7_design.py, m7_report.py. Data: live-book.json, scenario-map.json, strata-map.json, hedge-network.json, raw/.')
w(f"Engine: the 12/15 M2 sims (40,000 seasons, W14 final; W15 is NOT final, so no rerun) + an exact seeded bracket per world, so every world carries the full book's expected net (SB winner, exactas, Kalshi, GB playoffs YES, BUF O10.5).")
w('')
w('## Summary')
w(f"- **Book now:** live stake ${B['stake_live']:.2f} (+${B['stake_total'] - B['stake_live']:.2f} dead PHI/BAL), face ${B['face_live']:,.0f}. Model E[net] {bf['ev']:+.1f}, P(lose money) {pc(bf['p_neg'])}.")
w(f"- **GB missing the playoffs is the base world (GB out {pc(ST['gb_out']['p'])}).** It holds 99% of the whole-book shortfall, but hedging it costs about $1 per $1 (Kalshi GB NO {kq('PLAYOFF-27-GB')} YES), so it stays unhedged by design (M6). Only its no-fault slice is hedged (M6 ladder).")
w(f"- **One scenario dominates everything else: BUF loses the AFC #1 seed (S1), {pc(sc['S1']['p'])}.** E[book] drops ${sc['S1']['hurt_vs_mu']:.0f} when it happens; it holds {pc(sc['S1']['share_bad_within_gb_stratum'])} of the bad-world loss inside either GB stratum ({pc(sc['S1']['share_bad_whole_book'])} of the whole book).")
w(f"  Sub-paths: S1a DEN takes #1 {pc(sc['S1a']['p'])}; S1b BUF falls to #3 or lower {pc(sc['S1b']['p'])} (hurt ${sc['S1b']['hurt_vs_mu']:.0f}, the worst). Hurt positions: {'; '.join(sc['S1']['positions_hurt'][:4])}.")
w(f"  The 12/25 game decides it: **BUF@DEN is worth ${-M['leverage'][0]['delta']:.0f} to the book** (the biggest swing of any W15-W18 game). If DEN wins, P(S1) is 21-94% depending on W15; if BUF wins, 1-12%.")
w(f"- Other named scenarios: S2 GB wins out and still misses {pc(sc['S2']['p'])} (M6); S3 SEA misses while GB is out {pc(sc['S3']['p'])} (hurts SEA-BUF/SEA-CIN/SEA-KC). S1+S2+S3 cover {pc(J['coverage_of_bad_world_loss']['within'])} of the bad-world loss within GB strata ({pc(J['coverage_of_bad_world_loss']['whole'])} of the whole book). CHI, PIT, CIN, MIN and SF-seed events each capture under $10 (P x hurt); \"KC loses the West\" ($16) is the DEN side of S1.")
w(f"- **Recommended W16 network (new stake max ${J['new_stake_max']:.2f} incl. M6 and a $15 W17-18 reserve; under the $100 cap):**")
w(f"  1. **N1 BKR open-slot \"DEN path\", $20 BetPoints:** DEN ML v BUF 12/25 {lg('DEN W16')} + OPEN W17 + OPEN W18. Fill DEN@NE {lg('DEN W17')} + DEN v LAC {lg('DEN W18')}; if S1 is already >=85% after 12/25, re-aim both slots (GB alive: SEA@CAR + SEA@LAR, the M6 kill legs; GB dead: CAR v SEA + LAR v SEA).")
w(f"  2. **N3 BKR open-slot \"BUF slips twice\", $4:** DEN v BUF 12/25 + OPEN W17 MIA ML v BUF {lg('MIA W17')} + OPEN W18 DEN v LAC. Pays ~${P['N3']['max_pay']:.0f}; aimed at S1b.")
w(f"  3. **N4 BKR open-slot CARRIER, $12:** CIN ML @IND 12/26 {lg('CIN W16')} + 2 OPEN. The versatile piece: after 12/25 its slots go to whichever scenario is live (DEN path / GB no-fault / SEA-out).")
w(f"  4. **Legacy 731536472 (equity $77.01): side = DEN ML v BUF 12/25**, total later (WC/Div). ${P['L-731536472']['max_pay']:.0f} of equity if DEN wins.")
w(f"  5. **M6 GB ladder unchanged** (Ticket A $2.50 W15; W16 opens $2.60/$6.50 only if alive). Gate: skip 1, 2 and 4 if BUF beats CHI **and** DEN loses at LV in W15 (then P(S1 | DEN beats BUF) is only {br[1]['p_S1_if_DEN_beats_BUF']:.0%}).")
w(f"- **Effect (model):** E[book | S1] {bf['e_in_S1']:+.0f} -> {an['e_in_S1']:+.0f} with the new pieces -> {al['e_in_S1']:+.0f} with the legacy side (S1 stake mostly recovered). Cost: E[net] {bf['ev']:+.1f} -> {an['ev']:+.1f} -> {al['ev']:+.1f} (vig on ~$45 of tickets and the $77 legacy side); 'book does fine' worlds {bf['e_fine']:+.0f} -> {an['e_fine']:+.0f} -> {al['e_fine']:+.0f}.")
w(f"- Every price is ESTIMATED: W16 from Kalshi game mids + 4.5% hold (BKR/DK W16 moneylines not captured; DK W16 spreads are posted), W17-18 from the model (no lines yet). Verify at placement.")
w('')
w('## Payoff matrix (model; columns are a partition of the 40k worlds, hit % / expected net $ in that column)')
w('| piece | cost (max) | source / bankroll | ' + ' | '.join(f"{c} ({pc(CP[c]['p'])})" for c in C) + ' | E net all |')
w('|---|---|---|' + '---|' * (len(C) + 1))
tot = collections.defaultdict(float); totl = collections.defaultdict(float)
for pid in ['M6-A', 'M6-LAR', 'M6-SEAlite', 'N1', 'N3', 'N4', 'N5', 'L-731536472', 'L-731062665']:
    p = P[pid]; w(f"| {pid} | ${p['max_cost']:.2f} | {p['funding']} / {p['bankroll']} | " + ' | '.join(f"{p['cols'][c]['p_hit']:.0%} / {p['cols'][c]['e_net']:+.0f}" for c in C) + f" | {p['e_net']:+.2f} |")
    for c in C: (totl if pid.startswith('L-') else tot)[c] += p['cols'][c]['e_net']
w('| **new pieces total** | | | ' + ' | '.join(f"{tot[c]:+.0f}" for c in C) + f" | {sum(P[x]['e_net'] for x in P if not x.startswith('L-')):+.2f} |")
w('| **+ legacy sides** | | | ' + ' | '.join(f"{tot[c] + totl[c]:+.0f}" for c in C) + f" | {sum(P[x]['e_net'] for x in P):+.2f} |")
w('| book alone, E[net] in column | | | ' + ' | '.join(f"{CP[c]['ev_given']:+.0f}" for c in C) + f" | {bf['ev']:+.1f} |")
w(f"Columns: S2 = GB no-fault miss; S1b = BUF #3 or lower; S1a = DEN #1 with BUF #2; S1c = another team #1 with BUF #2; S3 = SEA out while GB out (not S1); fine = everything else.")
w(f"Cash at risk by week (max, new stake): {', '.join(f'{k} ${v:.2f}' for k, v in J['cash_max_by_week'].items())}; reserve $15 (N5 uses $8 only if GB is dead). Off-bankroll if BetPoints/DKP cover it; fallback BKR/BEO cash counts.")
w(f"Legacy equity at risk: W16 $77.01 (731536472, if placed); W18 $104.32 (731062665, only if the M6 ladder is alive). Legacy and rolled winnings are not new stake.")
w('')
w('## 1. Live book and dead list')
g = collections.OrderedDict()
for b in B['book']:
    k = b['key']; lab = ('SB ' + k[1]) if k[0] == 'SB' else (f"{k[1]}-{k[2]}" if k[0] == 'PAIR' else f"{k[0]} {k[1]}")
    lab += ' (Kalshi)' if b['venue'] == 'Kalshi' else ''
    x = g.setdefault(lab, dict(n=0, stake=0, face=0, ex=0, fund=set())); x['n'] += 1; x['stake'] += b['stake']; x['face'] += b['ret']; x['ex'] += b['stake'] if b['bankroll_exempt'] else 0; x['fund'].add({'cash/unspecified': 'cash', 'promo_cash_free_money': 'promo cash', 'free_money': 'free money'}.get(b['funding'], b['funding']))
w('| position | tickets | stake | face (stake+win) | bankroll-exempt stake | funding |'); w('|---|---|---|---|---|---|')
for lab, x in sorted(g.items(), key=lambda z: -z[1]['stake']): w(f"| {lab} | {x['n']} | ${x['stake']:.2f} | ${x['face']:,.2f} | ${x['ex']:.2f} | {', '.join(sorted(x['fund']))} |")
w(f"Totals: stake ${B['stake_live']:.2f} (exempt ${sum(b['stake'] for b in B['book'] if b['bankroll_exempt']):.2f}, counted ${sum(b['stake'] for b in B['book'] if not b['bankroll_exempt']):.2f}); Kalshi is cash. BUF O10.5 is already won (BUF 11-2). No conference-winner positions are open.")
ign = ', '.join('%s $%.2f' % (d['id'], d['stake']) for d in B['dead_ignored']); dl = ', '.join(t for t in M['dead_lt2pct'] if t not in ('PHI', 'BAL'))
w(f"Ignored (PHI/BAL out): {ign}. Effectively dead (<2% playoffs, no positions): {dl}.")
w('Legacy BKR open spots (off-bankroll): ' + '; '.join(f"{l['ticket']} {l['open_spots'] if l['ticket'] != '731063264' else 1} spot(s) equity ${l['locked_value']:.2f}" for l in B['legacy_open_spot']) + '. 731063264 = TOTAL only.')
w('2026 BKR open-spot tickets 742743614 / 742857115 / 742857676 / 742857778: status not updated since W13 (unknown); if alive they are 2026-bankroll resources. Check BKR open bets.')
w('Exposure by team (stake in tickets that need the team; model P(playoffs) / P(conf) / P(SB)): ' + '; '.join(f"{t} ${v['stake']:.0f} {v['p_playoffs']:.0%}/{v['p_conf']:.0%}/{v['p_sb']:.0%}" for t, v in sorted(M['exposure'].items(), key=lambda z: -z[1]['stake'])))
holes = [('SF-JAX', 12.1), ('SF-CIN', 5.8), ('SF-DEN', 4.4), ('MIN-BUF', 2.6), ('DET-KC', 2.1), ('DET-JAX', 2.0), ('MIN-KC', 1.8), ('MIN-JAX', 1.7), ('SEA-JAX', 1.5), ('CAR-BUF', 1.4), ('SF-PIT', 1.2), ('CHI-CIN', 1.2)]
w('Holes after the 12/10 SF-KC / SF-BUF adds (no exacta; model P of the SB pairing): ' + ', '.join(f'{a} {b}%' for a, b in holes) + '. MIN-BUF/CAR-BUF pay only via SB BUF; DET-x only via Kalshi DET SB.')
w(f"Model check: NFC champ SF {M['exposure']['SF']['p_conf']:.0%} in the model vs Kalshi SF NFC {kq('NFCCHAMP-27-SF')}; the model is far longer on SF (M5), which inflates SF-BUF's share of S1's hurt. S1 still ranks first at market SF odds (SB BUF, CHI-BUF, GB-BUF, SEA-BUF all fall with the BUF bye).")
w('')
w('## 2. Scenario map')
w(f"Book E[net] by seed path (model): BUF #1 {M['seed_path']['BUF']['1'][0]:.0%} -> {M['seed_path']['BUF']['1'][1]:+.0f}; #2 {M['seed_path']['BUF']['2'][0]:.0%} -> {M['seed_path']['BUF']['2'][1]:+.0f}; #3 {M['seed_path']['BUF']['3'][0]:.0%} -> {M['seed_path']['BUF']['3'][1]:+.0f}; #4 {M['seed_path']['BUF']['4'][0]:.0%} -> {M['seed_path']['BUF']['4'][1]:+.0f}. DEN #1 {M['seed_path']['DEN']['1'][0]:.0%} -> {M['seed_path']['DEN']['1'][1]:+.0f}; DEN #2 -> {M['seed_path']['DEN']['2'][1]:+.0f}. GB in {ST['gb_in']['p']:.0%} -> {ST['gb_in']['mu']:+.0f}; GB out -> {ST['gb_out']['mu']:+.0f}. Full table: scenario-map.json seed_path.")
w('Book leverage, W16-W18 (E[book | home wins] - E[book | away wins]; hedge side = the result that hurts the book):')
w('| week | game | P(home) model | delta $ | hedge side | network leg |'); w('|---|---|---|---|---|---|')
use = {'BUF@DEN': 'DEN (N1, N3, legacy 731536472)', 'GB@CHI': 'GB (M6); CHI not taken (M6 conflict; GB-loses worlds unhedged by design)', 'DET@GB': 'GB (M6)', 'HOU@GB': 'GB (M6)',
       'BUF@MIA': 'MIA (N3 W17 slot)', 'NYJ@BUF': 'NYJ (reserve re-aim)', 'SEA@CAR': 'SEA if GB alive / CAR if GB dead', 'LAC@DEN': 'DEN (N1 W18 slot)', 'DEN@NE': 'DEN (N1 W17 slot)', 'LAR@SEA': 'M6 only (SEA/LAR straddle)', 'SEA@LAR': 'SEA if GB alive (L2) / LAR if GB dead', 'CIN@IND': 'CIN (N4 carrier)'}
for x in [y for y in M['leverage'] if y['week'] >= 16][:14]: w(f"| W{x['week']} | {x['game']} | {x['p_home_model']:.2f} | {x['delta']:+.1f} | {x['hedge_side']} | {use.get(x['game'], '-')} |")
w('Named scenarios (sim-based near-sufficient W16-W18 result sets; P(E | set) >= 85%, minimal):')
for k in ['S1', 'S1a', 'S1b', 'S2', 'S3']:
    s = sc[k]; w(f"- **{k} {s['name']}**: P {pc(s['p'])}; E[book | {k}] {s['ev_given']:+.0f} (hurt ${s['hurt_vs_mu']:.0f}); share of bad-world loss {pc(s['share_bad_within_gb_stratum'])} within GB strata / {pc(s['share_bad_whole_book'])} whole book. Hurts: {'; '.join(s.get('positions_hurt', [])[:4])}.")
    for d in s.get('defining_sets', [])[:2]: w(f"  - {' + '.join(d['results'])}: P(set) {pc(d['p_set'])}, P({k} | set) {d['p_E_given_set']:.0%}, {pc(d['share_of_E'])} of {k}")
w('  - S2 defining sets: M6 (44 minimal kill sets, all 8 results; core SEA 4-0 or LAR 4-0 + North non-champions; DET at MIN W15 in 30 of 44).')
w('W15 branches (decided before any W16 ticket):')
w('| W15 branch | P | P(S1) | P(S1) if DEN beats BUF | if BUF beats DEN | P(S1b) if DEN beats BUF |'); w('|---|---|---|---|---|---|')
for b in br: w(f"| {b['branch']} | {pc(b['p'])} | {pc(b['p_S1'])} | {b['p_S1_if_DEN_beats_BUF']:.0%} | {b['p_S1_if_BUF_beats_DEN']:.0%} | {b['p_S1b_if_DEN_beats_BUF']:.0%} |")
w('')
w('## 3. Ladder / open-slot design')
w('Rules used: cash tickets <= 4 legs counting OPEN slots; BKR <= 2 open slots, main lines only, fill before kickoff; team-level ML legs only; one side per game across the network in any branch.')
for pid in ['N1', 'N3', 'N4', 'N5', 'L-731536472', 'L-731062665']:
    p = P[pid]; w(f"- **{pid}** {p['title']}. Legs/fills: {p['legs']}. Max cost ${p['max_cost']:.2f}, max payout ${p['max_pay']:.0f}, P(hit) {pc(p['p_hit'])}, E net {p['e_net']:+.2f}. {p['note']}")
w('Fill / re-aim rules after 12/25-12/28 (rerun first; "S1 locked" = P(S1 | results) >= 85% from m7_design.py):')
w('- DEN beat BUF, S1 not locked -> N1 and N4: DEN@NE (W17) + DEN v LAC (W18). N3: MIA v BUF (W17) + DEN v LAC (W18); if DEN loses W17 the tickets with a W17 DEN leg are dead, N3 re-aims its W18 slot to NYJ v BUF.')
w('- DEN beat BUF, S1 locked (e.g. BUF also lost to CHI) -> N1 re-aims: GB alive (won W15+W16) -> SEA@CAR + SEA@LAR (same side as the M6 ladder); GB dead -> CAR v SEA + LAR v SEA (S3). N4 does the same.')
w('- BUF beat DEN (S1 mostly dead; N1/N3/legacy side lost) -> N4 carrier: GB alive -> SEA@CAR + SEA@LAR; GB dead -> CAR v SEA + LAR v SEA. If GB is dead, open N5 from the reserve ($8, W17).')
w('- Stop: any lost leg kills its ticket (no re-buy). Never fill the opposite side of a game another live piece holds in the same branch.')
w('Overlap with the M6 GB ladder: shared games W16 GB@CHI (GB), W17 HOU@GB (GB), W18 DET@GB (GB), W17 SEA@CAR and W18 SEA@LAR (SEA while GB is alive; M7 takes CAR/LAR only after GB is dead, when every M6 ladder is already dead), W16 LAR@SEA (M6 only). No M7 piece takes CHI, HOU, DET or MIA against GB.')
w('Legacy assignment: SUPERSEDED 12/16 by m7/LEGACY-PLAN.md (sides only; the one-side+one-total rule was not Andy\'s). Original 12/15 text:')
w('- 731536472 ($77.01 x2, "most flexible") -> **S1**: side DEN ML v BUF 12/25; total later (WC/Div or a W17-18 model-edge total). Replaces its M6 W18 use.')
w('- 731062665 ($104.32 x2, "one mid-season slot") -> **S2**: side SEA ML @LAR W18 only if the M6 ladder is alive and P(miss | GB+SEA win W18) >= 50% on the rerun; otherwise hold both spots for the playoffs. This replaces M6\'s GB ML + SEA ML pair, which is two sides (not allowed).')
w('- 730888303 ($312.64 x2) and 730737412 ($238.90 x2) ("postseason only", crown tickets) -> **playoff layer**: S1\'s tail (if BUF is a #2-#4 seed, hedge its AFC road) and GB-in payout protection. Totals at WC/Div, sides on conference weekend. Not used in W16-W18 (rule). Override option: 730737412 side = MIA ML v BUF W17 in the DEN-won branch (~$1,450 if it hits; S1b).')
w('- 731063264 ($401.68 equity, 1 spot) -> TOTAL only; backs no scenario. Fill with a model-edge total (W16-W18 or WC); max 2 tickets per slate on one game total.')
w('Direct alternatives (comparison only; Kalshi = cash):')
w('| alternative | stake | price | pays if hit | E net | ' + ' | '.join(C) + ' |'); w('|---|---|---|---|---|' + '---|' * len(C))
for a in J['alternatives']: w(f"| {a['title']} | ${a['stake']} | {a['price']} | ${a['payout_if_hit']:.0f} | {a['e_net']:+.2f} | " + ' | '.join(f"{a['cols'][c]['p_hit']:.0%} / {a['cols'][c]['e_net']:+.0f}" for c in C) + ' |')
w('Read: Kalshi DEN 12/25 is the cash twin of the legacy side (same leg). Kalshi BUF "#2 or better" NO is the cleanest S1b hedge but costs ~14c vs ~9% model (buy only at <= 9c). Kalshi SEA NO is near fair for S3 but pays mostly when GB is in (good worlds).')
w('')
w('## 4. Sizing and funding')
w(f"- Budget (Andy 12/15): new stake < $100 incl. M6. Proposed max ${J['new_stake_max']:.2f}: M6 $11.60 (A $2.50 + conditional $2.60/$6.50), N1 $20, N3 $4, N4 $12, reserve $15 (N5 $8 if GB is dead; $7 spare for one W18 re-aim, e.g. NYJ v BUF if BUF's #1 is in play late). Expected new stake ${J['new_stake_expected']:.2f} + reserve.")
w('- Sizing rule: recover the hurt positions\' stake first, then protect. S1 hurts BUF-linked tickets with ~$281 of stake (SF-BUF, SB BUF, GB-BUF, CHI-BUF incl. Kalshi, SEA-BUF, LAR-BUF, DET-BUF). ' + f"In the DEN-wins-out path the network pays about ${20 * L['DEN W16']['dec'] * L['DEN W17']['dec'] * L['DEN W18']['dec']:.0f} (N1) + ${12 * L['CIN W16']['dec'] * L['DEN W17']['dec'] * L['DEN W18']['dec']:.0f} (N4) + ${77.01 * L['DEN W16']['dec']:.0f} legacy equity (before its total) = ~${20 * L['DEN W16']['dec'] * L['DEN W17']['dec'] * L['DEN W18']['dec'] + 12 * L['CIN W16']['dec'] * L['DEN W17']['dec'] * L['DEN W18']['dec'] + 77.01 * L['DEN W16']['dec']:.0f}, about the $281 stake; other S1 paths get the legacy side and N3 only.")
w(f"  E[book | S1] goes {bf['e_in_S1']:+.0f} -> {al['e_in_S1']:+.0f}. S2: M6 ladder ~$340 + legacy 731062665 ~$196 vs GB stake $235 (stake first, then ~$300 of protection). S3: re-aimed slots + N5 (~$37), partial by design (hurt $34 inside the GB-out stratum).")
w('- Funding: BKR open-slot tickets (N1, N3, N4) from BKR BetPoints (off-bankroll; balance last logged 6,899 pts on 9/21, cash value unverified); M6 pieces and N5 from DKP winnings (off-bankroll; check the Saturday-reset weekly limit). Fallback: BKR or BEO cash (counts). Planned split: ' + f"${J['new_stake_max']:.2f} off-bankroll / $0 cash; worst case all cash.")
w('')
w('## 5. Weekly playbook')
w('| when | do | price floor (est.) | triggers |'); w('|---|---|---|---|')
w(f"| W15 (by SEA@PHI Sat 12/19) | M6 Ticket A only ($2.50) | parlay >= +240 | per M6 |")
w(f"| Mon 12/21 after MNF (fresh chat) | rerun chain (below); read the W15 branch row | - | branch decides the W16 set |")
w(f"| W16, before the first W16 kickoff (HOU@PHI Thu 12/24 5:15 PM PT; DEN-BUF Fri 12/25 1:30 PM PT) | N1 $20, N3 $4, N4 $12 (BKR), legacy 731536472 side DEN; M6 W16 rolls/opens | DEN {L['DEN W16']['floor']}, CIN {L['CIN W16']['floor']} | skip N1/N3/legacy if BUF beat CHI and DEN lost at LV; if BUF lost to CHI and DEN won, keep all (P(S1 | DEN beats BUF) {br[2]['p_S1_if_DEN_beats_BUF']:.0%}) |")
w(f"| W17 (lines ~12/27; fill before each game) | fill N1/N3/N4 slots per the rules; N5 $8 if GB dead | DEN@NE {L['DEN W17']['floor']}, MIA {L['MIA W17']['floor']}, SEA@CAR {L['SEA W17']['floor']}, CAR {L['CAR W17']['floor']} | rerun first; re-aim if S1 locked or dead |")
w(f"| W18 (~1/9-1/10) | fill W18 slots; legacy 731062665 side SEA@LAR if the M6 ladder is alive | DEN v LAC {L['DEN W18']['floor']}, SEA@LAR {L['SEA W18']['floor']}, LAR v SEA {L['LAR W18']['floor']} | L2 only if P(miss | GB+SEA win) >= 50% |")
w('Rerun (repo root, foreground; background jobs die when a bridge call ends): python3 reports/futures/endgame-2026/scripts/m2_fetch_espn.py && m2_check_schedule.py && m2_probs.py && for s in 1 2 3 4: m2_sim.py 10000 $s 4;')
w('then the M6 chain (STAGE=s1, s2m, s2k, final for m6/m6_nofault.py 36 240 4 -> m6_analyze -> m6_hedge -> m6_report); then m7/m7_fetch_kalshi.py <stamp> -> m7_scenarios.py -> m7_strata.py -> m7_design.py -> m7_report.py.')
w('')
w('## 6. Rule conflicts for Andy, and price flags')
w('- RETRACTED 12/16: the "one side + one total" legacy rule was not Andy\'s. Legacy plan now in m7/LEGACY-PLAN.md.')
w('- Legacy usage rules (open-parlays-2026.json): 730888303/730737412 are postseason-only, so they are not used in W16-W18 even though the 12/15 brief listed them; 731062665\'s mid-season slot is meant for a "very high-confidence" leg and SEA@LAR is ~51%. The 10-28 plan fills totals first and keeps sides for conference weekend; this plan fills sides first on 731536472/731062665.')
w('- One side per game: the network is branch-consistent, but M6 itself can hold both sides of LAR@SEA in W16 (A2 SEA leg and the LAR ladder) if GB, SEA, DET and LAR all win W15. Keep (mutually exclusive no-fault paths, $5.10) or drop one.')
w('- CHI is the book\'s W16 hedge side vs GB (delta $66) but is not taken (M6 conflict; GB-loses worlds are unhedged by design).')
w('- Prices: W16 moneylines ESTIMATED from Kalshi mids (12/15 19:35 PT) + 4.5% hold; W17-18 ESTIMATED from the model (no lines); W15 DK prices from M6 (12/15). BEO futures 12/15 18:01Z. Kalshi BUF/SEA/DEN futures quotes 12/15. BetPoints value and DKP balance unverified.')
w('- Model caveats: W15-18 ADJ held from the W15 Tue v0 set; SF is far longer in the model than the market; S1 hurt uses model playoff odds. The sims are pre-W15: every W16 decision waits for the Mon 12/21 rerun.')
open(os.path.join(M7, 'HEDGE-NETWORK.md'), 'w').write('\n'.join(o) + '\n'); print('lines', len(o))
# ---- machine-readable design decisions -> hedge-network.json (re-added on every report run)
J['recommended_w16'] = dict(
    gate='Skip N1, N3 and the legacy 731536472 side if BUF beat CHI and DEN lost at LV in W15; M6 pieces follow the M6 W15 roll/stop table.',
    deadline='Before each ticket\'s first leg: DEN-BUF Fri 12/25 1:30 PM PT; CIN@IND Sat 12/26 1:30 PM PT (first W16 game HOU@PHI Thu 12/24 5:15 PM PT).',
    tickets=[dict(id='N1', book='BKR', stake=20.0, funding='BKR BetPoints (fallback BKR cash)', fixed=['DEN ML v BUF (W16)'], open_slots=2,
                  fills={'DEN beat BUF, S1 < 85%': ['DEN ML @NE (W17)', 'DEN ML v LAC (W18)'], 'S1 >= 85%, GB alive': ['SEA ML @CAR (W17)', 'SEA ML @LAR (W18)'],
                         'S1 >= 85%, GB dead': ['CAR ML v SEA (W17)', 'LAR ML v SEA (W18)']}, floor=L['DEN W16']['floor']),
             dict(id='N3', book='BKR', stake=4.0, funding='BKR BetPoints', fixed=['DEN ML v BUF (W16)'], open_slots=2,
                  fills={'DEN beat BUF': ['MIA ML v BUF (W17)', 'DEN ML v LAC (W18); NYJ ML v BUF if DEN lost W17']}, floor=L['DEN W16']['floor']),
             dict(id='N4', book='BKR', stake=12.0, funding='BKR BetPoints', fixed=['CIN ML @IND (W16)'], open_slots=2,
                  fills={'DEN beat BUF, S1 < 85%': ['DEN ML @NE (W17)', 'DEN ML v LAC (W18)'], 'else GB alive': ['SEA ML @CAR (W17)', 'SEA ML @LAR (W18)'],
                         'else GB dead': ['CAR ML v SEA (W17)', 'LAR ML v SEA (W18)']}, floor=L['CIN W16']['floor']),
             dict(id='L-731536472', book='BKR legacy', stake=0.0, equity_at_risk=77.01, fixed=['side: DEN ML v BUF (W16)'], open_slots=1, fills={'later': ['total, WC/Div or W17-18 model-edge']}),
             dict(id='N5', book='DKP/BKR', stake=8.0, funding='reserve (DKP winnings)', when='W17 only if GB is dead after 12/25', legs=['CAR ML v SEA (W17)', 'LAR ML v SEA (W18)'])],
    m6='Unchanged (Ticket A W15 $2.50; W16 opens LAR $2.60 / SEA-lite $6.50 if alive); its W18 legacy pair moves to 731062665 as one side (SEA ML @LAR) + a total.')
J['legacy_assignment'] = {'731536472': 'S1: side DEN ML v BUF 12/25; total later', '731062665': 'S2: side SEA ML @LAR W18 only if the M6 ladder is alive; else hold for playoffs',
                          '730888303': 'playoff layer (postseason-only rule): totals WC/Div, side conference weekend', '730737412': 'playoff layer (postseason-only rule); override option MIA ML v BUF W17 (S1b)',
                          '731063264': 'TOTAL only; no scenario (model-edge total W16-18 or WC)'}
J['rule_conflicts'] = ['RETRACTED 12/16: one-side+one-total rule was not Andy\'s (see LEGACY-PLAN.md)', 'crown tickets 730888303/730737412 postseason-only -> not used W16-18 despite the 12/15 brief',
                       '731062665 mid-season slot meant for a very high-confidence leg; SEA@LAR ~51%', '10-28 plan fills totals first, sides at conference weekend; this plan fills sides first',
                       'M6 can hold both sides of LAR@SEA in W16 (A2 SEA leg + LAR ladder)', 'CHI (book hedge side vs GB, $66) not taken: M6 conflict']
json.dump(J, open(os.path.join(M7, 'hedge-network.json'), 'w'), indent=1)
