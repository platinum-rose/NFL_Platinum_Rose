# W15 7e / 8a (Claude). No Bookmaker or BetOnline scorer boards on Friday except NE@KC (BKR), so prices are DK Predictions reference numbers: reprice at BKR/BEO before placing.
_DK = collections.defaultdict(dict)
for _f in glob.glob(str(ROOT / f'data/generated/props/draftkings-predictions-live-{D}-*.json')):
    for _r in (json.load(open(_f, encoding='utf-8')).get('rows') or []):
        if _r.get('market') in ('atd_1_plus', 'first_td') and _r.get('side', 'Yes') == 'Yes' and _r.get('odds') is not None: _DK[_r['market']][_r['player']] = (_r['odds'], _r.get('team'))
_OUT = {'Bucky Irving', 'Quinshon Judkins'} | set(OUTP)   # W15 OUT per scratch/w15-qb-confirmations-1218.md + roster vet
RB1 = {}
for _pl, (_o, _tm) in _DK['atd_1_plus'].items():
    if _pl in _OUT or (RM.get(_pl) or {}).get('position') != 'RB': continue
    _tm = ALIAS.get((RM.get(_pl) or {}).get('team') or _tm, _tm)
    if _tm and (_tm not in RB1 or _o < RB1[_tm][1]): RB1[_tm] = (_pl, _o)
_E7 = [('CHI@BUF', 'James Cook', -223, 'BUF lead back, BUF -3 (Sat night)'), ('MIA@GB', 'Josh Jacobs', -163, 'GB lead back, GB -14'),
       ('IND@TEN', 'Jonathan Taylor', -178, 'IND lead back; synthesis Taylor carries Over 16.5 lean'), ('ATL@WAS', 'Jacory Croskey-Merritt', -127, 'WAS lead back, WAS -5 (the W11 RB1 miss)'),
       ('NO@TB', 'Sean Tucker', -108, 'TB lead back with Bucky Irving OUT, TB -6.5'), ('DEN@LV', 'Jonah Coleman', -138, 'DEN lead back, DEN -7'),
       ('NE@KC', 'Kenneth Walker III', -226, 'KC lead back, KC -11; 38 km/h wind favours the run game (BKR row)')]
legs = [dict(game=g_, mkt=f'{pl_} anytime TD', book=('BKR' if g_ == 'NE@KC' else 'DKP ref'), price=o_, tier='TD market', why=w_ + '.', p=imp(o_) * 0.95) for g_, pl_, o_, w_ in _E7]
ticket('7e Anytime TD 7-Leg (promo)', 'DKP ref / reprice at BEO', 10, legs, 'Kept every week by request; one lead back per game on favoured or close teams. DK Predictions reference prices (Fri 5:48 PM PT) except Walker (BKR 6:09 PM). R12-1: counts as one of the max two 7+ leg cash tickets at $10.', promo=True)
ATD7 = {l['mkt'].replace(' anytime TD', '') for l in legs}
_F8 = [('MIA@GB', 'Josh Jacobs', 355), ('NE@KC', 'Kenneth Walker III', 324), ('CHI@BUF', 'James Cook', 400)]
fl = [dict(game=g_, mkt=f'{pl_} first TD', book='DKP ref', price=o_, tier='TD market', why=f'Lead back on one of the three biggest favourites with a short scorer price (DK Predictions first-TD {o_:+d}).', p=imp(o_) * 0.95) for g_, pl_, o_ in _F8]
ticket('8a First TD 3-Leg (promo)', 'DKP ref / reprice at BKR Sunday', 10, fl, 'Always included by request. Promo only (first TD). DK Predictions reference prices; Bookmaker posts first-TD boards game day.', promo=True)
