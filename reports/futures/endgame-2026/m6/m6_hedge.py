"""M6 step 4: hedge options vs the three GB scenarios (S1 GB in / S2 no-fault miss = 4-0 and out / S3 loses a game and misses), using the
40k model sims (m2/sim chunks 1-4) for joint hit rates, and live prices: DK W15 MLs (dk-lines 12/15 17:50 PT), Kalshi asks (m6/raw, 12/16 ~02:00Z),
W17-18 ESTIMATED (market-implied ratings + 4.5% hold). Read-only. Out: m6/hedge-options.json"""
import os, sys, json, glob, numpy as np
R0 = os.getcwd(); H = os.path.join(R0, 'reports/futures/endgame-2026'); M6 = os.path.join(H, 'm6'); sys.path.insert(0, os.path.join(H, 'scripts'))
from tiebreakers import IDX, norm
M = json.load(open(os.path.join(M6, 'nofault-meta.json'))); GM = M['games']; EXP = json.load(open(os.path.join(M6, 'gb-exposure.json')))['summary']
KJ = json.load(open(sorted(glob.glob(os.path.join(M6, 'raw/kalshi-*.json')))[-1])); KG = {m['ticker']: m for m in KJ['markets']['KXNFLGAME']}
KP = {m['ticker']: m for m in KJ['markets']['KXNFLPLAYOFF']}
DK = {'@'.join(norm(x) for x in k.split('@')): v for k, v in json.load(open(os.path.join(R0, 'reports/intel/w15-model/dk-lines-2026-12-15-1750.json')))['games'].items()}
S = np.concatenate([np.load(os.path.join(H, f'm2/sim/chunk-{s}.npz'))['seeds'] for s in (1, 2, 3, 4)])
HS = np.concatenate([np.load(os.path.join(H, f'm2/sim/chunk-{s}.npz'))['home_sign'] for s in (1, 2, 3, 4)])
gk = {(g['week'], g['away'], g['home']): g['k'] for g in GM}
def find(week, team):
    return [g for g in GM if g['week'] == week and team in (g['away'], g['home'])][0]
won = lambda week, team: HS[:, find(week, team)['k']] == (1 if find(week, team)['home'] == team else -1)
gb4 = won(15, 'GB') & won(16, 'GB') & won(17, 'GB') & won(18, 'GB'); inn = S[:, IDX['GB']] > 0
SC = {'S1_gb_in': inn, 'S2_nofault_miss': gb4 & ~inn, 'S3_loses_and_misses': ~gb4 & ~inn}
P_S = {k: float(v.mean()) for k, v in SC.items()}
dec_ml = lambda ml: 1 + ml / 100 if ml > 0 else 1 + 100 / -ml
def leg_price(week, team):
    g = find(week, team); key = f"{g['away']}@{g['home']}"
    if week == 15 and key in DK:
        ml = DK[key]['ml_home'] if g['home'] == team else DK[key]['ml_away']; return dec_ml(ml), f'DK ML {ml:+d} (12/15 17:50)'
    for t, m in KG.items():
        if t.endswith('-' + team) and (g['away'] + g['home'] + '-') in t and m.get('yes_ask_dollars'):
            a = float(m['yes_ask_dollars']); fee = 0.07 * a * (1 - a); return 1 / (a + fee), f'Kalshi ask {a*100:.0f}c + fee {fee*100:.1f}c'
    p = g['p_home_mkt'] if g['home'] == team else 1 - g['p_home_mkt']; return 1 / (p * 1.045), f'ESTIMATED fair {p:.3f} +4.5% hold'
LADDERS = {
    'NF-SEA (no-fault exact, SEA path)': [(15, 'GB'), (15, 'SEA'), (15, 'DET'), (16, 'GB'), (16, 'SEA'), (17, 'GB'), (17, 'SEA'), (18, 'GB'), (18, 'SEA')],
    'NF-SEA lite (no DET leg)': [(15, 'GB'), (15, 'SEA'), (16, 'GB'), (16, 'SEA'), (17, 'GB'), (17, 'SEA'), (18, 'GB'), (18, 'SEA')],
    'NF-LAR (no-fault exact, LAR path)': [(15, 'GB'), (15, 'LAR'), (16, 'GB'), (16, 'LAR'), (17, 'GB'), (17, 'LAR'), (18, 'GB'), (18, 'LAR')],
    'NF-SEA lite from W16': [(16, 'GB'), (16, 'SEA'), (17, 'GB'), (17, 'SEA'), (18, 'GB'), (18, 'SEA')],
    'NF-LAR from W16': [(16, 'GB'), (16, 'LAR'), (17, 'GB'), (17, 'LAR'), (18, 'GB'), (18, 'LAR')],
    'W18 legacy pair GB+SEA': [(18, 'GB'), (18, 'SEA')],
    'KILL-SEA4 (no GB legs)': [(15, 'SEA'), (16, 'SEA'), (17, 'SEA'), (18, 'SEA')],
    'KILL-SEA4+DET (no GB legs)': [(15, 'SEA'), (15, 'DET'), (16, 'SEA'), (17, 'SEA'), (18, 'SEA')],
    'KILL-LAR4 (no GB legs)': [(15, 'LAR'), (16, 'LAR'), (17, 'LAR'), (18, 'LAR')]}
