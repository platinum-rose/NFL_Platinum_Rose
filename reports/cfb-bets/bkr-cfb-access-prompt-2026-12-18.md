# Prompt for a parallel session: reading Bookmaker (BKR) college-football lines (written 2026-12-18 ~6:15 PM PT, Claude Team 2)

```text
You need Bookmaker (BKR) college-football lines for the CFB bets lane in E:\dev\projects\NFL_Dashboard. Read-only: never click a line, add to a bet slip, place/confirm anything, change account settings or sign out.

Where BKR lives: Andy's dedicated BKR capture Chrome on his Windows machine, CDP port 9222 (profile .chrome-bkr). Andy signed it in at 6:00 PM PT 12/18. You reach it ONLY from Windows via Desktop Commander start_process (device_bash runs in a VM and cannot see 127.0.0.1:9222; the built-in/cloud browsers are not signed in to BKR). If a page shows be.bookmaker.eu/front/login, stop and ask Andy to sign in to that window; never type a password.

Do not disturb the NFL pipeline: before using 9222, check no BKR scrape is running (Get-Process node + scratch\w15-bkr-watch-fri.log; the 12/18 NFL scrape finished 6:09 PM, "scrape exit=0"). Do NOT navigate the existing tab; open your OWN new tab and close only that tab when done. Never call browser.close().

Steps (Windows, repo root):
1. Write scratch\cfb_bkr_text.cjs (CommonJS) using the repo's playwright: const { chromium } = require('playwright'); browser = await chromium.connectOverCDP('http://127.0.0.1:9222'); ctx = browser.contexts()[0]; page = await ctx.newPage().
2. Navigate to the BKR football section. The NFL board is https://be.bookmaker.eu/sportsbook/category/sport/EA5AE3D9-5311-41DE-BB4E-FF45F149AC86/seclvlcat/2E932AEA-D1A5-4962-957F-DF88D5714FF2 (saved in data\generated\props\diagnostics\bkr-nfl-board-url.json). College football is a sibling category under the same sport id: load the sport page or the NFL board, list the left-nav/category links (page.$$eval('a', ...) for href + text), and pick the one labelled College Football / NCAAF (bowls/CFP). Save the CFB URL to data\cfb-bets\books\bkr-cfb-board-url.json for next time.
3. On the CFB lines page wait for the game rows to render (~5-8 s; scroll to the bottom once so lazy rows load), then save the full rendered text: fs.writeFileSync('data/cfb-bets/books/bkr-<YYYYMMDD-HHMM>pt.txt', await page.innerText('body')) (PT stamp). Then await page.close().
4. Parse + best number: node scripts\cfb-bets\cfb-book-prices.mjs --from <d1> --to <d2> --fair data\cfb-bets\fair-<tag>.json --cfbd data\cfb-bets\cfbd-<tag>.json --bkr data\cfb-bets\books\bkr-<stamp>.txt  -> reports\cfb-bets\best-number-latest.md. This is the FIRST live BKR capture for this parser: verify several games' spread/total/ML against the saved text by eye before using the S14 edge vs BKR.
5. Commit only your named files with a temp index (never git add -A; the main index is dirty from other lanes; Andy pushes). Saved text files are fine to commit (no account data); do not commit screenshots.

Report: the CFB URL found, games parsed vs on the page, any parse misses, and the S14 edges vs BKR.
```
