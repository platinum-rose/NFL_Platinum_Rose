"""Fetch WalrusQuant sportsleader-data Parquet files (public GitHub Releases, ESPN-derived, nightly ~02:15 PT),
verifying each against the manifest sha256. Stdlib only (urllib honors HTTPS_PROXY). Source note: docs/SOURCE_SPORTSLEADER_DATA.md

Usage: python scripts/intel/fetch_sportsleader.py [--league nfl] [--datasets rosters,depth_charts,injuries,weather]
                                                 [--seasons 2026] [--out data/external/sportsleader] [--dry-run]
NFL season = the year it STARTS (2026). Rosters/depth/injuries/weather are as-of snapshots (valid_from/valid_to; current rows
have valid_to null) and exist for 2026 only. Nightly: NOT a substitute for Thursday/Sunday inactives or the ESPN pull before
a card; use as the roster-vet fallback when the device cannot reach ESPN. Reading Parquet needs pyarrow or duckdb."""
import argparse, datetime as dt, hashlib, json, os, sys, urllib.request

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MANIFEST = os.environ.get('SPORTSLEADER_DATA_MANIFEST_URL', 'https://github.com/WalrusQuant/sportsleader-data/releases/download/manifest/manifest.json')
ap = argparse.ArgumentParser()
ap.add_argument('--league', default='nfl'); ap.add_argument('--datasets', default='rosters,depth_charts,injuries,weather')
ap.add_argument('--seasons', default='2026'); ap.add_argument('--out', default=os.path.join(R, 'data/external/sportsleader'))
ap.add_argument('--dry-run', action='store_true'); a = ap.parse_args()
ds = [s.strip() for s in a.datasets.split(',')]; s0, _, s1 = a.seasons.partition('-'); s0 = int(s0); s1 = int(s1 or s0)
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'platinum-rose-fetch'}), timeout=60).read()
sha = lambda b: hashlib.sha256(b).hexdigest()

man_b = get(MANIFEST); man = json.loads(man_b)
files = [f for f in man['files'] if f['league'] == a.league and f['dataset'] in ds and s0 <= f['season'] <= s1]
if not files: sys.exit(f'no manifest files for {a.league} {ds} {s0}-{s1}')
print(f"manifest {man['generated_at']}: {len(files)} file(s) for {a.league} {ds} {s0}-{s1}")
idx = dict(source='WalrusQuant/sportsleader-data', manifest_url=MANIFEST, manifest_generated_at=man['generated_at'],
           fetched_at=dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'), files=[])
now = dt.datetime.now(dt.timezone.utc); got = kept = 0
for f in files:
    dest = os.path.join(a.out, f['path'])
    if os.path.exists(dest) and sha(open(dest, 'rb').read()) == f['sha256']: st = 'unchanged'; kept += 1
    elif a.dry_run: st = 'would-fetch'
    else:
        b = get(f['url'])
        if sha(b) != f['sha256']: sys.exit(f"sha256 mismatch {f['path']}")
        os.makedirs(os.path.dirname(dest), exist_ok=True); open(dest, 'wb').write(b); st = 'fetched'; got += 1
    age = (now - dt.datetime.fromisoformat(f['updated_at'])).total_seconds() / 3600
    idx['files'].append(dict(path=f['path'], season=f['season'], rows=f.get('rows'), sha256=f['sha256'], updated_at=f['updated_at'], status=st))
    print(f"{st:<11} {f['path']}  rows={f.get('rows')}  updated={f['updated_at'][:16]}{'  (>36h old)' if age > 36 else ''}")
if not a.dry_run:
    os.makedirs(a.out, exist_ok=True)
    json.dump(idx, open(os.path.join(a.out, f'index-{a.league}.json'), 'w'), indent=1)
    open(os.path.join(a.out, 'manifest.json'), 'wb').write(man_b)
print(f"done: {got} fetched, {kept} unchanged{' (dry run)' if a.dry_run else ''} -> {a.out}")
