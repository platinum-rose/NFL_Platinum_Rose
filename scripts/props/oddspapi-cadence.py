"""OddsPapi prop-pull cadence (Windows Task Scheduler; see scripts/props/register-oddspapi-cadence.ps1).

  python scripts/props/oddspapi-cadence.py daily   # Thu-Mon 9:07 AM PT: games kicking off in the next 36 h (+1 /fixtures request)
  python scripts/props/oddspapi-cadence.py tick    # every 15 min: island game 80 min out? -> pull that one game (1 request)

Island game = no other NFL fixture kicks off within 30 min of it (TNF, SNF, MNF, Saturday/international/holiday stand-alones),
read from the fixtures cache that the daily run writes (data/external/oddspapi/fixtures-nfl.json, 7 days ahead). tick makes no
API request unless an island game is due, and fires each fixture once (state: data/external/oddspapi/cadence-state.json).
Andy 12/2: daily pulls skip Tue/Wed (set in the task trigger). Budget ~37 requests/week; oddspapi-props.py stops at its 200/month cap.
Log: data/external/oddspapi/cadence.log."""
import datetime as dt, json, os, subprocess, sys

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EXT = os.path.join(R, 'data', 'external', 'oddspapi'); os.makedirs(EXT, exist_ok=True)
PROPS = os.path.join(R, 'scripts', 'props', 'oddspapi-props.py')
FC, ST, LOG = (os.path.join(EXT, n) for n in ('fixtures-nfl.json', 'cadence-state.json', 'cadence.log'))
LEAD_MIN, WINDOW_MIN, ISLAND_GAP_MIN, DAILY_HOURS = 80, 10, 30, 36
now = dt.datetime.now(dt.timezone.utc)
TEST_NOW = os.environ.get('ODDSPAPI_CADENCE_NOW')  # test hook: fake clock (UTC ISO) + dry-run pulls + no state writes
if TEST_NOW: now = dt.datetime.fromisoformat(TEST_NOW).replace(tzinfo=dt.timezone.utc)

def log(msg):
    line = f'{now.isoformat(timespec="seconds")} {sys.argv[1] if len(sys.argv) > 1 else "?"}: {msg}'
    print(line); open(LOG, 'a', encoding='utf-8').write(line + '\n')

def run(*args):
    p = subprocess.run([sys.executable, PROPS, *args], cwd=R, capture_output=True, text=True, timeout=900)
    out = (p.stdout + p.stderr).strip().splitlines()
    log(f"oddspapi-props {' '.join(args)} -> exit {p.returncode}: " + ' | '.join(out[:3] + (['...'] + out[-2:] if len(out) > 5 else out[3:])))
    return p.returncode

def ts(s):  # '2026-12-04T01:15:00.000Z' / '...+00:00' / naive -> aware UTC (works on Python 3.8+)
    import re
    m = re.match(r'(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d)(?::(\d\d))?', str(s))
    return dt.datetime(*(int(x or 0) for x in m.groups()), tzinfo=dt.timezone.utc)

mode = sys.argv[1] if len(sys.argv) > 1 else ''
if mode == 'daily':
    sys.exit(run('--window-hours', str(DAILY_HOURS)))
if mode != 'tick':
    sys.exit('usage: oddspapi-cadence.py daily|tick')

if not os.path.exists(FC):
    sys.exit(0)  # no cache yet; the daily run creates it
fx = [f for f in json.load(open(FC))['fixtures'] if f.get('startTime')]
starts = [(f, ts(f['startTime'])) for f in fx]
state = json.load(open(ST)) if os.path.exists(ST) else {}
for f, k in starts:
    if any(g is not f and abs((k2 - k).total_seconds()) < ISLAND_GAP_MIN * 60 for g, k2 in starts): continue  # shares a window
    due = k - dt.timedelta(minutes=LEAD_MIN)
    fid = str(f['fixtureId'])
    if abs((now - due).total_seconds()) <= WINDOW_MIN * 60 and fid not in state:
        if not TEST_NOW:
            state[fid] = now.isoformat(timespec='seconds')
            json.dump(state, open(ST, 'w'), indent=1)  # mark first: never double-spend on a retry
        log(f"island {f['participant2Name']} @ {f['participant1Name']} kicks {k.isoformat()}; pulling")
        run('--fixture-id', fid, *(['--dry-run'] if TEST_NOW else []))
