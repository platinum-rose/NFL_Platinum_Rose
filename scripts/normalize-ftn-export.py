#!/usr/bin/env python3
"""Convert FTN Stats IQ exports in the Nov-2026 format (ftn_<cat>_<sub>_2026_REG.csv: RANK,NAME,POS,TEAM,... with
group-prefixed columns) into the canonical capture layout used since Oct 2026 (stats-iq-<cat>-<sub>.csv: Player,Team,Position,...
or Team,... for team tables, unprefixed group columns). Raw files are copied unchanged into <out>/raw/.
usage: python3 scripts/normalize-ftn-export.py <intake_dir> <out_dir>"""
import csv, os, re, shutil, sys, glob
src, out = sys.argv[1], sys.argv[2]; os.makedirs(os.path.join(out, 'raw'), exist_ok=True)
PREFIXES = ['Man Coverage', 'Zone Coverage', 'Single High', 'Two High', 'Tight', 'Step Open', 'Wide Open', 'Open', 'Closing',
            'Pressured', 'Non-Pressure', 'Pressure', 'Base', 'Nickel', 'Dime', 'Total', 'Passing', 'Rushing']
def strip(c):
    for p in PREFIXES:
        if c.startswith(p + ' '): return c[len(p) + 1:]
    return c
n = 0
for f in sorted(glob.glob(os.path.join(src, 'ftn_*_2026_REG.csv'))):
    m = re.match(r'ftn_(.+?)_(.+)_2026_REG\.csv$', os.path.basename(f)); cat, sub = m.group(1), m.group(2)
    shutil.copy2(f, os.path.join(out, 'raw', os.path.basename(f)))
    rows = list(csv.reader(open(f, encoding='utf-8-sig'))); h, body = rows[0], rows[1:]
    team_table = cat.startswith('team-')
    i = {c: h.index(c) for c in ('RANK', 'NAME', 'POS', 'TEAM')}
    rest = [k for k in range(len(h)) if k not in i.values()]
    if team_table:
        hdr = ['Team'] + [strip(h[k]) for k in rest]; data = [[r[i['NAME']]] + [r[k] for k in rest] for r in body]
    else:
        hdr = ['Player', 'Team', 'Position'] + [strip(h[k]) for k in rest]; data = [[r[i['NAME']], r[i['TEAM']], r[i['POS']]] + [r[k] for k in rest] for r in body]
    dst = os.path.join(out, f'stats-iq-{cat}-{sub}.csv')
    with open(dst, 'w', newline='', encoding='utf-8') as fh: csv.writer(fh, quoting=csv.QUOTE_ALL).writerows([hdr] + data)
    st = os.stat(f); os.utime(dst, (st.st_atime, st.st_mtime)); n += 1
print('normalized', n, 'tables ->', out)
