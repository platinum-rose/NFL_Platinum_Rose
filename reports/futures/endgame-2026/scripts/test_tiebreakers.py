"""Unit tests for tiebreakers.py. Run: python3 reports/futures/endgame-2026/scripts/test_tiebreakers.py (or pytest).
2025 season: engine on nflverse 2025 REG results must reproduce the official 2025 playoff seeds
(verified 2026-12-03 vs CBS Sports / SI / Chicago Bears 'Bears secure No. 2 seed' / Fox Sports wild-card schedule):
 AFC 1 DEN 14-3, 2 NE 14-3, 3 JAX 13-4, 4 PIT 10-7, 5 HOU 12-5, 6 BUF 12-5, 7 LAC 11-6
 NFC 1 SEA 14-3, 2 CHI 11-6, 3 PHI 11-6, 4 CAR 8-9, 5 LAR 12-5, 6 SF 12-5, 7 GB 9-7-1
Edge cases exercised: 3-way NFC South tie at 8-9 (CAR/TB/ATL -> CAR), DEN/NE 14-3 for the AFC #1 (div-winner priority = WC rules),
CHI/PHI 11-6 for #2, HOU/BUF 12-5 wild-card order, LAR/SF 12-5 same-division WC order (division tiebreaker), GB with a tie (9-7-1)."""
import os, sys, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from tiebreakers import Standings, IDX, TEAMS, norm, add_game
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))

OFFICIAL_2025 = {'AFC': ['DEN', 'NE', 'JAX', 'PIT', 'HOU', 'BUF', 'LAC'], 'NFC': ['SEA', 'CHI', 'PHI', 'CAR', 'LAR', 'SF', 'GB']}


def season(year):
    rows = [r for r in csv.DictReader(open(os.path.join(R, 'data/nflverse/games/games-2026-12-02.csv'))) if r['season'] == str(year) and r['game_type'] == 'REG']
    return [(r['away_team'], r['home_team'], int(r['away_score']), int(r['home_score'])) for r in rows if r['result'] != '']


def test_2025_official_seeds():
    g = season(2025); assert len(g) == 272
    for conf, want in OFFICIAL_2025.items():
        for seed_rng in range(5):  # coin tosses must never be reached
            log = []; s = Standings(g, rng=np.random.default_rng(seed_rng)).seed(conf, log)
            got = [TEAMS[t] for t in s['seeds']]
            assert got == want, (conf, got, want, log)
            assert not any(step == 'coin toss' for _, step, _ in log), log


def test_2025_nfc_south_three_way():
    s = Standings(season(2025)); T = [IDX[t] for t in ('CAR', 'TB', 'ATL')]
    assert all(abs(s.pct[t] - 8 / 17) < 1e-9 for t in T)
    log = []; assert TEAMS[s.break_tie(T, 'div', log)] == 'CAR', log
    print('  NFC South 2025 path:', log)


def test_2025_logs():
    s = Standings(season(2025))
    for conf in ('AFC', 'NFC'):
        log = []; s.seed(conf, log); print(f'  2025 {conf} tiebreak log:'); [print('   ', x) for x in log]


def mk(games):
    return Standings([(a, h, sa, sh) for a, h, sa, sh in games], rng=np.random.default_rng(0))


def test_two_club_div_h2h():
    # BUF and MIA both 1-1 overall; MIA beat BUF -> MIA wins step 1
    s = mk([('BUF', 'MIA', 10, 20), ('BUF', 'KC', 30, 0), ('MIA', 'KC', 0, 30)])
    log = []; assert TEAMS[s.break_tie([IDX['BUF'], IDX['MIA']], 'div', log)] == 'MIA'; assert log[0][1] == 'head-to-head'


def test_wc_two_club_no_h2h_goes_to_conference():
    # BUF (AFC East) and CIN (AFC North) never met; BUF 1-0 in conf, CIN 0-1 in conf (CIN's win is vs NFC)
    s = mk([('BUF', 'KC', 20, 10), ('CIN', 'DAL', 20, 10), ('CIN', 'KC', 10, 20), ('BUF', 'DAL', 10, 20)])
    log = []; assert TEAMS[s.break_tie([IDX['BUF'], IDX['CIN']], 'wc', log)] == 'BUF'; assert log[0][1] == 'conference pct', log


