#!/usr/bin/env python3
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
STG = os.path.join(ROOT, 'data', 'shadow-harness', 'antigravity-staging')

def update_kq():
    p_kq = os.path.join(STG, 'youtube-kq21OfxY1Mk.json')
    with open(p_kq, encoding='utf-8') as f:
        kq = json.load(f)

    unit_map = {
        874: (2, True),
        903: (2, True),
        954: (1, False),
        986: (1, False),
        1058: (1, False),
        1096: (2, True),
        1137: (1, False),
        1232: (2, False),
        1258: (2, False),
        1285: (2, False),
        1318: (2, False),
        1341: (2, False),
        1377: (1, False),
        1426: (2, False),
        1436: (2, False),
        1438: (2, False),
        1491: (1, False),
        1567: (2, True),
        1569: (2, True),
    }

    for p in kq.get('extracted_picks', []):
        p['price'] = None
        ts = p.get('source_timestamp')
        if ts in unit_map:
            u, bb = unit_map[ts]
            p['units'] = u
            if bb:
                p['best_bet'] = True

    kq['leans'] = [
        {'episode': 'youtube-kq21OfxY1Mk', 'source_timestamp': 903, 'speaker': 'Ross Tucker', 'game': 'JAX@BAL', 'team': 'BAL', 'market': 'spread', 'side': 'BAL', 'line': 9.5, 'price': None, 'rationale': 'Lean on Ravens +9.5'},
        {'episode': 'youtube-kq21OfxY1Mk', 'source_timestamp': 940, 'speaker': 'Steve Fezzik', 'game': 'CIN@ATL', 'team': 'ATL', 'market': 'spread', 'side': 'ATL', 'line': 3.0, 'price': None, 'rationale': 'Lean on Falcons'},
        {'episode': 'youtube-kq21OfxY1Mk', 'source_timestamp': 995, 'speaker': 'Ross Tucker', 'game': 'NYJ@KC', 'team': 'NYJ', 'market': 'spread', 'side': 'NYJ', 'line': 9.5, 'price': None, 'rationale': 'Lean on Jets +9.5 and Over 46.5'},
        {'episode': 'youtube-kq21OfxY1Mk', 'source_timestamp': 1150, 'speaker': 'Ross Tucker', 'game': 'NYG@PHI', 'team': 'PHI', 'market': 'spread', 'side': 'PHI', 'line': 3.5, 'price': None, 'rationale': 'Lean on Eagles +3.5'},
        {'episode': 'youtube-kq21OfxY1Mk', 'source_timestamp': 1173, 'speaker': 'Steve Fezzik', 'game': 'DAL@IND', 'team': None, 'market': 'total', 'side': 'OVER', 'line': 51.5, 'price': None, 'rationale': 'Lean on Over 51.5'},
        {'episode': 'youtube-kq21OfxY1Mk', 'source_timestamp': 1185, 'speaker': 'Ross Tucker', 'game': 'DAL@IND', 'team': 'DAL', 'market': 'spread', 'side': 'DAL', 'line': -6.0, 'price': None, 'rationale': 'Lean on Cowboys -6'},
        {'episode': 'youtube-kq21OfxY1Mk', 'source_timestamp': 1268, 'speaker': 'Steve Fezzik', 'game': 'LAR@WAS', 'team': 'WAS', 'market': 'spread', 'side': 'WAS', 'line': 5.5, 'price': None, 'rationale': 'Lean on Washington +5.5'},
        {'episode': 'youtube-kq21OfxY1Mk', 'source_timestamp': 1366, 'speaker': 'Steve Fezzik', 'game': 'LV@SF', 'team': None, 'market': 'total', 'side': 'OVER', 'line': 51.5, 'price': None, 'rationale': 'Strong lean on Over 51.5'},
        {'episode': 'youtube-kq21OfxY1Mk', 'source_timestamp': 1405, 'speaker': 'Steve Fezzik + Ross Tucker', 'game': 'HOU@LAC', 'team': 'HOU', 'market': 'spread', 'side': 'HOU', 'line': -4.5, 'price': None, 'rationale': 'Lean on Texans -4.5'},
        {'episode': 'youtube-kq21OfxY1Mk', 'source_timestamp': 1480, 'speaker': 'Steve Fezzik', 'game': 'ARI@SEA', 'team': 'ARI', 'market': 'spread', 'side': 'ARI', 'line': 10.5, 'price': None, 'rationale': 'Lean on Cardinals'},
        {'episode': 'youtube-kq21OfxY1Mk', 'source_timestamp': 1534, 'speaker': 'Ross Tucker', 'game': 'TB@CHI', 'team': 'TB', 'market': 'spread', 'side': 'TB', 'line': 6.0, 'price': None, 'rationale': 'Slight lean on Bucs +6'},
        {'episode': 'youtube-kq21OfxY1Mk', 'source_timestamp': 1553, 'speaker': 'Steve Fezzik', 'game': 'BUF@MIN', 'team': None, 'market': 'total', 'side': 'UNDER', 'line': 45.5, 'price': None, 'rationale': 'Lean on Under 45.5'},
    ]

    with open(p_kq, 'w', encoding='utf-8') as f:
        json.dump(kq, f, indent=2, ensure_ascii=False)
    print('Updated kq21OfxY1Mk')

