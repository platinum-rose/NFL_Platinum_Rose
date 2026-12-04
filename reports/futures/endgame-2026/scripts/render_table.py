import json
R='reports/futures/endgame-2026'; d=json.load(open(f'{R}/positions-reconciled.json'))
import os
prev=open(f'{R}/reconciliation.md').read() if os.path.exists(f'{R}/reconciliation.md') else ''
disc=prev[prev.index('## Discrepancies'):] if '## Discrepancies' in prev else ''
L=['# Futures reconciliation — Milestone 1 (DRAFT, awaiting Andy sign-off)','',f"Generated {d['generated']}. {d['as_of_note']}",'',
'| # | id | book | market | selection | stake | price | to-win | status | Kalshi bid/ask |','|---|---|---|---|---|---|---|---|---|---|']
for i,r in enumerate(d['positions'],1):
    ex=' (exempt)' if r['bankroll_exempt'] else ''
    ka=f"{r.get('kalshi_bid')}/{r.get('kalshi_ask')}" if r.get('kalshi_ticker') else ''
    L.append(f"| {i} | {r['id']} | {r['venue']} | {r['market']} | {r['selection']} | ${r['stake']}{ex} | {r['price']} | ${r['to_win']} | {r['status']} | {ka} |")
cash=sum(r['stake'] for r in d['positions'] if not r['bankroll_exempt']); ex=sum(r['stake'] for r in d['positions'] if r['bankroll_exempt'])
L+=['',f"**Totals:** {len(d['positions'])} rows · cash outlay ${cash:.2f} · bankroll-exempt outlay ${ex:.2f}",'','**Unused funding:** '+'; '.join(f"{f['id']} ${f['amount']} ({f['status']}{', expires '+f['expires'] if f.get('expires') else ''})" for f in d['unused_funding'])]
open(f'{R}/reconciliation.md','w').write('\n'.join(L)+'\n\n'+disc)
print('\n'.join(L[-3:]))
