#!/usr/bin/env python3
"""Guard: a parlay with an unfilled open spot cannot be SETTLED as a win.

Flags every ledger ticket that is SETTLED with result win/push while a leg is still an
unfilled open spot (market open_slot or status OPEN) and no leg has LOST. Such tickets are
still live at the book. Run before and after every settlement pass.
  python3 scripts/check-open-spot-settles.py          # report (exit 1 if any)
  python3 scripts/check-open-spot-settles.py --fix    # reopen them as PENDING
"""
import json, sys
P = 'data/official-picks/user-placed-wagers-2026.json'
raw = open(P, encoding='utf-8').read(); W = json.loads(raw)
bad = []
for w in W:
    legs = w.get('legs') or []
    open_legs = [l for l in legs if l.get('market') == 'open_slot' or str(l.get('status')).upper() == 'OPEN']
    if not open_legs or str(w.get('status')).upper() != 'SETTLED': continue
    if any(str(l.get('status')).upper() == 'LOST' for l in legs): continue
    if str(w.get('result')).lower() in ('win', 'push', 'cashed'):
        bad.append(w)
for w in bad:
    print(f"OPEN-SPOT SETTLE: {w.get('ticket_number') or ''} {w['id']} result={w.get('result')} profit={w.get('profit_usd')} exempt={w.get('bankroll_exempt')}")
    if '--fix' in sys.argv:
        prev = f"result={w.get('result')} payout={w.get('settled_payout_usd')} profit={w.get('profit_usd')} graded_at={w.get('graded_at')}"
        w['status'] = 'PENDING'
        for k in ('result', 'settled_payout_usd', 'profit_usd', 'graded_at'): w.pop(k, None)
        w['progress_notes'] = (str(w.get('progress_notes') or '') + f" | REOPENED 2026-12-17 (check-open-spot-settles.py): open spot still unfilled at the book; bad auto-settle reverted ({prev}).").strip()
if '--fix' in sys.argv and bad:
    open(P, 'w', encoding='utf-8').write(json.dumps(W, indent=2, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''))
print(f"{len(bad)} open-spot ticket(s) settled as win/push" + (" -> reopened" if '--fix' in sys.argv and bad else ""))
sys.exit(1 if bad and '--fix' not in sys.argv else 0)
