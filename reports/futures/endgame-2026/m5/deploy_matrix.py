"""Futures deploy (promo cash) analysis, 2026-12-10.
Usage (repo root): python3 reports/futures/endgame-2026/m5/deploy_matrix.py
Fair = Kalshi mids 12/10 (NFC/AFC champ, SB winner), normalized. Exacta fair = P(NFC)*P(AFC) (independent conferences);
P(NFC team wins | pair) from s = P(SB)/P(conf) ratios. Model column = m4/bracket-sim.json (M2 sims 12/8 + bracket).
BEO prices = data/futures-imports/betonline-2026-12-08.json + beo-sb-exacta-2026-12-08.json (no games since MNF 12/7).
Portfolio = ledger SB-winner + SB-matchup tickets (php.Portfolio, promo stakes counted). Excludes BUF O10.5, GB make-playoffs,
open-spot parlays."""
import os, sys, json
R = os.getcwd(); H = os.path.join(R, 'reports/futures/endgame-2026')
sys.path.insert(0, os.path.join(R, 'scripts/futures'))
import playoff_hedge_planner as php

CODE = {'JAC': 'JAX', 'LA': 'LAR'}
def kal(e): return json.load(open(f'{H}/m5/raw/kalshi-{e}-20261210.json'))['markets']
def mids(e):
    d = {}
    for m in kal(e):
        b, a = float(m['yes_bid_dollars']), float(m['yes_ask_dollars'])
        if b == 0 and a >= 0.99: continue
        d[CODE.get(m['ticker'].split('-')[-1], m['ticker'].split('-')[-1])] = (b + a) / 2
    s = sum(d.values()); return {k: v / s for k, v in d.items()}, {k: v for k, v in d.items()}
PN, rawN = mids('KXNFLNFCCHAMP-27'); PA, rawA = mids('KXNFLAFCCHAMP-27'); PS, rawS = mids('KXSB-27')
def s(t, conf): return PS.get(t, 0.001) / max(conf.get(t, 0.001), 1e-6)
def pwin_n(n, a):
    x, y = s(n, PN), s(a, PA); return x / (x + y)

pf = php.Portfolio()
B = json.load(open(os.path.join(H, 'm4/bracket-sim.json')))
MP = {d['pair']: d['p'] for d in B['all_pairs']}
MN, MA = B['nfc_champ'], B['afc_champ']

def dec(am): return 1 + am / 100 if am > 0 else 1 + 100 / -am
def net(extra, a, n, w):
    v = pf.net(a, n, w)
    for t in extra:
        pay = t['stake'] * dec(t['am'])
        hit = (t['k'] == 'sb' and t['t'] == w) or (t['k'] == 'conf' and t['t'] in (a, n)) or \
              (t['k'] == 'ex' and t['n'] == n and t['a'] == a)
        v += (pay if hit else 0) - t['stake']
    return v
def evaluate(extra=()):
    ev = pp = full = 0.0; rows = []
    floor = -(pf.total_stake + sum(t['stake'] for t in extra))
    for n, pn in PN.items():
        for a, pa in PA.items():
            p = pn * pa; q = pwin_n(n, a)
            vn, va = net(extra, a, n, n), net(extra, a, n, a)
            ev += p * (q * vn + (1 - q) * va)
            pp += p * (q * (vn > 0) + (1 - q) * (va > 0))
            full += p * (q * (vn <= floor + 0.01) + (1 - q) * (va <= floor + 0.01))
            rows.append(dict(pair=f'{n}-{a}', p=round(p, 4), q_nfc=round(q, 3), net_nfc_wins=round(vn, 2), net_afc_wins=round(va, 2)))
    rows.sort(key=lambda r: -r['p'])
    return dict(stake=round(-floor, 2), ev=round(ev, 2), p_profit=round(pp, 4), p_full_loss=round(full, 4), pairs=rows)

# ---- BEO offers vs fair
bol = json.load(open(os.path.join(R, 'data/futures-imports/betonline-2026-12-08.json')))
ex = json.load(open(os.path.join(R, 'data/futures-imports/beo-sb-exacta-2026-12-08.json')))
offers = []
for r in bol:
    mt = r['market_type']
    if mt in ('superbowl', 'conference_nfc', 'conference_afc') and ' vs ' not in r['team']:
        t = php.FULL.get(r['team']); am = r['odds']
        if not t: continue
        if mt == 'superbowl': p, mp = PS.get(t, 0), B['sb_winner'].get(t, 0); k = 'sb'
        else: c = PN if mt == 'conference_nfc' else PA; p = c.get(t, 0); mp = (MN if mt == 'conference_nfc' else MA).get(t, 0); k = 'conf'
        offers.append(dict(k=k, t=t, label=f'{t} {"SB" if k=="sb" else mt[-3:].upper()}', am=am, p=p, mp=mp))
for r in ex:
    n, a, am = r['nfc'], r['afc'], r['american']
    offers.append(dict(k='ex', n=n, a=a, label=f'{n}-{a} exacta', am=am, p=PN.get(n, 0) * PA.get(a, 0), mp=MP.get(f'{n}-{a}', 0)))
# BEO de-vig within market (overround normalized)
for grp in ('sb', 'confN', 'confA', 'ex'):
    sel = [o for o in offers if (o['k'] == grp) or (grp == 'confN' and o['k'] == 'conf' and o['t'] in PN) or (grp == 'confA' and o['k'] == 'conf' and o['t'] in PA)]
    tot = sum(1 / dec(o['am']) for o in sel)
    for o in sel: o['beo_devig'] = (1 / dec(o['am'])) / tot; o['beo_overround'] = round(tot, 3)
