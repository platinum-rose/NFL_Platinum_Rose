# Claude Team 2: lean sync + W14 lanes (START HERE)
Written Mon 2026-12-07 ~2:00 PM PT by Claude Team 1 for Claude Team 2 (separate account, desktop chat). Covers NFL W14 prep and NCAA development.

## Why
Team 2's W13 work ran as one chat from Sat 12/5 4:55 PM to Mon 12/7 (and planned to continue past MNF); the Sat chat closed at ~80 calls. Every call re-sends the whole chat on top of ~150k tokens of standing context, so long chats are the burn. Team 1 runs one goal per chat and is no longer burning. Same rules now bind both teams, both repos.

## The rules (both repos: CLAUDE.md "Lean Session Rules", top section only)
- One lane per chat. New chat at a milestone, ~60 tool calls, ~100k conversation tokens, or the end of the day, whichever first. Never carry a chat across days or lanes.
- Orient from `STATE.md` + `git log -3 --oneline` only. Never read `HANDOFF.md` (auto-generated dirty-file list), never run a full `git status`, never read files over ~5 KB whole.
- Cap output (`| tail -n 40`, `scripts/quiet.sh` for build.py / roster vet). Browser work: capture scripts first, text extraction not screenshots, own short chat.
- Close: rewrite `STATE.md` (max 40 lines) and give Andy the next paste-in prompt. No new dated START-HERE files, no new project docs, rare memory writes.

## NFL W14 lanes (one chat each, in order; W14 cards wait until W13 is wrapped and W14 is ingested)
0. **Tonight:** finish MNF settlement in the current chat (STATE NEXT #1), rewrite STATE.md, then CLOSE that chat.
1. Tue 12/8 — W13 post-mortem: `postmortem.py --week 13 --fetch`, scorecard, finalize `reports/bets/2026-w13-closeout-draft.md`; Andy picks up to 3 R13 rules + R11-1 wording. Antigravity sweep #1 prompt (Tue).
2. Wed 12/9 — W14 ingest: ESPN rosters + `roster:vet --strict`, Wednesday cadence, fair-line model (FTN EPA/play, HFA 1.5), futures W14 hedge flag (playoff odds engine M2).
3. Wed/Thu — captures (browser lane): BKR/BEO/OddsPapi refresh, SC W14 lines, pools card + picks.
4. Thu 12/10 — TNF card + ticket logging. TNF settlement = a new chat Thu night/Fri.
5. Fri — injury report, SC five; Antigravity sweep #2 prompt.
6. Sat — intel sweep + Master Intel / SC report builds (heavy; quiet.sh).
7. Sat/Sun — Sunday card + ticket logging. Mon AM settlement and MNF settlement = separate chats.

## NCAA (separate chats; never mixed with NFL)
Repo `E:\dev\projects\NCAA_Dashboard\ncaa-basketball-dashboard`, branch `alpha`. `STATE.md` (new 12/7) holds state, decisions and the queue: verify S139 tasks, then S140 grader + weekly report, bkr vs bkr_public, totals, Torvik from 12/9 20:45 PT. Andy commits/pushes and runs `npm test` on Windows.

## Resume prompts (paste one per new chat)
NFL:
```
Resume NFL_Dashboard as Claude Team 2. Repo E:\dev\projects\NFL_Dashboard (device_bash: $HOME/mnt/dev/projects/NFL_Dashboard). Read only CLAUDE.md "Lean Session Rules" (top section) and STATE.md, then git log -3 --oneline. This chat's one lane: <LANE from handoffs/2026-12-07-1400-team2-lean-sync-w14-START-HERE.md>. Load other files only when the lane needs them, by section. Stop at the lane's milestone, ~60 tool calls or end of day: rewrite STATE.md and give me the next paste-in prompt.
```
NCAA:
```
Resume Platinum Rose NCAA as Claude Team 2. Repo E:\dev\projects\NCAA_Dashboard\ncaa-basketball-dashboard (device_bash: $HOME/mnt/dev/projects/NCAA_Dashboard/ncaa-basketball-dashboard), branch alpha. Read only CLAUDE.md "Lean Session Rules" (top section) and STATE.md, then git log -3 --oneline. Do the daily check, then this chat's one goal: <S140 grader + weekly report | other STATE NEXT item>. Stop at the milestone, ~60 tool calls or end of day: rewrite STATE.md, write .git/COMMIT_MSG_<name>.txt for me, and give me the next paste-in prompt.
```

## Team 2 account housekeeping (Andy, in that account)
- Its claude.ai project: keep docs to a handful (archive old dated handoffs); each doc or memory write reloads context for every chat there.
- Run `explain-usage` at the start of one fresh chat and again near call 30 to get a baseline.
