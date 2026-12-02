#!/usr/bin/env python3
"""Rebuild FTN Stats iQ CSV exports (ftn_<cat>_<sub>_2026_REG.csv: RANK,NAME,POS,TEAM,<labels>) from a JSON bundle of
FTN's own table API (stats.ftnfantasy.com/api/v1/stats/categories/<cat>/tables/<sub>), pulled in Andy's signed-in Chrome
because the site's Download CSV button is locked for his tier (Dec 2026). Header labels and per-column number formats
(%, decimals, thousands commas, x100 scaling) are copied from a reference raw export of the same table.
usage: python3 scripts/ftn-api-to-export.py <bundle.json> <reference_raw_dir> <out_dir>"""
import csv, json, os, re, statistics, sys
bundle, ref, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
B = json.load(open(bundle, encoding='utf-8'))
def num(s):
    s = (s or '').replace(',', '').replace('%', '').strip()
    try: return float(s)
    except ValueError: return None
report = []
for t, v in B['tables'].items():
    i = t.index('_'); cat, sub = t[:i], t[i + 1:]; name = f'ftn_{cat}_{sub}_2026_REG.csv'
    R = list(csv.reader(open(os.path.join(ref, name), encoding='utf-8-sig')))
    hdr, body = R[0], R[1:]
    keys = [k for k in v['columnKeys'] if k not in ('entityName', 'team', 'position')]
    labels = hdr[4:]
    if len(keys) != len(labels): sys.exit(f'{t}: {len(keys)} api metric keys vs {len(labels)} reference labels')
    fmt = []
    for j, k in enumerate(keys):
        col = [r[4 + j] for r in body if len(r) > 4 + j and r[4 + j].strip()]
        pct = any(c.endswith('%') for c in col); comma = any(',' in c for c in col)
        dec = max([len(c.replace('%', '').split('.')[1]) if '.' in c else 0 for c in col] or [0])
        new = [x.get(k) for x in v['rows'] if isinstance(x.get(k), (int, float))]
        oldv = [abs(num(c)) for c in col if num(c) is not None]
        scale = 1.0
        if pct and new and oldv:
            mo, mn = statistics.median(oldv), statistics.median([abs(x) for x in new])
            if mn and 30 < mo / mn < 300: scale = 100.0
        fmt.append((pct, comma, dec, scale))
    rows = []
    for n, x in enumerate(v['rows'], 1):
        vals = []
        for k, (pct, comma, dec, scale) in zip(keys, fmt):
            y = x.get(k)
            if not isinstance(y, (int, float)): vals.append('' if y is None else str(y)); continue
            s = f'{y * scale:,.{dec}f}' if comma else f'{y * scale:.{dec}f}'
            vals.append(s + ('%' if pct else ''))
        team_tbl = cat.startswith('team-')
        rows.append([n, x.get('entityName'), '' if team_tbl else (x.get('position') or ''), '' if team_tbl else (x.get('team') or '')] + vals)
    with open(os.path.join(out, name), 'w', newline='', encoding='utf-8') as fh: csv.writer(fh).writerows([hdr] + rows)
    report.append(f"{t}:{len(rows)}(ref {len(body)}){' locked=' + str(len(v.get('locked') or [])) if v.get('locked') else ''}")
print(len(report), 'tables;', ' '.join(report))
