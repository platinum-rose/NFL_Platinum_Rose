"""M2 step 5 input: Kalshi make-playoffs (KXNFLPLAYOFF) + division-winner (KXNFL<conf><div>) open markets -> m2/raw/kalshi-*.json
Probability used = mid of yes_bid/yes_ask (cents); last_price kept for reference."""
import json, os, urllib.request, datetime
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def get(series):
    out, cur = [], ''
    while True:
        u = f'https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker={series}&status=open&limit=200' + (f'&cursor={cur}' if cur else '')
        with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60) as r: d = json.load(r)
        out += d['markets']; cur = d.get('cursor')
        if not cur or not d['markets']: return out
f = lambda x: None if x in (None, '') else round(float(x) * 100, 2)  # dollars -> cents
res = {}
for s in ['KXNFLPLAYOFF'] + [f'KXNFL{c}{d}' for c in ('AFC', 'NFC') for d in ('EAST', 'NORTH', 'SOUTH', 'WEST')]:
    ms = get(s); res[s] = [dict(ticker=m['ticker'], title=m.get('title'), sub=m.get('yes_sub_title'), yes_bid=f(m.get('yes_bid_dollars')), yes_ask=f(m.get('yes_ask_dollars')),
                                last=f(m.get('last_price_dollars')), volume=f(m.get('volume_fp')), oi=f(m.get('open_interest_fp'))) for m in ms]
json.dump(dict(fetched_utc=datetime.datetime.utcnow().isoformat() + 'Z', markets=res), open(os.path.join(H, 'm2/raw/kalshi-markets.json'), 'w'), indent=1)
for s, ms in res.items(): print(s, len(ms), [(m['ticker'].split('-')[-1], m['yes_bid'], m['yes_ask'], m['last']) for m in ms][:40])
