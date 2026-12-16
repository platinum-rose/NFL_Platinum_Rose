"""M6 step 5: build GB-NOFAULT-HEDGE.md + gb-nofault-hedge.json + proposal-w15-gb-nofault.json from the m6 data files. Run from repo root."""
import os, json
H = os.path.join(os.getcwd(), 'reports/futures/endgame-2026'); M6 = os.path.join(H, 'm6')
X = json.load(open(os.path.join(M6, 'gb-exposure.json'))); E = X['summary']
NF = json.load(open(os.path.join(M6, 'nofault-results.json'))); HO = json.load(open(os.path.join(M6, 'hedge-options.json')))
L = HO['ladders']; K = HO['kalshi_no']; PS = HO['P_S_model']; SC = NF['sim_crosscheck']
pc = lambda x, d=1: f"{100 * x:.{d}f}%"
A, SL, LR, K4, W18 = L['NF-SEA (no-fault exact, SEA path)'], L['NF-SEA lite from W16'], L['NF-LAR from W16'], L['KILL-SEA4 (no GB legs)'], L['W18 legacy pair GB+SEA']
a_stake = 2.50; a_ret = round(a_stake * A['total_dec'], 0); sl_st = 6.50; lr_st = 2.60
lr_ret = round(lr_st * LR['total_dec'], 0); sl_ret = round(sl_st * SL['total_dec'], 0); leg_ret = round(77.01 * W18['total_dec'], 0)
def en(L_, st, ret, s): h = L_['by_scenario'][s]['p_hit_given'] or 0; return h * ret - st
rows = [('(a) Kalshi GB playoffs NO x1,245 @80c', f"${K['capital_to_recover_stake']:,.0f} cash (bankroll)", f"-${K['capital_to_recover_stake']:,.0f}", '+$235 (always)', '+$235', '100% (S2+S3)', f"needs P(miss) > {pc(K['cost_per_contract'])}; mkt {pc(K['no_ask'],0)}, model {pc(1-PS['S1_gb_in'])}"),
        ('(b1) NF-SEA exact ladder W15-18, $2.50 start', '$2.50 DKP winnings (fallback BEO cash)', f"{en(A,a_stake,a_ret,'S1_gb_in'):+.2f} (hits {pc(A['by_scenario']['S1_gb_in']['p_hit_given'])})", f"+${a_ret:.0f} if it lands; hits {pc(A['coverage_of_S2'],0)} (E {en(A,a_stake,a_ret,'S2_nofault_miss'):+.0f})", '-$2.50', f"{100*a_ret/E['stake_total']:.0f}% when it lands", f"dec {A['total_dec']} vs fair {A['fair_dec_model']} (model)"),
        ('(b2) + W16 opens if alive: NF-LAR $2.60, NF-SEA-lite $6.50', 'up to $9.10 more, same source', '~0 (rare double win)', f"LAR +${lr_ret:.0f} ({pc(LR['coverage_of_S2'],0)} of S2); SEA-lite +${sl_ret:.0f} (+17 pts)", 'opened only if GB won W15; dies with the next GB loss', '~100% when one lands; S2 coverage ~93% combined', f"LAR dec {LR['total_dec']} / SEA-lite {SL['total_dec']}"),
        ('(b3) kill-only SEA 4-0 parlay (no GB legs)', f"${K4['stake_to_recover_stake']:.0f} cash", f"hits {pc(K4['by_scenario']['S1_gb_in']['p_hit_given'],0)}", f"+$235 if it lands; hits {pc(K4['coverage_of_S2'],0)}", f"hits {pc(K4['by_scenario']['S3_loses_and_misses']['p_hit_given'],0)}", '100% when it lands', f"dec {K4['total_dec']} vs fair {K4['fair_dec_model']}"),
        ('(c) RECOMMENDED = b1 + b2 + W18 legacy pair (conditional)', '$2.50 now; <= $9.10 W16 if alive; legacy $77.01 only if alive at W18', '~0; double win if GB gets in anyway', f"E[payout | S2] ~ $400 (SEA path ${a_ret:.0f} + legacy ~${leg_ret:.0f})", '-$2.50 to -$11.60 (rarely -$77 legacy if GB loses W18 with the ladder alive)', 'stake 100%+, protection ~45% in expectation', 'all pieces ~fair minus vig')]