TARGET_STAKE, TARGET_PROTECT = EXP['stake_total'], round(EXP['stake_total'] + EXP['ev_return_given_gb_in'], 2)
out = dict(P_S_model=P_S, targets=dict(recover_stake=TARGET_STAKE, stake_plus_ev_given_in=TARGET_PROTECT), ladders={})
for name, legs in LADDERS.items():
    hit = np.ones(len(S), bool); px = []
    for w, t in legs:
        hit &= won(w, t); d, src = leg_price(w, t); px.append(dict(week=w, team=t, game=f"W{w} {find(w, t)['away']}@{find(w, t)['home']}", dec=round(d, 3), src=src))
    dec = float(np.prod([x['dec'] for x in px])); ph = float(hit.mean())
    by_s = {k: dict(p_hit_given=round(float(hit[v].mean()), 4) if v.any() else None, p_joint=round(float((hit & v).mean()), 5)) for k, v in SC.items()}
    weekly = {w: round(float(np.prod([x['dec'] for x in px if x['week'] == w])), 3) for w in (15, 16, 17, 18) if any(x['week'] == w for x in px)}
    st1 = TARGET_STAKE / dec; st2 = TARGET_PROTECT / dec
    out['ladders'][name] = dict(legs=px, weekly_dec=weekly, total_dec=round(dec, 1), p_hit_model=round(ph, 5), fair_dec_model=round(1 / ph, 1) if ph else None,
                                ev_per_dollar_model=round(ph * dec - 1, 3), by_scenario=by_s, coverage_of_S2=by_s['S2_nofault_miss']['p_hit_given'],
                                stake_to_recover_stake=round(st1, 2), stake_to_protect=round(st2, 2))
# option (a): Kalshi GB playoffs NO
gp = KP.get('KXNFLPLAYOFF-27-GB'); yb = float(gp['yes_bid_dollars']); no_ask = 1 - yb; fee = 0.07 * no_ask * (1 - no_ask); cost = no_ask + fee; prof = 1 - cost
n1 = TARGET_STAKE / prof
out['kalshi_no'] = dict(no_ask=round(no_ask, 3), fee=round(fee, 4), cost_per_contract=round(cost, 4), profit_per_contract=round(prof, 4),
                        contracts_to_recover_stake=round(n1), capital_to_recover_stake=round(n1 * cost, 2), implied_p_miss=round(no_ask, 3), model_p_miss=round(1 - P_S['S1_gb_in'], 4),
                        beo_yes='+325 (12/15 18:01Z capture; NO side not captured)')
json.dump(out, open(os.path.join(M6, 'hedge-options.json'), 'w'), indent=1)
print(json.dumps(dict(P_S=P_S, targets=out['targets'], kalshi_no=out['kalshi_no'])))
for n_, L in out['ladders'].items():
    print(f"{n_[:34]:34} dec {L['total_dec']:>7} fair {L['fair_dec_model']} ev/$ {L['ev_per_dollar_model']:+.3f} P(hit) {L['p_hit_model']:.4f} cov(S2) {L['coverage_of_S2']} "
          f"hit|S1 {L['by_scenario']['S1_gb_in']['p_hit_given']} hit|S3 {L['by_scenario']['S3_loses_and_misses']['p_hit_given']} stake->${TARGET_STAKE}: {L['stake_to_recover_stake']} ->${TARGET_PROTECT}: {L['stake_to_protect']} wk {L['weekly_dec']}")
for x in out['ladders']['NF-SEA (no-fault exact, SEA path)']['legs'] + out['ladders']['NF-LAR (no-fault exact, LAR path)']['legs'][1::2]: print('LEG', x['game'], x['team'], x['dec'], x['src'])
