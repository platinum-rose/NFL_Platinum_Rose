"""M7: read-only Kalshi public-API pull (no auth). Saves raw JSON per series to m7/raw/kalshi-<series>-<stamp>.json and a compact
quote table m7/raw/kalshi-quotes-<stamp>.json {ticker: {title, yes_bid, yes_ask, last, volume, close}} (prices in cents).
Usage (repo root): python3 reports/futures/endgame-2026/m7/m7_fetch_kalshi.py [stamp]"""
import os, sys, json, time, urllib.request
H = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(H, 'raw')
STAMP = sys.argv[1] if len(sys.argv) > 1 else time.strftime('%Y%m%d-%H%M')
SERIES = ['KXNFLGAME', 'KXNFLPLAYOFF', 'KXNFLNFCCHAMP', 'KXNFLAFCCHAMP', 'KXNFLPLAYOFFHOST', 'KXNFLSEEDOU',
          'KXNFLNFCNORTH', 'KXNFLNFCWEST', 'KXNFLNFCSOUTH', 'KXNFLNFCEAST', 'KXNFLAFCEAST', 'KXNFLAFCNORTH', 'KXNFLAFCSOUTH', 'KXNFLAFCWEST', 'KXSB']
def get(series):
    out, cur = [], None
    for _ in range(10):
        u = f'https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker={series}&status=open&limit=200' + (f'&cursor={cur}' if cur else '')
        d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'm7-readonly'}), timeout=30))
        out += d.get('markets', []); cur = d.get('cursor')
        if not cur: break
    return out
Q = {}
for s in SERIES:
    try: M = get(s)
    except Exception as e: print(s, 'ERR', str(e)[:80]); continue
    json.dump(M, open(os.path.join(RAW, f'kalshi-{s.lower()}-{STAMP}.json'), 'w'))
    for m in M:
        c = lambda k: (round(float(m[k + '_dollars']) * 100) if m.get(k + '_dollars') not in (None, '') else m.get(k))  # API now quotes *_dollars strings
        Q[m['ticker']] = dict(title=m.get('title'), sub=m.get('yes_sub_title'), yes_bid=c('yes_bid'), yes_ask=c('yes_ask'),
                              last=c('last_price'), vol=float(m.get('volume_fp') or m.get('volume') or 0), close=m.get('close_time'), event=m.get('event_ticker'))
    print(s, len(M))
json.dump(dict(stamp=STAMP, quotes=Q), open(os.path.join(RAW, f'kalshi-quotes-{STAMP}.json'), 'w'), indent=0)
print('quotes', len(Q))
