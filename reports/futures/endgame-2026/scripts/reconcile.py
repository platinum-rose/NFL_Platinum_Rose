#!/usr/bin/env python3
"""Milestone 1: reconcile all open futures positions into positions-reconciled.json (read-only on sources)."""
import json, datetime, collections, os
R='reports/futures/endgame-2026'
L=json.load(open('data/futures-imports/andy-portfolio-ledger-2026.json'))
LEG=json.load(open('data/official-picks/legacy-open-spot-parlays.json'))
K=json.load(open('data/futures-imports/kalshi/kxnflmatchup-27sb-2026-12-03-0800.json'))
W=json.load(open('data/official-picks/user-placed-wagers-2026.json'))
AB={'Buffalo Bills':'BUF','Green Bay Packers':'GB','Seattle Seahawks':'SEA','Detroit Lions':'DET','Philadelphia Eagles':'PHI',
 'Baltimore Ravens':'BAL','Kansas City Chiefs':'KC','Cincinnati Bengals':'CIN','Pittsburgh Steelers':'PIT','Denver Broncos':'DEN',
 'Chicago Bears':'CHI','San Francisco 49ers':'SF','Los Angeles Rams':'LAR','Jacksonville Jaguars':'JAC'}
km={m['ticker'].split('-')[-1]:m for m in K['markets']}
def kal(a,b):
    for s in (a+b,b+a):
        if s in km: m=km[s]; return m['ticker'],m['yes_bid_dollars'],m['yes_ask_dollars']
    return None,None,None
PROMO={'promo_cash_free_money','free_money','promo_free_bet_winnings'}
rows=[]
for p in L['positions']:
    for t in (p.get('tickets') or [p]):
        fund=t.get('funding') or t.get('funding_source') or p.get('funding_source') or 'cash/unspecified'
        r=dict(id=p['id'] if not p.get('tickets') else f"{p['id']}#{t['ticket_number']}",group=p['id'],venue='BEO',
               market=p['market'],selection=p['selection'],ticket=str(t.get('ticket_number')),stake=t.get('stake_usd'),
               price=t.get('price'),to_win=t.get('to_win_usd'),status=p['status'],funding=fund,
               bankroll_exempt=bool(p.get('bankroll_exempt')) or fund in PROMO,source='ledger')
        if p['market']=='superbowl_matchup':
            a,b=[AB.get(s.strip()) for s in p['selection'].split(' vs ')]
            r['teams']=[a,b]; r['kalshi_ticker'],r['kalshi_bid'],r['kalshi_ask']=kal(a,b)
        rows.append(r)
# BEO ticket confirmed by Andy's 12-03 pending paste but missing from the ledger
rows.append(dict(id='packers_sb#996867475',group='packers_sb',venue='BEO',market='superbowl',selection='Green Bay Packers',ticket='996867475',
    stake=10.0,price=2800,to_win=280.0,status='open',funding='cash',bankroll_exempt=False,accepted='2026-09-17',
    source='Andy BEO pending paste 2026-12-03; confirmed live cash ticket by Andy 22:13 (NOT yet in ledger)'))
tk,bid,ask=kal('BUF','CHI')
rows+= [dict(id='kalshi_det_sb',venue='KALSHI',market='superbowl',selection='Detroit Lions (Yes)',ticket='KXSB-27-DET',stake=40.00,mark='4c',mark_value=37.48,unrealized=-2.52,mark_source='Andy Kalshi screen 2026-12-03 21:34',
            price='4.27c x937',to_win=round(937-40.00,2),status='open',funding='cash',bankroll_exempt=False,source='Andy Kalshi screen 2026-12-03 (confirmed)'),
        dict(id='kalshi_buf_chi_matchup',venue='KALSHI',market='superbowl_matchup',selection='Buffalo vs Chicago (Yes)',ticket=tk,stake=30.18,
            price='5.33c x566',to_win=round(566-30.18,2),status='open',funding='cash',bankroll_exempt=False,teams=['BUF','CHI'],kalshi_ticker=tk,
            kalshi_bid=bid,kalshi_ask=ask,mark='7c',mark_value=39.62,unrealized=9.44,mark_source='Andy Kalshi screen 2026-12-03 21:34',source='Andy Kalshi screen 2026-12-03 (confirmed)')]
for x in LEG['tickets']:
    rows.append(dict(id=f"bkr_legacy_{x['ticket_number']}",venue='BKR',market='open_spot_parlay_legacy',selection=f"{x['total_legs']}-leg, {x['open_spots']} open (locked x{x['locked_multiplier']})",
        ticket=x['ticket_number'],stake=x['stake_usd'],price=f"locked x{x['locked_multiplier']}",to_win=x['book_displayed_returns_usd'],
        status='open_spots_available',open_spots=x['open_spots'],locked_value=x['locked_value_usd'],funding='legacy NCAA',bankroll_exempt=True,source='legacy-open-spot-parlays.json (BKR paste 11-15 + 11-29 fill)'))
t=[w for w in W if str(w.get('ticket_number'))=='742743614'][-1]
pend=sum(1 for l in t['legs'] if l.get('result')=='PENDING'); won=sum(1 for l in t['legs'] if l.get('result')=='WON')
rows.append(dict(id='bkr_2026_742743614',venue='BKR',market='open_spot_parlay_2026',selection=f"{len(t['legs'])}-leg W13 card ticket: {won} won, {pend} pending, 2 open",
    ticket='742743614',stake=t['stake_usd'],price=t['odds_american'],to_win=t['potential_payout_usd'],status='legs_pending_thru_MNF',open_spots=2,
    funding='cash',bankroll_exempt=False,source='user-placed-wagers-2026.json (Team 2; read-only)'))
fund=[dict(id=f['id'],amount=f['amount_usd'],status=f['status']) for f in L['available_futures_funding'] if f['status']!='deployed']
fund.append(dict(id='kalshi_bonus_credit',amount=25.01,status='available',expires='2026-12-14T18:30-08:00'))
out=dict(generated=datetime.datetime.now().isoformat(timespec='minutes'),as_of_note='Ledger as_of 2026-10-22 / last_updated 2026-11-19 (STALE). Not written back to master ledger.',
         positions=rows,unused_funding=fund)
json.dump(out,open(f'{R}/positions-reconciled.json','w'),indent=1)
# summaries
c=collections.Counter(r['venue'] for r in rows)
cash=sum(r['stake'] for r in rows if not r['bankroll_exempt']); ex=sum(r['stake'] for r in rows if r['bankroll_exempt'])
print('rows',len(rows),dict(c),'cash_outlay',round(cash,2),'exempt_outlay',round(ex,2))
tix=collections.Counter(r['ticket'] for r in rows if r['venue']=='BEO')
print('shared BEO tickets',{k:v for k,v in tix.items() if v>1})
pairs=collections.Counter(tuple(sorted(r['teams'])) for r in rows if r.get('teams'))
print('pair counts>1',{'-'.join(k):v for k,v in pairs.items() if v>1})
print('missing kalshi map',[r['id'] for r in rows if r.get('teams') and not r.get('kalshi_ticker')])
