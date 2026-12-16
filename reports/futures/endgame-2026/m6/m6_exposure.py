"""M6 step 1: GB exposure table from the futures ledger, cross-checked vs positions-reconciled.json, legacy open spots and
placed wagers. Read-only. Run from repo root. Out: m6/gb-exposure.json (+ printed summary)."""
import os, json, collections
R = os.getcwd(); H = os.path.join(R, 'reports/futures/endgame-2026')
L = json.load(open(os.path.join(R, 'data/futures-imports/andy-portfolio-ledger-2026.json')))
REC = json.load(open(os.path.join(H, 'positions-reconciled.json')))['positions']
BEO = json.load(open(os.path.join(R, 'data/futures-imports/betonline-2026-12-15.json')))
px = {(x['market_type'], x['team']): x['odds'] for x in BEO}
imp = lambda o: 100 / (o + 100) if o > 0 else -o / (-o + 100)
AFC = {t: imp(o) for (m, t), o in px.items() if m == 'conference_afc'}; za = sum(AFC.values()); AFC = {t: v / za for t, v in AFC.items()}
NFC = {t: imp(o) for (m, t), o in px.items() if m == 'conference_nfc'}; zn = sum(NFC.values()); NFC = {t: v / zn for t, v in NFC.items()}
SB = {t: imp(o) for (m, t), o in px.items() if m == 'superbowl'}; zs = sum(SB.values()); SB = {t: v / zs for t, v in SB.items()}
p_in = imp(px[('playoffs', 'Green Bay Packers')])  # BEO YES +325 (vig not removed: no NO side captured)
rows = []
for p in L['positions']:
    if 'Green Bay' not in str(p.get('selection')): continue
    tk = p.get('tickets') or [dict(stake_usd=p.get('stake_usd'), price=p.get('price'), to_win_usd=p.get('to_win_usd'), ticket=p.get('ticket_number'))]
    for k, t in enumerate(tk):
        tick = t.get('ticket') or p.get('ticket_number') or f"{p['id']}#{k}"
        rec = [r for r in REC if r.get('group') == p['id'] and abs(float(r['stake']) - float(t['stake_usd'])) < 0.01]
        fund = t.get('funding') or (rec[0]['funding'] if rec else 'unknown'); exempt = bool(t.get('bankroll_exempt') or (rec and rec[0].get('bankroll_exempt')))
        sel = p['selection']; opp = sel.split(' vs ')[1] if ' vs ' in sel else None
        if p['market'] == 'superbowl': pw = SB['Green Bay Packers']
        elif p['market'] == 'playoffs': pw = p_in
        else: pw = NFC['Green Bay Packers'] * AFC.get(opp, 0)
        ret = float(t['stake_usd']) + float(t['to_win_usd'])
        rows.append(dict(id=p['id'], ticket=tick, market=p['market'], selection=sel, stake=float(t['stake_usd']), price=t['price'], to_win=float(t['to_win_usd']),
                         funding=fund, bankroll_exempt=exempt, reconciled=bool(rec), p_win_mkt=round(pw, 5), ev_return_mkt=round(pw * ret, 2),
                         dies_if_gb_in_but_loses_early=p['market'] != 'playoffs'))
tot = lambda f, key='stake': round(sum(r[key] for r in rows if f(r)), 2)
summ = dict(n_rows=len(rows), stake_total=tot(lambda r: True), stake_cash=tot(lambda r: not r['bankroll_exempt']), stake_promo=tot(lambda r: r['bankroll_exempt']),
            face_to_win_total=tot(lambda r: True, 'to_win'), face_return_total=round(sum(r['stake'] + r['to_win'] for r in rows), 2),
            ev_return_mkt=round(sum(r['ev_return_mkt'] for r in rows), 2), p_gb_in_beo_yes=round(p_in, 4),
            ev_return_given_gb_in=round(sum(r['ev_return_mkt'] for r in rows) / p_in, 2),
            by_market={m: dict(n=sum(1 for r in rows if r['market'] == m), stake=tot(lambda r, m=m: r['market'] == m), to_win=tot(lambda r, m=m: r['market'] == m, 'to_win')) for m in sorted({r['market'] for r in rows})},
            unreconciled=[r['ticket'] for r in rows if not r['reconciled']], reconciled_gb_rows=sum(1 for r in REC if 'Green Bay' in r['selection']))
# GB-dependent legs elsewhere
UPW = json.load(open(os.path.join(R, 'data/official-picks/user-placed-wagers-2026.json'))); UPW = UPW if isinstance(UPW, list) else UPW.get('wagers', UPW.get('bets', []))
live = [w.get('id') for w in UPW if str(w.get('status', '')).upper() in ('PENDING', 'OPEN', 'LIVE') and any(s in json.dumps(w.get('legs', '')) for s in ('Green Bay', 'Packers', 'GB @', '@ GB'))]
LG = json.load(open(os.path.join(R, 'data/official-picks/legacy-open-spot-parlays.json')))
spots = [dict(ticket=t['ticket_number'], open=t['open_spots'], locked_value=t['locked_value_usd'], mult=t['locked_multiplier'], fills=len(t['fills'])) for t in LG['tickets']]
other = [dict(id=p['id'], sel=p['selection'], stake=p.get('stake_usd', p.get('current_stake_usd')), book=p['book']) for p in L['positions']
         if 'Green Bay' not in p['selection'] and any(s in p['selection'] for s in ('Seattle', 'Los Angeles Rams', 'Detroit', 'Chicago', 'Minnesota'))]
out = dict(as_of='2026-12-15', prices='BEO futures capture 2026-12-15 18:01Z (normalized SB/conf; GB playoffs YES +325 raw)', summary=summ, rows=rows,
           gb_legs_in_placed_wagers_pending=live, legacy_open_spots=spots, nfc_rival_positions_that_gain_if_gb_out=other)
json.dump(out, open(os.path.join(H, 'm6/gb-exposure.json'), 'w'), indent=1)
print(json.dumps(summ)); print('pending GB legs in placed wagers:', live); print('open spots:', spots)
for o in other: print('rival pos', o)
