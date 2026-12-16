"""M6 step 0: NFC standings through the last completed week + remaining schedule (from m2/games-2026.json). Run from repo root."""
import os, sys, json
H = os.path.join(os.getcwd(), 'reports/futures/endgame-2026'); sys.path.insert(0, os.path.join(H, 'scripts'))
from tiebreakers import Standings, IDX, TEAMS, DIV_OF, CONF_OF, norm
G = json.load(open(os.path.join(H, 'm2/games-2026.json')))['games']
done = [(norm(g['away']), norm(g['home']), g['away_score'], g['home_score']) for g in G if g['completed']]
S = Standings(done)
nfc = [i for i in range(32) if CONF_OF[i] == 'NFC']
def wl(i, J):
    w = sum(S.Wn[i, j] for j in J); l = sum(S.Wn[j, i] for j in J); t = sum(S.Tn[i, j] for j in J); return f"{int(w)}-{int(l)}" + (f"-{int(t)}" if t else '')
rem = [g for g in G if not g['completed']]
seed = S.seed('NFC')['seeds']
for i in sorted(nfc, key=lambda i: (-S.pct[i])):
    div = [j for j in range(32) if DIV_OF[j] == DIV_OF[i] and j != i]
    r = [f"W{g['week']}{'@' if norm(g['away'])==TEAMS[i] else 'v'}{norm(g['home']) if norm(g['away'])==TEAMS[i] else norm(g['away'])}" for g in rem if TEAMS[i] in (norm(g['away']), norm(g['home']))]
    sd = seed.index(i) + 1 if i in seed else '-'
    print(f"{TEAMS[i]:3} {wl(i, range(32)):6} pct {S.pct[i]:.3f} div {wl(i, div):4} conf {wl(i, nfc):5} seed {sd} | {DIV_OF[i][4:]:5} | {' '.join(r)}")