def update_wb():
    p_wb = os.path.join(STG, 'youtube-WbYwN5iWNGY.json')
    with open(p_wb, encoding='utf-8') as f:
        wb = json.load(f)

    for q in wb.get('quote_timestamps', []):
        if q.get('timestamp') == 1901:
            q['quote'] = "the New York Jets are going to be a Chad's choice"

    wb_leans = [
        {'episode': 'youtube-WbYwN5iWNGY', 'source_timestamp': 580, 'speaker': 'Sharp or Square (Simon Hunter; turn not named from captions)', 'game': 'JAX@BAL', 'team': 'JAX', 'market': 'spread', 'side': 'JAX', 'line': -9.5, 'price': None, 'rationale': 'Lean on Jaguars -9.5 ("not going to take a big position... probably being on the Jaguars")'},
        {'episode': 'youtube-WbYwN5iWNGY', 'source_timestamp': 1340, 'speaker': 'Sharp or Square (Simon Hunter; turn not named from captions)', 'game': 'NYG@PHI', 'team': 'PHI', 'market': 'spread', 'side': 'PHI', 'line': None, 'price': None, 'rationale': 'Lean on PHI 1H then NYG 2H (in-game approach)'},
        {'episode': 'youtube-WbYwN5iWNGY', 'source_timestamp': 1879, 'speaker': 'Sharp or Square (Chad Millman; turn not named from captions)', 'game': 'DET@MIA', 'team': 'MIA', 'market': 'spread', 'side': 'MIA', 'line': 7.5, 'price': None, 'rationale': 'Lean on Dolphins, waiting for +7.5'},
        {'episode': 'youtube-WbYwN5iWNGY', 'source_timestamp': 3345, 'speaker': 'Chad Millman + Simon Hunter', 'game': 'GB@NE', 'team': 'NE', 'market': 'spread', 'side': 'NE', 'line': -2.5, 'price': None, 'rationale': 'Lean on Patriots -2.5 ("inclined"; "pro spot")'},
        {'episode': 'youtube-WbYwN5iWNGY', 'source_timestamp': 4020, 'speaker': 'Sharp or Square (Simon Hunter; turn not named from captions)', 'game': 'BUF@MIN', 'team': 'MIN', 'market': 'spread', 'side': 'MIN', 'line': 3.5, 'price': None, 'rationale': 'Lean on Vikings +3.5 ("gravitating towards plus three and a half"; both "stuck")'},
    ]

    new_wb_picks = []
    for p in wb.get('extracted_picks', []):
        p['price'] = None
        ts = p.get('source_timestamp')
        if ts in (580, 4020):
            continue
        if ts == 3314:
            p['speaker'] = 'Simon Hunter + Chad Millman (joint)'
        if ts == 1360:
            p['best_bet'] = True
        if ts == 1901:
            p['best_bet'] = True
        new_wb_picks.append(p)

    wb['extracted_picks'] = new_wb_picks
    wb['leans'] = wb_leans

    with open(p_wb, 'w', encoding='utf-8') as f:
        json.dump(wb, f, indent=2, ensure_ascii=False)
    print('Updated WbYwN5iWNGY')

