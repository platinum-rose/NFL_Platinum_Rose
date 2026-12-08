# W14 hedge flag — Kalshi $25.01 bonus (expires ~12/14 6:30 PM PT) + BEO $17.39 free-bet cash
Prepared 2026-12-03 ~11 PM PT from m2/PLAYOFF-ODDS.md (40k sims) and live Kalshi prices (m2/raw/kalshi-markets.json, KXNFLGAME pull 12/3).
Flag only: nothing placed. Andy decides; re-check prices before placing.

## Why Green Bay
- GB is the biggest futures exposure: 19 open tickets, $235.12 staked ($226.00 counts vs bankroll = 44% of the $513.27 outlay).
- GB is BUBBLE: 25.5% playoffs (FPI 18.1, Kalshi 27.5). 0% if it wins 2 or fewer of its last 6; 38% at 4 wins; 88% at 5.
- Must-wins: W13 @NO, W15 vs MIA, W16 @CHI, W18 vs DET. W14 vs BUF (SNF 12/13 5:20 PM PT) moves GB 38.0% (W) vs 17.5% (L).

## Candidate A (preferred): Kalshi "Packers make playoffs — NO" with the $25.01 bonus
- Price 12/3: YES 27/28 bid/ask -> NO ask ~73c. Our fair NO = 74.5% (FPI 81.9%). Small +EV by our model, larger by FPI.
- $25.01 -> ~34 contracts -> ~$34 if GB misses. Pays in every GB-miss world, which is when the $226 of GB tickets dies.
- Settles in January, so the bonus is spent before 12/14 but the position runs past it. CHECK in the Kalshi app that the bonus
  can buy a market that settles after the bonus expiry; if not, use Candidate B.

## Candidate B: Kalshi KXNFLGAME-26DEC13BUFGB-BUF (Bills beat Packers, W14 SNF)
- Price 12/3: BUF 58/61c. Our P(BUF) 61.0% (fair line BUF -3.8; DK BUF -3) -> ~0 edge at 61c.
- $25.01 -> ~41 contracts -> ~$41 if BUF wins (settles 12/13, before expiry). A BUF win drops GB to 17.5% and also helps the
  BUF SB / #1-seed tickets (BUF #1 seed 82%), so this is GB-loss insurance that stacks BUF exposure rather than hedging it.

## BEO $17.39 free-bet cash
- Same idea as B at BEO if BUF ML is better than -156 (our 61% fair). Otherwise hold it: the bigger hedges come in M4
  (playoff_hedge_planner.py), when GB/SEA/LAR either clinch or fall out.

## Other W14 games that move Andy's bubble teams (playoff pts swing, + = result shown helps)
- LAR@SF: SF win = GB +10, SEA +13 (Andy holds 5 SEA, 2 LAR tickets). Kalshi SF 66/67c; our P(SF) 61.6% -> SF is ~5c rich on Kalshi.
- NYG@SEA: SEA win = SEA +23 (W 43.7 / L 20.7), GB +6. Kalshi SEA 73/75c; our P(SEA) 67.1% -> SEA ~7c rich; not a buy.
