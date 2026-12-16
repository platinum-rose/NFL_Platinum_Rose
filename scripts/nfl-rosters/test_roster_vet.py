"""Regression test for the roster gate: every Week 3 (2026-09-27) roster error must BLOCK, and valid legs
must not. Run: python3 scripts/nfl-rosters/test_roster_vet.py   (needs the ESPN roster snapshot)"""
import json, subprocess, sys, pathlib, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[2]; FX = ROOT / 'tests/fixtures/roster-vet'
r = subprocess.run([sys.executable, str(ROOT / 'scripts/nfl-rosters/roster_vet.py'), '--week', '3', '--date', '2026-09-26', '--strict', '--quiet',
                    '--max-age-h', '100000', '--narratives', str(FX / 'narratives-w03-before-fix.md'), '--card', str(FX / 'card-bad.md'),
                    '--out', str(pathlib.Path(tempfile.gettempdir()) / 'roster-vet-test-w03.json')],
                   cwd=ROOT, capture_output=True, text=True)
res = json.load(open(pathlib.Path(tempfile.gettempdir()) / 'roster-vet-test-w03.json'))
blocked = {(b[0], b[2]) for b in res['blocking']}
must_block = [('narratives', 'A.J. Brown'), ('narratives', 'Mike Evans'), ('narratives', 'Rachaad White'), ('narratives', 'DeAndre Hopkins'),
              ('narratives', 'Joey Aguilar'), ('card', 'A.J. Brown'), ('card', 'Rachaad White'), ('card', 'Mike Evans'),
              ('card', 'Joey Aguilar'), ('card', 'Brandon Aiyuk'), ('card', 'DeAndre Hopkins')]
must_pass = [('card', 'Kyren'), ('card', 'D.Smith'), ('card', 'CIN')]
fail = [f'NOT BLOCKED: {x}' for x in must_block if x not in blocked] + [f'FALSE BLOCK: {x}' for x in must_pass if x in blocked]
print(f'exit code {r.returncode} (expect 1); blocking={len(blocked)}')
# 2. rationale-context + suffix fixture (also proves --out leaves the real wNN file alone)
real = ROOT / 'data/generated/master-intel/w03-roster-vet.json'; before = real.stat().st_mtime if real.exists() else None
out2 = pathlib.Path(tempfile.gettempdir()) / 'roster-vet-test-context.json'
subprocess.run([sys.executable, str(ROOT / 'scripts/nfl-rosters/roster_vet.py'), '--week', '3', '--date', '2026-09-26', '--quiet', '--max-age-h', '100000',
                '--narratives', str(FX / 'narratives-w03-before-fix.md'), '--card', str(FX / 'card-context.md'), '--out', str(out2)], cwd=ROOT, capture_output=True, text=True)
card = [b for b in json.load(open(out2))['blocking'] if b[0] == 'card']
cam = [b for b in card if b[2] == 'Cam Ward']
fail += [] if len(cam) == 1 and 'Daniels' in cam[0][5] else [f'CAM WARD context rule wrong: {cam}']
fail += [] if any(b[2] == 'Deebo Samuel' for b in card) else ['SUFFIX: "Deebo Samuel" not matched/blocked on a DAL@LAR row']
fail += [] if not any(b[2] in ('Nico Collins', 'Jayden Daniels', 'Konata Mumpfield') for b in card) else ['FALSE BLOCK on a valid leg']
fail += [] if (real.stat().st_mtime if real.exists() else None) == before else ['--out did not protect the real w03 file']
print('\n'.join(fail) or 'ALL ROSTER-GATE REGRESSION CHECKS PASS')
sys.exit(1 if fail or r.returncode != 1 else 0)
