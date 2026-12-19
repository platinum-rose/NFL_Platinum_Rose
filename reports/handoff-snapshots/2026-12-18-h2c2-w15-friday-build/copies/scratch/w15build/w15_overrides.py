# W15 coordinator overrides (Claude, Fri 12/18 ~7:30 PM PT). Applied in memory to the synthesis recs; per-game files are untouched.
_WX = 'Open-Meteo refresh 2026-12-19T02:56Z (data/research-intel/review/2026-w15-weather-venue.json)'
def _r(gid, *mk):
    return next(r for r in GAMES[gid]['sd']['recommendations'] if r.get('market') in mk)
_s = _r('SEA@PHI', 'spread', 'side')
_s.update(tier='PLAY', basis='model', fair_line='SEA -13.1', edge_pts=2.1, model_prob_raw=0.549, model_prob=0.524,
          playable_to='PLAY at SEA -11 only (edge 1.6 at -11.5 = LEAN); thin and model-only',
          reasons=['fri3 fair lines: the stale "CARRIED: Darnold" -1.0 ADJ was removed (Darnold says his rib is completely healed; not on the W15 injury report; ESPN qb_flag ok), so fair SEA -13.1 vs BKR -11 = 2.1-pt edge (S14 PLAY, thin)'] + list(_s.get('reasons') or []))
_c = _r('CIN@CAR', 'total', 'game_total')
_c.update(tier='PLAY', basis='news', playable_to='PLAY at 56 or higher at -116 or better; LEAN at 55.5 or if the forecast falls under 15 km/h',
          reasons=[f'Wind gate (S22) now met: sustained 16.9 km/h, gusts 31 at kickoff ({_WX}); the sides synthesis named 15+ km/h as its Under PLAY trigger. Thin: fair 55.5, edge 0.5'] + list(_c.get('reasons') or []))
_t = _r('IND@TEN', 'total', 'game_total')
_t.update(selection='Under 48', line=48, price=-113, tier='LEAN', basis='news', fair_line=48.2, edge_pts=0.2, model_prob_raw=0.5, model_prob=0.5,
          playable_to='LEAN at 48 or higher; no play under 47.5',
          reasons=[f'Coordinator flip from the synthesis Over 48 lean: forecast wind rose to 19.7 km/h sustained (gusts 36) at Nissan Stadium ({_WX}); model total 48.2 is a coin flip, so the weather decides the lean'],
          counter_case='The sides synthesis leaned Over on TEN pace and IND CB injuries (Gardner IR, Walley/Edwards Q); the wind gate is a reason to avoid the Over, not a model edge for the Under.')
for _g in ('CHI@BUF', 'BAL@PIT', 'MIA@GB', 'NE@KC'):
    _u = _r(_g, 'total', 'game_total'); _u['reasons'] = [f'Wind gate re-checked {_WX}: ' + {'CHI@BUF': '17.4 km/h, gusts 44 (moderate)', 'BAL@PIT': '18.4 km/h, gusts 45 (moderate)', 'MIA@GB': '25.0 km/h, gusts 51 (now HIGH, up from 19 km/h)', 'NE@KC': '37.7 km/h, gusts 73 (HIGH)'}[_g] + '; S22 Under PLAY holds'] + list(_u.get('reasons') or [])
HYBRID = ['CHI@BUF', 'MIA@GB', 'BAL@PIT', 'NE@KC']
for _g in GAMES.values():
    for _rr in _g['sd']['recommendations'] + _g['pr'].get('recommendations', []):
        if isinstance(_rr.get('line'), str): _rr['line'] = num(_rr['line'])
# normalise player-prop selections to "<Player> Over|Under <line> <label>" (agents used mixed formats)
_STOP = {'over', 'under', 'pass', 'passing', 'qb', 'rush', 'rushing', 'rec', 'receptions', 'receiving', 'carries', 'completions', 'yards', 'yds', 'tds', 'td'}
_MIA = {('Jordan Love', 280.5): 'passing yards', ('Jordan Love', 2.5): 'passing TDs', ('Jordan Love', 22.5): 'pass completions',
        ('Josh Jacobs', 18.5): 'carries', ('Ollie Gordon II', 15.5): 'carries', ('Christian Watson', 80.5): 'receiving yards'}
def _label(t):
    t = t.lower()
    for k, v in (('interception', 'interceptions'), ('completion', 'pass completions'), ('pass td', 'passing TDs'), ('passing td', 'passing TDs'), ('pass_td', 'passing TDs'),
                 ('pass y', 'passing yards'), ('passing y', 'passing yards'), ('pass_yds', 'passing yards'), ('carries', 'carries'), ('rush att', 'carries'),
                 ('rec yd', 'receiving yards'), ('receiving y', 'receiving yards'), ('rec_yds', 'receiving yards'), ('rush', 'rushing yards'), ('reception', 'receptions'), (' rec', 'receptions')):
        if k in ' ' + t: return v
    return None
for _g in GAMES.values():
    for _rr in _g['pr'].get('recommendations', []):
        if _rr.get('market') != 'player_prop': continue
        _sel = re.sub(r'\([^)]*\)', '', _rr['selection']).strip()
        _pl = _rr.get('player')
        if not _pl:
            _tok = []
            for _w in _sel.split():
                if _w.lower() in _STOP or re.match(r'^[\d.]+$', _w): break
                _tok.append(_w)
            _pl = ' '.join(_tok)
        _side = 'Over' if re.search(r'(?i)\bover\b', _sel) else 'Under'
        _ln = _rr.get('line')
        _lab = _MIA.get((_pl, _ln)) or _label(_sel + ' ' + str(_rr.get('stat') or ''))
        if _pl and _lab and _ln is not None: _rr['selection'] = f'{_pl} {_side} {_ln:g} {_lab}'
MORN_PRI = ['MIA@GB', 'BAL@PIT', 'CIN@CAR']