def test_wc_sweep_and_swept():
    # BUF beat CIN and HOU -> sweep wins. Then: CIN lost to BUF and HOU -> swept club eliminated, two-club restart.
    s = mk([('BUF', 'CIN', 20, 10), ('BUF', 'HOU', 20, 10), ('HOU', 'CIN', 20, 10)])
    log = []; assert TEAMS[s.break_tie([IDX[t] for t in ('BUF', 'CIN', 'HOU')], 'wc', log)] == 'BUF'; assert log[0][1] == 'head-to-head sweep'
    s = mk([('CIN', 'BUF', 10, 20), ('CIN', 'HOU', 10, 20), ('BUF', 'DEN', 10, 20), ('HOU', 'DEN', 20, 10)])
    log = []; w = s.break_tie([IDX[t] for t in ('BUF', 'CIN', 'HOU')], 'wc', log)
    assert log[0] == (('BUF', 'CIN', 'HOU'), 'head-to-head sweep', ('BUF', 'HOU')), log
    assert TEAMS[w] == 'HOU', log  # BUF/HOU never met -> conference pct: HOU 2-0 vs BUF 1-1


def test_wc_common_games_minimum_four():
    # BUF and CIN tied, no h2h, equal conf pct; 3 common opponents only -> common step skipped -> SOV decides
    games = []
    for o in ('KC', 'LV', 'DEN'): games += [('BUF', o, 20, 10), ('CIN', o, 20, 10)]
    games += [('BUF', 'NYJ', 10, 20), ('CIN', 'TEN', 10, 20), ('NYJ', 'LAC', 20, 10), ('TEN', 'LAC', 10, 20)]
    s = mk(games); log = []
    s.break_tie([IDX['BUF'], IDX['CIN']], 'wc', log)
    assert all(step != 'common games pct (min 4)' for _, step, _ in log), log
    # 4 common opps (KC, LV, DEN, LAC); conf records equal 4-1 via non-common games (BUF lost NYJ, CIN beat TEN); common: BUF 4-0, CIN 3-1
    games2 = [('BUF', o, 20, 10) for o in ('KC', 'LV', 'DEN', 'LAC')] + [('CIN', o, 20, 10) for o in ('KC', 'LV', 'DEN')] + [('CIN', 'LAC', 10, 20), ('BUF', 'NYJ', 10, 20), ('CIN', 'TEN', 20, 10)]
    s = mk(games2); log = []; w = s.break_tie([IDX['BUF'], IDX['CIN']], 'wc', log)
    assert log[0][1] == 'common games pct (min 4)' and TEAMS[w] == 'BUF', log


def test_one_club_per_division_reduction():
    # MIA has the better WC profile than BUF but BUF owns the division tiebreak (h2h): MIA cannot take the wild card ahead of BUF.
    s = Standings([('BUF', 'MIA', 20, 10), ('MIA', 'KC', 20, 10), ('MIA', 'LV', 20, 10), ('BUF', 'LV', 10, 20), ('CIN', 'DEN', 20, 10),
                   ('CIN', 'BUF', 10, 20)] + [('NE', 'NYJ', 40, 0)] * 3, rng=np.random.default_rng(0))
    out = s.seed('AFC'); wc = [TEAMS[t] for t in out['seeds'][4:]]
    assert TEAMS[out['seeds'][0]] in ('NE',) and 'BUF' in wc and wc.index('BUF') < wc.index('MIA') if 'MIA' in wc else True, (wc, out)


def test_combined_ranking_shared_rank():
    s = mk([('BUF', 'MIA', 30, 10), ('NE', 'NYJ', 30, 10)])  # BUF, NE tied 1st in PF -> both rank 1, next PF rank is 3
    r = s._ranks([IDX[t] for t in ('BUF', 'MIA', 'NE', 'NYJ')])
    assert r[IDX['BUF']] == 1 + 1 and r[IDX['MIA']] == 3 + 3, r


def test_three_club_div_restart_two_club():
    # 3-way div tie; step 1 (pct among clubs) eliminates one club; remaining two restart at 2-club step 1 (h2h)
    s = mk([('BUF', 'MIA', 20, 10), ('MIA', 'BUF', 20, 10), ('BUF', 'NE', 20, 10), ('NE', 'BUF', 20, 10), ('MIA', 'NE', 20, 10), ('MIA', 'NE', 20, 10) ])
    log = []; w = s.break_tie([IDX[t] for t in ('BUF', 'MIA', 'NE')], 'div', log)
    assert TEAMS[w] in ('MIA',) and log[0][1] == 'head-to-head', log


if __name__ == '__main__':
    fs = [v for k, v in sorted(globals().items()) if k.startswith('test_')]; bad = 0
    for f in fs:
        try: f(); print('PASS', f.__name__)
        except AssertionError as e: bad += 1; print('FAIL', f.__name__, e)
    print(f'{len(fs) - bad}/{len(fs)} passed'); sys.exit(1 if bad else 0)