def update_kjb():
    p_kjb = os.path.join(STG, 'youtube-KjbSWUbYkeI.json')
    with open(p_kjb, encoding='utf-8') as f:
        kjb = json.load(f)

    kjb['quote_timestamps'] = [
        {'topic': '49ers Survivor Pick', 'timestamp': 118, 'speaker': 'Pat Fitzmaurice', 'quote': 'I think I am leaning towards the 49ers the Raiders'},
        {'topic': 'Broncos ATS Record', 'timestamp': 1350, 'speaker': 'Matt Perrault', 'quote': 'Broncos are five and zero this year ATS as a favorite'}
    ]

    kjb_leans = [
        {'episode': 'youtube-KjbSWUbYkeI', 'source_timestamp': 726, 'speaker': 'Matt Perrault', 'game': 'NYJ@KC', 'team': 'KC', 'market': 'spread', 'side': 'KC', 'line': -10.0, 'price': None, 'rationale': 'Lean mentioned in survivor discussion before picks segment'}
    ]

    new_kjb_picks = []
    for p in kjb.get('extracted_picks', []):
        p['price'] = None
        if p.get('source_timestamp') == 726:
            continue
        new_kjb_picks.append(p)

    new_kjb_picks.append({
        'game': 'DAL@IND',
        'team': None,
        'player': None,
        'market': 'total',
        'side': 'UNDER',
        'line': 51.5,
        'price': None,
        'week': 9,
        'speaker': 'Pat Fitzmaurice',
        'source_timestamp': 1179,
        'rationale': 'Going back to the well on an Under with any total over 50 against Daniel Jones.'
    })

    kjb['extracted_picks'] = new_kjb_picks
    kjb['leans'] = kjb_leans

    with open(p_kjb, 'w', encoding='utf-8') as f:
        json.dump(kjb, f, indent=2, ensure_ascii=False)
    print('Updated KjbSWUbYkeI')

def update_otb():
    p_otb = os.path.join(STG, 'youtube-OtB_TD5uMgE.json')
    with open(p_otb, encoding='utf-8') as f:
        otb = json.load(f)

    otb['quote_timestamps'] = [
        {
            'topic': 'HOU -4.5 Early Bet',
            'timestamp': 1885,
            'speaker': 'BettingPros show (Erickson/Wormeli; turn not attributable from captions)',
            'quote': 'think that four and a half\'s actually kind of light to be honest. So I I like the Texans, I like the under.'
        }
    ]

    otb_leans = [
        {'episode': 'youtube-OtB_TD5uMgE', 'source_timestamp': 217, 'speaker': 'BettingPros show (Erickson/Wormeli; turn not attributable from captions)', 'game': 'JAX@BAL', 'team': 'JAX', 'market': 'spread', 'side': 'JAX', 'line': -8.5, 'price': None, 'rationale': 'Host lean: how could you not like the Jags to cover 8.5; Erickson projects 10.5-11.5'},
        {'episode': 'youtube-OtB_TD5uMgE', 'source_timestamp': 2971, 'speaker': 'BettingPros show (Erickson/Wormeli; turn not attributable from captions)', 'game': 'BUF@MIN', 'team': None, 'market': 'total', 'side': 'UNDER', 'line': 45.5, 'price': None, 'rationale': 'Wormeli: "I\'m not touching the total. If you made me touch it, I would go under"'}
    ]

    new_otb_picks = []
    for p in otb.get('extracted_picks', []):
        p['price'] = None
        ts = p.get('source_timestamp')
        if ts in (217, 2971):
            continue
        if ts == 2174:
            p['speaker'] = 'Andrew Erickson'
        else:
            p['speaker'] = 'BettingPros show (Erickson/Wormeli; turn not attributable from captions)'
        
        if ts == 1478 and p.get('market') == 'spread':
            p['side'] = 'CAR'
            p['team'] = 'CAR'
            p['line'] = 3.0
            p['rationale'] = 'I think I like Carolina just at home. I\'ll take them. Co-host agrees.'
        elif ts == 1740:
            p['line'] = -2.5
        elif ts == 1805:
            p['line'] = 41.5
        elif ts == 2610:
            p['line'] = 47.5
        
        new_otb_picks.append(p)

    new_otb_picks.append({
        'game': 'LAR@WAS',
        'team': None,
        'player': None,
        'market': 'total',
        'side': 'UNDER',
        'line': 47.5,
        'price': None,
        'week': 9,
        'speaker': 'BettingPros show (Erickson/Wormeli; turn not attributable from captions)',
        'source_timestamp': 810,
        'rationale': 'Both hosts take Under 47.5.'
    })
    new_otb_picks.append({
        'game': 'CLE@NO',
        'team': None,
        'player': None,
        'market': 'total',
        'side': 'UNDER',
        'line': None,
        'price': None,
        'week': 9,
        'speaker': 'BettingPros show (Erickson/Wormeli; turn not attributable from captions)',
        'source_timestamp': 1010,
        'rationale': 'Host confirms still liking the under in Browns-Saints (line unstated at turn).'
    })

    otb['extracted_picks'] = new_otb_picks
    otb['leans'] = otb_leans

    with open(p_otb, 'w', encoding='utf-8') as f:
        json.dump(otb, f, indent=2, ensure_ascii=False)
    print('Updated OtB_TD5uMgE')

if __name__ == '__main__':
    update_kq()
    update_wb()
    update_kjb()
    update_otb()