mat = '| option | cost / source | S1 GB in (' + pc(PS['S1_gb_in'], 0) + ') | S2 no-fault miss (' + pc(PS['S2_nofault_miss']) + ') | S3 loses & misses (' + pc(PS['S3_loses_and_misses'], 0) + ') | GB stake recovered | break-even |\n|---|---|---|---|---|---|---|\n' + '\n'.join('| ' + ' | '.join(r) + ' |' for r in rows)
ks = NF['kill_sets_certain'][:6]
kst = '\n'.join(f"| {k['p_model']*100:.2f}% / {k['p_market']*100:.2f}% | " + '; '.join(r.split(' -> ')[1] + ' (' + r.split(' ')[0] + ' ' + r.split(' ')[1] + ')' for r in k['results']) + f" | W{k['confirmed_after_week']} |" for k in ks)
lev = '\n'.join(f"| {x['game']} | {x['kill_side']} | {x['p_out_if_home']*100:.1f}% / {x['p_out_if_away']*100:.1f}% (home/away win) | {x['p_home_model']:.2f} / {x['p_home_mkt']:.2f} |" for x in NF['leverage'][:8])
w15 = '\n'.join(f"| {' '.join(s.split(' -> ')[1] for s in x['results'])} | {x['p_model']*100:.1f}% | {x['p_out_model']*100:.1f}% / {x['p_out_market']*100:.1f}% |" for x in NF['w15_conditional'])
md = f"""# GB no-fault hedge plan (futures endgame M6), 2026-12-15 PM PT. Proposal only; Andy places.
Scripts: m6/m6_exposure.py, m6_nofault.py, m6_analyze.py, m6_hedge.py, m6_report.py. Data: gb-exposure.json, nofault-*.json/npz, hedge-options.json, gb-nofault-hedge.json.

## Summary
- **GB wins out (11-6) and still misses: {pc(NF['p_out_given_4_0']['model'])} (model) / {pc(NF['p_out_given_4_0']['market'])} (market)**, exhaustive over the 13 games that can matter
  (all 8,192 outcomes, full tiebreakers); the unconditional 40k sim agrees ({pc(1-SC['p_in_given']['4'])}). GB wins out {pc(NF['p_gb_4_0']['model'])} / {pc(NF['p_gb_4_0']['market'])},
  so the no-fault miss is about **{pc(PS['S2_nofault_miss'])}** of all worlds. GB in overall: model {pc(SC['p_gb_in'])}, Kalshi 20/21c, BEO YES +325. At 11-6 GB is the 7th seed {pc(SC['seed_dist_given_4_0']['7'],0)}, 6th {pc(SC['seed_dist_given_4_0']['6'],0)}.
- **Andy's read is right, with one amendment.** DET, SEA and LAR results decide it, but the tiebreak team is **MIN** (swept GB 2-0): a GB-MIN tie at 11-6 is lost every time.
  How GB goes out at 11-6 (pts of the {pc(NF['p_out_given_4_0']['model'])}): beaten on record {pc(NF['steps_model'].get('record',0))} (SEA 12-5 plus both North non-champions at 12-5+), MIN head-to-head {pc(dict(NF['top_paths_model']).get('head-to-head [GB/MIN -> MIN]',0))},
  LAR head-to-head {pc(dict(NF['top_paths_model']).get('head-to-head [GB/LAR -> LAR]',0))} (LAR wins out; beat GB 26-13 in W12), SEA on SOV {pc(NF['steps_model'].get('strength of victory',0),2)} (SEA 11-6 only if its loss is at PHI: common games 5-1 each).
- **Kill sets:** {NF['n_kill_sets']} minimal sets, **all 8 results long and none confirmable before W18** (no early lock). Core = SEA wins out + DET wins at MIN in W15 + the North
  non-champions banking 1 more win each. They cover {pc(NF['p_covered_by_certain_kill_sets']['model'])} of the {pc(NF['p_out_given_4_0']['model'])}; SOV/SOS-dependent outcomes {pc(NF['p_out_sov_sos_dependent']['model'],2)}.
  GB opponents CHI (W16) and DET (W18) are kill-set teams: hedge legs never include CHI in W16 or DET in W18 (GB must win those).
- **Recommended plan (c):** a no-fault-exact ML ladder that only pays if GB also wins: W15 3-leg starter **GB + SEA + DET ML, $2.50** (DK now +256), rolled weekly through W18 (about **${a_ret:.0f}**
  if it lands); open a LAR-path ladder ($2.60) and/or a SEA-lite ladder ($6.50) in W16 only if GB has won W15 and that path is still alive; add the legacy BKR 731536472 open-spot pair
  (GB + SEA ML) in W18 only if the ladder is alive. Cash at risk $2.50 now, at most $11.60 total. **Skip Kalshi NO:** it needs ${K['capital_to_recover_stake']:,.0f} to win back $235 and almost all of its payout lands in the GB-loses worlds (out of scope).

## Payoff matrix (model scenario probabilities; prices below)
{mat}

## 1. Exposure (data/futures-imports/andy-portfolio-ledger-2026.json; 19/19 rows reconciled with positions-reconciled.json; nothing edited)
| piece | n | stake | face to-win |
|---|---|---|---|
| GB Super Bowl (BEO; $70 cash + $9.12 promo reload, blended +3714) | {E['by_market']['superbowl']['n']} | ${E['by_market']['superbowl']['stake']:.2f} | ${E['by_market']['superbowl']['to_win']:,.0f} |
| GB SB exactas vs BUF/BAL/KC/CIN/PIT/DEN/JAX (BEO, cash) | {E['by_market']['superbowl_matchup']['n']} | ${E['by_market']['superbowl_matchup']['stake']:.2f} | ${E['by_market']['superbowl_matchup']['to_win']:,.0f} |
| GB make playoffs YES -120 (BEO 995676044) | 1 | $20.00 | $16.67 |
| **Total** | {E['n_rows']} | **${E['stake_total']:.2f}** (cash ${E['stake_cash']:.2f}, promo ${E['stake_promo']:.2f}) | ${E['face_to_win_total']:,.0f} |
- In every GB-miss world all 19 tickets lose: **${E['stake_total']:.2f} stake**, face payout ${E['face_return_total']:,.0f}. Market value of the GB book (BEO 12/15) ${E['ev_return_mkt']:.2f}, i.e. **${E['ev_return_given_gb_in']:.0f} expected return given GB gets in** (payout-protection target; stake + that = ${HO['targets']['stake_plus_ev_given_in']:.0f}).
- Out of scope (GB in, then loses in the playoffs): the 4 SB + 14 exacta tickets die there too; only the make-playoffs YES pays.
- No other GB-dependent legs: no pending GB legs in user-placed-wagers; 2026 open-spot tickets are both dead (742743614 lost 12/7); Kalshi holds DET SB + BUF-CHI only.
  Natural partial offsets if GB misses: SEA exactas ($67.09), LAR exactas ($20), CHI exactas ($74.87), DET (Kalshi SB $40 + BUF-DET $5).
- Hedge funding left: Kalshi $25 bonus and BEO $17.39 free bet are both already spent (m5). Legacy BKR open spots (off-bankroll): 731536472 ($77.01, 2 spots), 731062665 ($104.32, 2),
  730888303 ($312.64, 2), 730737412 ($238.90, 2); 731063264 ($200.84 shown, 1 spot, must be a total).

## 2. Standings + engine (all W14 final, incl. MNF)
- m2_fetch_espn -> m2_check_schedule (272/272, standings 32/32 vs ESPN) -> m2_probs (now on fair_lines_w15.py, W15 Tue v0 ADJ; DK via ESPN for W15-16) -> m2_sim 4 x 10k.
  Tiebreaker tests 10/10. 12/8 outputs archived in m2/archive-2026-12-08/. m2_analyze not rerun (its file names are hard-wired to 12-08); fresh odds are in nofault-results.json.
- NFC: SF 12-1, CHI 11-2, DET 10-3, MIN 10-3, SEA 8-5, NYG 7-5-1, GB 7-6, CAR 7-6, LAR 7-6, WAS 6-6-1. Playoff odds (model): SEA {pc(SC['nfc_po']['SEA'],0)}, LAR {pc(SC['nfc_po']['LAR'],0)}, DET {pc(SC['nfc_po']['DET'],0)}, GB {pc(SC['nfc_po']['GB'],0)}.
- GB at 4-0 cannot win the North (each CHI/DET/MIN collapse path forces another of them to 12+ wins). Why only 13 games matter: SF wins the West in every world (12 wins, swept SEA);
  NYG can reach .647 only as East champ (WAS max 10-6-1), CAR only as South champ (TB max 9-8). So the race is GB vs the two North non-champions, SEA and LAR.
- P(GB in) by GB wins (sim): 4-0 {pc(SC['p_in_given']['4'])}, 3-1 {pc(SC['p_in_given']['3'])}, 2-2 {pc(SC['p_in_given']['2'])}.

## 3. No-fault elimination paths (conditional on GB 4-0)
Top minimal kill sets (prob. model / market, independent of GB's own games):
| prob | results (all required) | confirmed |
|---|---|---|
{kst}
(Full list of {NF['n_kill_sets']}: nofault-results.json. Each has SEA 4-0; MIN and DET need one more non-GB win each.)

Per-game leverage, P(GB out | 4-0) if the home or away side wins (model):
| game | kill side | P(out) home / away | P(home) model / market |
|---|---|---|---|
{lev}

After W15, P(miss | GB wins out), by W15 results (SEA@PHI, CHI@BUF, DAL@LAR, DET@MIN winners):
| W15 winners | P(that W15) | P(miss) model / market |
|---|---|---|
{w15}

## 4. Hedge design
- **(a) Kalshi GB playoffs NO** (KXNFLPLAYOFF-27-GB, YES 20/21c -> NO ask 80c, fee ~1.1c): +18.9c per contract when GB misses. Recovering $235 takes 1,245 contracts = ${K['capital_to_recover_stake']:,.0f} at risk,
  lost in full whenever GB gets in (~20%). It pays the same in S3 as in S2, and S2 is about 1% of its payout weight. Kalshi is cash and counts toward the bankroll. Not recommended.
- **(b) Kill-set ladders.** The legs are compounding ML rolls, one ticket a week, because W17-18 aren't posted and BKR open-spot tickets cap out at 2 open slots.
  - b1 NF-SEA exact: GB ML every week + SEA ML every week + DET ML W15. Dec {A['total_dec']} (fair {A['fair_dec_model']}); lands in {pc(A['coverage_of_S2'],0)} of S2, ~1% of S1, never in S3.
  - NF-SEA-lite (no DET leg) {L['NF-SEA lite (no DET leg)']['total_dec']}x covers {pc(L['NF-SEA lite (no DET leg)']['coverage_of_S2'],0)}. NF-LAR (GB + LAR ML every week) {L['NF-LAR (no-fault exact, LAR path)']['total_dec']}x covers {pc(L['NF-LAR (no-fault exact, LAR path)']['coverage_of_S2'],0)}. The SEA and LAR paths can't both be alive after 12/25 (LAR@SEA), so their coverage adds up.
  - b3 kill-only SEA 4-0 (no GB legs) {K4['total_dec']}x: needs ${K4['stake_to_recover_stake']:.0f} to pay $235 and mostly pays in S3. Not recommended for this goal.
- **(c) Mix = recommended:** b1 now, b2 opens in W16 only if alive, and the legacy W18 pair as payout protection. Sizing: stake recovery first (b1 at $2.50 returns ~${a_ret:.0f} >= $235);
  the legacy pair (~${leg_ret:.0f}) moves S2 toward the ${HO['targets']['stake_plus_ev_given_in']:.0f} protection target. Every piece is fair-priced minus vig (ladder EV about -20 to -35% of a few dollars).

## 5. Week-by-week schedule (Andy places; re-verify every price at placement)
| week / deadline | place | floor price | stop / roll trigger |
|---|---|---|---|
| W15, before SEA@PHI kicks off Sat 12/19 | **Ticket A**: 3-leg ML parlay GB (v MIA) + SEA (@PHI) + DET (@MIN), **$2.50**, DKP winnings (fallback BEO cash) | parlay >= +240 (DK now GB -930, SEA -660, DET +179 = +256) | GB loses to MIA: STOP everything (the no-fault world is gone) |
| W15 settle, Mon 12/21 | nothing new | - | A won: roll all of it into W16 A2. A lost only on DET (GB+SEA won): open SEA-lite if P(miss) >= 5% in the W15 table, $3 if 3-5%, else skip. GB+LAR won: open LAR ladder |
| W16, before the first Christmas kickoff Fri 12/25 | A2 / SEA-lite: GB ML @CHI + SEA ML v LAR ($6.50 if a fresh SEA-lite). LAR ladder: GB ML @CHI + LAR ML @SEA, $2.60 | GB >= +170 (Kalshi 34c = +181); SEA >= -200 (66c); LAR >= +160 (35c) | exactly one of the SEA/LAR ladders survives 12/25; any lost leg = ladder dead, no re-buy |
| W17, before the first W17 kickoff (lines post ~12/27) | roll: GB ML v HOU + SEA ML @CAR (est. dec {SL['weekly_dec'].get(17)}) or + LAR ML @TB (est. {LR['weekly_dec'].get(17)}) | rung >= 2.4 (SEA) / 2.7 (LAR) | rerun m6 (below) first; pause if P(miss given GB wins out) < 10% |
| W18, before the first W18 kickoff (~1/9) | final roll: GB ML v DET + SEA ML @LAR (est. {SL['weekly_dec'].get(18)}) or + LAR ML v SEA (est. {LR['weekly_dec'].get(18)}). Protection: legacy BKR **731536472** both spots = GB ML + SEA ML (~$77.01 -> ~${leg_ret:.0f}) | pair >= 2.8 | legacy fill only if the SEA ladder is alive and P(miss given GB+SEA win W18) >= 50% on the rerun |
Bankrolls: ladders = DKP winnings (off the NFL bankroll; check the Saturday-reset weekly limit) or BEO cash (counts). Legacy open spots = off-bankroll. No Kalshi.
Weekly rerun (repo root): m2_fetch_espn.py -> m2_probs.py -> m6/m6_nofault.py (STAGE=s1, s2m, s2k, final; args 36 240 4) -> m6/m6_analyze.py -> m6/m6_hedge.py -> m6/m6_report.py.

## 6. Prices and flags
- DK W15 MLs: reports/intel/w15-model/dk-lines-2026-12-15-1750.json (Team 2 capture, 12/15 5:50 PM PT): fresh. DK W16: look-ahead spreads via ESPN (no ML). Kalshi game + playoff markets: m6/raw/kalshi-*.json (12/16 ~02:00Z): fresh.
- **W17-18 prices are ESTIMATED** (no market posted): market-implied ratings ridge-fit to the 32 DK W15-16 spreads + 4.5% hold. BEO futures: betonline-2026-12-15.json (12/15 18:01Z); BEO NO side not captured. DK futures not captured (no browser by rule; no TheOddsAPI).
- Model probabilities use the W15 Tue v0 injury ADJ (DET -1.0 OL, BAL Brissett, PHI Milton, etc.), to be re-verified after Wed/Thu practice reports. The market variant reuses model background draws for SOV/SOS (effect < 0.1 pt).
"""
open(os.path.join(M6, 'GB-NOFAULT-HEDGE.md'), 'w').write(md)
plan = [dict(week=15, deadline='before SEA@PHI kickoff Sat 2026-12-19', ticket='A', legs=['GB ML v MIA', 'SEA ML @PHI', 'DET ML @MIN'], stake=a_stake, floor='parlay >= +240', funding='DKP winnings (off-bankroll); fallback BEO cash'),
        dict(week=16, deadline='before first Christmas kickoff 2026-12-25', ticket='A2/SEA-lite/LAR', legs=['GB ML @CHI', 'SEA ML v LAR | LAR ML @SEA'], stake='roll / $6.50 / $2.60', floor='GB >= +170, SEA >= -200, LAR >= +160'),
        dict(week=17, ticket='roll', legs=['GB ML v HOU', 'SEA ML @CAR | LAR ML @TB'], floor='rung >= 2.4 / 2.7', note='prices estimated'),
        dict(week=18, ticket='roll + legacy 731536472 pair (conditional)', legs=['GB ML v DET', 'SEA ML @LAR | LAR ML v SEA'], floor='pair >= 2.8', note='legacy fill only if alive and P(miss | GB+SEA win) >= 50%')]