for o in offers:
    o['ev_mkt'] = round(o['p'] * dec(o['am']) - 1, 3); o['ev_model'] = round(o['mp'] * dec(o['am']) - 1, 3)
    o['fair_am'] = round((1 / o['p'] - 1) * 100) if o['p'] > 0 else None

base = evaluate()
OPTS = {
 'A_gapfill_SF': [dict(k='ex', n='SF', a='KC', am=1000, stake=26.59), dict(k='ex', n='SF', a='JAX', am=1400, stake=20.00)],
 'B_SF_NFC': [dict(k='conf', t='SF', am=165, stake=46.59)],
 'C_value_split': [],  # filled below from top market-EV offers
 'D_SF_KC_only': [dict(k='ex', n='SF', a='KC', am=1000, stake=46.59)],
 'E_SF_NFC_plus_SFPIT': [dict(k='conf', t='SF', am=165, stake=36.59), dict(k='ex', n='SF', a='PIT', am=8900, stake=10.00)],
}
import math
POW, SIG = json.load(open(os.path.join(H, 'm2/game-probs.json')))['meta']['power'], json.load(open(os.path.join(H, 'm2/game-probs.json')))['meta']['sigma']
def model_ev(extra):
    ev = 0.0
    for d in B['all_pairs']:
        n, a = d['pair'].split('-'); q = 0.5 * (1 + math.erf((POW[n] - POW[a]) / SIG / math.sqrt(2)))
        ev += d['p'] * (q * net(extra, a, n, n) + (1 - q) * net(extra, a, n, a))
    return round(ev / sum(d['p'] for d in B['all_pairs']), 2)
top = sorted([o for o in offers if o['p'] > 0.01], key=lambda o: -o['ev_mkt'])
res = dict(as_of='2026-12-10', fair_source='Kalshi mids 2026-12-10', kalshi_overround=dict(nfc=round(sum(rawN.values()), 3), afc=round(sum(rawA.values()), 3), sb=round(sum(rawS.values()), 3)),
           P_nfc=dict(sorted({k: round(v, 4) for k, v in PN.items()}.items(), key=lambda z: -z[1])),
           P_afc=dict(sorted({k: round(v, 4) for k, v in PA.items()}.items(), key=lambda z: -z[1])),
           P_sb=dict(sorted({k: round(v, 4) for k, v in PS.items()}.items(), key=lambda z: -z[1])),
           base=dict({k: v for k, v in base.items() if k != 'pairs'}, model_ev=model_ev([])), base_pairs=base['pairs'][:30],
           offers_by_ev=top[:25], options={})
for name, ex_ in OPTS.items():
    if not ex_: continue
    e = evaluate(ex_); res['options'][name] = dict(tickets=ex_, model_ev=model_ev(ex_), **{k: v for k, v in e.items() if k != 'pairs'}, pairs=e['pairs'][:14])
json.dump(res, open(os.path.join(H, 'm5/deploy-2026-12-10.json'), 'w'), indent=1)
print('Kalshi overround', res['kalshi_overround'])
print('NFC', list(res['P_nfc'].items())[:9]); print('AFC', list(res['P_afc'].items())[:7])
print('BASE', res['base'])
for lab in ('SF-KC exacta','SF-JAX exacta','SF-CIN exacta','SF-PIT exacta','SF NFC','BUF AFC','KC AFC'):
    o=[x for x in offers if x['label'].strip()==lab][0]; print(f"  {lab:14} +{o['am']} fair +{o['fair_am']} p={o['p']:.3f} model={o['mp']:.3f} evM={o['ev_mkt']:+.3f} evModel={o['ev_model']:+.3f}")
print('pair | p | net NFC wins | net AFC wins')
for r in base['pairs'][:0]: print(f" {r['pair']:8} {r['p']:.3f} q={r['q_nfc']:.2f} {r['net_nfc_wins']:9.2f} {r['net_afc_wins']:9.2f}")
print('TOP OFFERS (ev_mkt, ev_model)')
for o in top[:16]: print(f" {o['label']:18} +{o['am']:<6} fair {o['fair_am']} p={o['p']:.3f} model={o['mp']:.3f} beo_devig={o['beo_devig']:.3f} evM={o['ev_mkt']:+.3f} evModel={o['ev_model']:+.3f}")
KEY = ['SF-BUF','SF-KC','CHI-BUF','SF-JAX','SF-CIN','SF-DEN','CHI-KC','CHI-JAX','MIN-BUF','CHI-CIN','CHI-DEN','DET-BUF','SEA-BUF','SF-PIT']
print('MATRIX (NFC wins / AFC wins) base | ' + ' | '.join(res['options']))
for kp in KEY:
    n, a = kp.split('-'); cells = [f"{net([], a, n, n):7.0f}/{net([], a, n, a):6.0f}"] + [f"{net(v['tickets'], a, n, n):7.0f}/{net(v['tickets'], a, n, a):6.0f}" for v in res['options'].values()]
    print(f" {kp:8} p={PN[n]*PA[a]:.3f} " + ' | '.join(cells))
for k, v in res['options'].items(): print('OPT', k, {x: v[x] for x in ('stake', 'ev', 'model_ev', 'p_profit', 'p_full_loss')})