out = dict(generated='2026-12-15 PM PT', track='futures-endgame M6', summary=dict(p_miss_given_4_0=NF['p_out_given_4_0'], p_gb_4_0=NF['p_gb_4_0'], scenario_probs_model=PS,
           p_gb_in=dict(model=SC['p_gb_in'], kalshi_yes_bid_ask=[0.20, 0.21], beo_yes='+325'), n_kill_sets=NF['n_kill_sets'], kill_sets_confirmable_before_w18=False,
           recommended='c', cash_now=a_stake, cash_max=round(a_stake + sl_st + lr_st, 2)), exposure=E, nofault={k: NF[k] for k in ('steps_model', 'top_paths_model', 'leverage', 'w15_conditional', 'kill_sets_certain', 'p_covered_by_certain_kill_sets', 'p_out_sov_sos_dependent', 'sim_crosscheck')},
           hedge_options=HO, plan=plan, flags=['W17-18 prices estimated', 'BEO NO side not captured', 'DK futures not captured', 'ADJ = W15 Tue v0'])
json.dump(out, open(os.path.join(M6, 'gb-nofault-hedge.json'), 'w'), indent=1)
prop = [dict(id='w15-gb-nofault-A', title='GB no-fault hedge ladder, rung 1: GB ML + SEA ML + DET ML (W15), $2.50, roll weekly through W18 per m6 plan', family='game_line_parlay',
             funding='promo', source_doc='reports/futures/endgame-2026/m6/GB-NOFAULT-HEDGE.md', book='DKP', price='+256', stake=a_stake, status='proposed',
             note='Futures hedge (not a weekly card pick). DKP winnings off-bankroll; fallback BEO cash. Roll triggers in the source doc. W16-18 rungs logged when proposed in those weeks.',
             legs=[dict(game='MIA @ GB', kind='ml', team='GB', price='-930'), dict(game='SEA @ PHI', kind='ml', team='SEA', price='-660'), dict(game='DET @ MIN', kind='ml', team='DET', price='+179')])]
json.dump(prop, open(os.path.join(M6, 'proposal-w15-gb-nofault.json'), 'w'), indent=1)
print(len(md.splitlines()), 'md lines;', 'A ret', a_ret, 'LAR ret', lr_ret, 'SEA-lite ret', sl_ret, 'legacy', leg_ret)
