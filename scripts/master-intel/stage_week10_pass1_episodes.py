#!/usr/bin/env python3
"""Stage Week 10 Pass 1 episodes into data/shadow-harness/antigravity-staging/

Guardrails:
- $0 spend: zero paid APIs.
- price: null unless a price is SPOKEN. Never fill -110.
- units: record whenever spoken; "best bet" -> best_bet: true.
- line: the number the SPEAKER says, not public/schedule.json. No number spoken -> line null + note.
- speaker: a name only if the transcript names the speaker at that turn;
  Both hosts endorse -> "<show> (both hosts)"; otherwise "<show> (speaker not attributable)".
- Leans in leans[], NOT extracted_picks.
- quote: verbatim substring of captions.
"""
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
STG = os.path.join(ROOT, 'data', 'shadow-harness', 'antigravity-staging')

def stage_t0():
    vid = 'T0GY7nhyhzs'
    d = {
        "episode_id": f"youtube-{vid}",
        "status": "extracted",
        "transcript_source": "youtube_auto_captions",
        "show": "BettingPros — Early Best Bets & Survivor",
        "channel": "BettingPros",
        "title": "Early NFL BEST BETS & Survivor Pool Picks: Week 10 Predictions (2026)",
        "url": f"https://www.youtube.com/watch?v={vid}",
        "published_date": "2026-11-10T20:59:38Z",
        "week": 10,
        "season": 2026,
        "transcript_summary": "Matt Perrault and Pat Fitzmaurice deliver early Week 10 plays and survivor picks. Note: Episode was recorded Monday 11/09 before the MNF Bills-Vikings game and before Tuesday trade deadline moves (Kirk Cousins to MIN, Fernando Mendoza starting for LV, Gardner Minshew to IR / Carson Beck starting for ARI).",
        "coverage_check": {
            "runtime_seconds": 1429,
            "captions_last_seconds": 1409,
            "coverage_pct": 98.6
        },
        "extracted_picks": [
            {
                "game": "LAR@ARI",
                "team": "LAR",
                "player": None,
                "market": "spread",
                "side": "LAR",
                "line": -7.5,
                "price": None,
                "week": 10,
                "speaker": "BettingPros (both hosts)",
                "source_timestamp": 575,
                "units": None,
                "best_bet": None,
                "quote": "laying the seven and a half, seven points on the Rams to beat up on the Cardinals",
                "rationale": "Recorded Monday 11/09 pre-MNF; assumes Gardner Minshew starting for ARI (prior to Minshew elbow IR and rookie Carson Beck starting) and assumes Puka Nacua playing (Nacua doubtful). Rams McVay 10-1 ATS on road vs Cardinals since 2015."
            },
            {
                "game": "JAX@TEN",
                "team": "JAX",
                "player": None,
                "market": "spread",
                "side": "JAX",
                "line": -9.5,
                "price": None,
                "week": 10,
                "speaker": "BettingPros (speaker not attributable)",
                "source_timestamp": 693,
                "units": None,
                "best_bet": None,
                "quote": "under 10, give me Jacksonville",
                "rationale": "Liam Coen 2-0 ATS vs Cam Ward winning by combined 66-10; Jaguars 15-5 ATS in division last 4 seasons; Trevor Lawrence 13-4 ATS last 17 games covering by 11 ppg."
            },
            {
                "game": "SF@DAL",
                "team": "SF",
                "player": None,
                "market": "spread",
                "side": "SF",
                "line": -7.0,
                "price": None,
                "week": 10,
                "speaker": "BettingPros (speaker not attributable)",
                "source_timestamp": 807,
                "units": None,
                "best_bet": None,
                "quote": "backing the 49ers by at least seven points to go and get a W",
                "rationale": "Kyle Shanahan offensive tactician against vulnerable Dallas defense that gave up 30+ points."
            },
            {
                "game": "SF@DAL",
                "team": None,
                "player": None,
                "market": "total",
                "side": "OVER",
                "line": 54.5,
                "price": None,
                "week": 10,
                "speaker": "BettingPros (speaker not attributable)",
                "source_timestamp": 861,
                "units": None,
                "best_bet": None,
                "quote": "Even though it's 54 and a half or 55, it's a big number. I still would go ahead and bet the over",
                "rationale": "Expects 49ers to score heavily against Dallas defense that cannot stop anyone."
            },
            {
                "game": "CAR@NO",
                "team": None,
                "player": None,
                "market": "total",
                "side": "UNDER",
                "line": None,
                "price": None,
                "week": 10,
                "speaker": "BettingPros (both hosts)",
                "source_timestamp": 927,
                "units": None,
                "best_bet": None,
                "note": "line not stated by speaker; reprice before any use",
                "quote": "I'm kind of with you on the under",
                "rationale": "Panthers offensive line banged up; Bryce Young 16-10 to under on road in career, 4-0 to under on road this season. Both offenses having issues."
            }
        ],
        "leans": [
            {
                "episode": f"youtube-{vid}",
                "speaker": "BettingPros (both hosts)",
                "game": "PIT@CIN",
                "team": "CIN",
                "market": "spread",
                "side": "CIN",
                "line": -3.0,
                "quote": "if it goes to three, I like the Bengals to win and cover a three or a three and a half point number",
                "rationale": "Conditional lean to Cincinnati if spread drops to 3.0; hosts like Bengals firepower over Steelers.",
                "source_timestamp": 973
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "BettingPros (speaker not attributable)",
                "game": "JAX@TEN",
                "team": "TEN",
                "market": "spread",
                "side": "TEN",
                "line": 9.5,
                "quote": "certainly not taking the points, but I don't know. It's not one of my favorite bats",
                "rationale": "Pat Fitzmaurice expresses hesitation laying 9.5 against Titans coming off a bye under Robert Saleh.",
                "source_timestamp": 593
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "BettingPros (speaker not attributable)",
                "game": "JAX@TEN",
                "team": "JAX",
                "market": "survivor",
                "side": "JAX",
                "line": None,
                "quote": "I do think the Jaguars are going to beat the Titans",
                "rationale": "Pat Fitzmaurice survivor pool recommendation on Jaguars with extra rest.",
                "source_timestamp": 1048
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "BettingPros (both hosts)",
                "game": "SF@DAL",
                "team": "SF",
                "market": "survivor",
                "side": "SF",
                "line": None,
                "quote": "I might actually put one on on the 49ers over the Cowboys",
                "rationale": "Survivor recommendation for multi-entry pools; hosts do not see Cowboys matching firepower.",
                "source_timestamp": 1072
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "BettingPros (speaker not attributable)",
                "game": "SEA@LV",
                "team": "SEA",
                "market": "survivor",
                "side": "SEA",
                "line": None,
                "quote": "pressure Kirk Cousins up the gut",
                "rationale": "Matt Perrault survivor recommendation. FLAGGED OLD QB: Rationale explicitly assumes Kirk Cousins starting for Raiders; Cousins traded to MIN Tuesday and rookie Fernando Mendoza starting for LV.",
                "source_timestamp": 1116
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "BettingPros (both hosts)",
                "game": "BUF@NYJ",
                "team": "BUF",
                "market": "survivor",
                "side": "BUF",
                "line": None,
                "quote": "anyone who wanted to take the Bills in a Survivor pool",
                "rationale": "Survivor recommendation to back Bills against broken 5-21 Jets squad.",
                "source_timestamp": 1289
            }
        ],
        "quote_timestamps": [
            {
                "topic": "LAR -7.5 Pick",
                "timestamp": 575,
                "speaker": "BettingPros (both hosts)",
                "quote": "laying the seven and a half, seven points on the Rams to beat up on the Cardinals"
            },
            {
                "topic": "JAX -9.5 Pick",
                "timestamp": 693,
                "speaker": "BettingPros (speaker not attributable)",
                "quote": "under 10, give me Jacksonville"
            },
            {
                "topic": "SF -7.0 Pick",
                "timestamp": 807,
                "speaker": "BettingPros (speaker not attributable)",
                "quote": "backing the 49ers by at least seven points to go and get a W"
            },
            {
                "topic": "SF@DAL Over 54.5 Pick",
                "timestamp": 861,
                "speaker": "BettingPros (speaker not attributable)",
                "quote": "Even though it's 54 and a half or 55, it's a big number. I still would go ahead and bet the over"
            },
            {
                "topic": "CAR@NO Under Pick",
                "timestamp": 927,
                "speaker": "BettingPros (both hosts)",
                "quote": "I'm kind of with you on the under"
            },
            {
                "topic": "Flagged Old QB - Kirk Cousins on Raiders",
                "timestamp": 1116,
                "speaker": "BettingPros (speaker not attributable)",
                "quote": "pressure Kirk Cousins up the gut"
            }
        ]
    }
    out_path = os.path.join(STG, f'youtube-{vid}.json')
    json.dump(d, open(out_path, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
    print(f'Wrote {out_path}')


def stage_gp():
    vid = 'gPvvFoj26CY'
    d = {
        "episode_id": f"youtube-{vid}",
        "status": "extracted",
        "transcript_source": "youtube_auto_captions",
        "show": "Even Money Podcast",
        "channel": "Ross Tucker",
        "title": "2026 NFL Week 10 BETS!",
        "url": f"https://www.youtube.com/watch?v={vid}",
        "published_date": "2026-11-10T15:07:49Z",
        "week": 10,
        "season": 2026,
        "transcript_summary": "Ross Tucker and Steve Fezzik deliver Week 10 best bets, spread picks, totals, and teasers. Recorded Tuesday morning 11/10 before the trade deadline; Steve Fezzik notes uncertainty on Kirk Cousins trade and Jonathan Taylor.",
        "coverage_check": {
            "runtime_seconds": 1567,
            "captions_last_seconds": 1564,
            "coverage_pct": 99.8
        },
        "extracted_picks": [
            {
                "game": "WAS@NYG",
                "team": "WAS",
                "player": None,
                "market": "teaser_leg",
                "side": "WAS",
                "line": 8.5,
                "price": None,
                "week": 10,
                "speaker": "Steve Fezzik",
                "source_timestamp": 931,
                "units": 2.0,
                "best_bet": None,
                "quote": "I'll tease Washington. First leg I use. These will be two units",
                "rationale": "6-point teaser leg teasing Washington from +2.5 to +8.5 on Thursday Night Football. Both teams played dead nut unders last week."
            },
            {
                "game": "WAS@NYG",
                "team": "WAS",
                "player": None,
                "market": "teaser_leg",
                "side": "WAS",
                "line": 8.5,
                "price": None,
                "week": 10,
                "speaker": "Ross Tucker",
                "source_timestamp": 941,
                "units": 2.0,
                "best_bet": None,
                "quote": "Washington up to eight and a half",
                "rationale": "6-point teaser leg teasing Washington from +2.5 to +8.5 on Thursday Night Football. Close game where either team can win; first game was a tie."
            },
            {
                "game": "JAX@TEN",
                "team": "TEN",
                "player": None,
                "market": "spread",
                "side": "TEN",
                "line": 10.5,
                "price": None,
                "week": 10,
                "speaker": "Steve Fezzik",
                "source_timestamp": 1044,
                "units": 2.0,
                "best_bet": True,
                "quote": "Titans plus 10 and a half two units is a best bet",
                "rationale": "Best Bet. Winless/near-winless teams off of a bye have been tremendous; expects spirited effort from Tennessee taking double-digit points."
            },
            {
                "game": "JAX@TEN",
                "team": "TEN",
                "player": None,
                "market": "spread",
                "side": "TEN",
                "line": 10.5,
                "price": None,
                "week": 10,
                "speaker": "Ross Tucker",
                "source_timestamp": 1076,
                "units": 2.0,
                "best_bet": True,
                "quote": "Titans plus 10 and a half two units is a best bet",
                "rationale": "Best Bet. Jaguars integrating several new pieces post-trade deadline; Titans offense was improving prior to bye (scored 24 vs CLE, 30+ vs CIN)."
            },
            {
                "game": "HOU@CLE",
                "team": "CLE",
                "player": None,
                "market": "spread",
                "side": "CLE",
                "line": 4.5,
                "price": None,
                "week": 10,
                "speaker": "Ross Tucker",
                "source_timestamp": 1128,
                "units": 1.0,
                "best_bet": None,
                "quote": "give me Cleveland plus 4 and a half. Only one unit on that one",
                "rationale": "Browns pass defense matches up well against Texans pass game; doubts Houston can establish the run on Cleveland at home."
            },
            {
                "game": "BUF@NYJ",
                "team": "BUF",
                "player": None,
                "market": "teaser_leg",
                "side": "BUF",
                "line": -2.5,
                "price": None,
                "week": 10,
                "speaker": "Ross Tucker",
                "source_timestamp": 1253,
                "units": 2.0,
                "best_bet": None,
                "quote": "I'm teasing the Bills minus two and a half",
                "rationale": "6-point teaser leg teasing Buffalo down from -8.5 to -2.5 against Jets. Bills cannot afford to drop game in race for #1 seed."
            },
            {
                "game": "MIA@IND",
                "team": None,
                "player": None,
                "market": "total",
                "side": "UNDER",
                "line": 40.5,
                "price": None,
                "week": 10,
                "speaker": "Steve Fezzik",
                "source_timestamp": 1297,
                "units": 2.0,
                "best_bet": None,
                "quote": "I'm going to play under 40 and a half for two units",
                "rationale": "Colts offensively challenged and fire sale ongoing; Dolphins QB struggling with movements. FLAGGED OLD QB: assumes Malik Willis/old QB before Willis went to IR and Kyle McCord named starter; also assumes Jonathan Taylor would be traded (Taylor remained in IND)."
            },
            {
                "game": "MIA@IND",
                "team": "MIA",
                "player": None,
                "market": "teaser_leg",
                "side": "MIA",
                "line": 8.5,
                "price": None,
                "week": 10,
                "speaker": "Steve Fezzik",
                "source_timestamp": 1302,
                "units": 2.0,
                "best_bet": None,
                "quote": "Dolphins teaser up to eight and a half",
                "rationale": "6-point teaser leg teasing Miami from +2.5 to +8.5."
            },
            {
                "game": "MIA@IND",
                "team": "MIA",
                "player": None,
                "market": "teaser_leg",
                "side": "MIA",
                "line": 8.5,
                "price": None,
                "week": 10,
                "speaker": "Ross Tucker",
                "source_timestamp": 1305,
                "units": 2.0,
                "best_bet": None,
                "quote": "Dolphins teaser up to eight and a half",
                "rationale": "Ross plays Dolphins teaser leg paired with his other Week 10 teasers."
            },
            {
                "game": "CAR@NO",
                "team": "CAR",
                "player": None,
                "market": "teaser_leg",
                "side": "CAR",
                "line": 7.5,
                "price": None,
                "week": 10,
                "speaker": "Steve Fezzik",
                "source_timestamp": 1332,
                "units": 2.0,
                "best_bet": None,
                "quote": "Carolina plus a 7 and a half absolutely goes into my teasers",
                "rationale": "6-point teaser leg teasing Carolina from +1.5 to +7.5. Anticipates close divisional game decided by 3 points."
            },
            {
                "game": "CAR@NO",
                "team": "CAR",
                "player": None,
                "market": "teaser_leg",
                "side": "CAR",
                "line": 7.5,
                "price": None,
                "week": 10,
                "speaker": "Ross Tucker",
                "source_timestamp": 1337,
                "units": 2.0,
                "best_bet": None,
                "quote": "Carolina up to plus 7 and a half",
                "rationale": "Ross's fourth teaser leg, teasing Panthers up over a touchdown in divisional matchup."
            },
            {
                "game": "LAR@ARI",
                "team": None,
                "player": None,
                "market": "total",
                "side": "UNDER",
                "line": 40.5,
                "price": None,
                "week": 10,
                "speaker": "Steve Fezzik",
                "source_timestamp": 1384,
                "units": 2.0,
                "best_bet": None,
                "quote": "I don't see that happening. I'm going to go under for two units",
                "rationale": "Carson Beck starting for Arizona; Rams without Puka Nacua and missing wide receiver firepower."
            },
            {
                "game": "LAR@ARI",
                "team": None,
                "player": None,
                "market": "total",
                "side": "UNDER",
                "line": 40.5,
                "price": None,
                "week": 10,
                "speaker": "Ross Tucker",
                "source_timestamp": 1408,
                "units": 2.0,
                "best_bet": True,
                "quote": "Arizona L under 40.5 two units. That is a good bet, Steve. And it's a best bet",
                "rationale": "Best Bet. Agrees with Fezzik on Under 40.5 for 2 units."
            },
            {
                "game": "SEA@LV",
                "team": "LV",
                "player": None,
                "market": "spread",
                "side": "LV",
                "line": 3.5,
                "price": None,
                "week": 10,
                "speaker": "Steve Fezzik",
                "source_timestamp": 1456,
                "units": 1.0,
                "best_bet": None,
                "quote": "take the Raiders plus the three and a half, one unit",
                "rationale": "Seattle dead nut under team; Drew Lock oblique injury. FLAGGED: Notes nervousness that Kirk Cousins could be traded to MIN by end of day (which occurred, line moving to LV +6.5)."
            },
            {
                "game": "PIT@CIN",
                "team": "PIT",
                "player": None,
                "market": "spread",
                "side": "PIT",
                "line": 3.5,
                "price": None,
                "week": 10,
                "speaker": "Ross Tucker",
                "source_timestamp": 1510,
                "units": 2.0,
                "best_bet": None,
                "quote": "I like the Steelers plus the three and a half. Two units",
                "rationale": "Not buying into Bengals coming off Madrid travel without a bye; Steelers healthy and rested off bye week."
            }
        ],
        "leans": [
            {
                "episode": f"youtube-{vid}",
                "speaker": "Steve Fezzik",
                "game": "WAS@NYG",
                "team": None,
                "market": "total",
                "side": "UNDER",
                "line": 41.5,
                "quote": "I'll tease Washington. First leg I use. These will be two units",
                "rationale": "Gave clients under 43 earlier; leans under 41.5 as both teams played dead nut unders in Week 9.",
                "source_timestamp": 917
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "Steve Fezzik",
                "game": "NE@DET",
                "team": "DET",
                "market": "spread",
                "side": "DET",
                "line": -2.5,
                "quote": "strong lean to the Lions minus the two and a half here",
                "rationale": "Strong lean Lions -2.5 in Munich; Patriots too banged up, NFC North teams dominating outside division.",
                "source_timestamp": 977
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "Ross Tucker",
                "game": "NE@DET",
                "team": "DET",
                "market": "spread",
                "side": "DET",
                "line": -2.5,
                "quote": "I think you're right. I'm going to lean against that as well",
                "rationale": "Leans against Patriots as teaser leg / leans Lions with New England offensive injuries.",
                "source_timestamp": 1001
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "Steve Fezzik",
                "game": "HOU@CLE",
                "team": "CLE",
                "market": "spread",
                "side": "CLE",
                "line": 4.5,
                "quote": "strong lean to Cleveland, but you know, Houston needs every game like blood. Still lean Cleveland",
                "rationale": "Strong lean Cleveland Browns getting 4.5 assuming Deshaun Watson plays.",
                "source_timestamp": 1102
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "Steve Fezzik",
                "game": "KC@ATL",
                "team": "ATL",
                "market": "spread",
                "side": "ATL",
                "line": 3.5,
                "quote": "I'll lean to the Falcons and I will lean over in the dome here",
                "rationale": "Bounceback spot for Atlanta getting 3.5 in dome; leans Over 45.5.",
                "source_timestamp": 1163
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "Ross Tucker",
                "game": "KC@ATL",
                "team": "ATL",
                "market": "spread",
                "side": "ATL",
                "line": 3.5,
                "quote": "just a lean to Atlanta for me as well",
                "rationale": "Leans Atlanta +3.5.",
                "source_timestamp": 1170
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "Steve Fezzik",
                "game": "MIN@GB",
                "team": "MIN",
                "market": "spread",
                "side": "MIN",
                "line": 4.5,
                "quote": "so embarrassing that performance from W. There's nothing wrong with the rest of the team in my opinion. Um, so I'll lean for the Vikings to bounce back and I'll lean to the under",
                "rationale": "FLAGGED: Leans Vikings +4.5 and Under 42.5; predates Kirk Cousins acquisition from LV.",
                "source_timestamp": 1358
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "Ross Tucker",
                "game": "MIN@GB",
                "team": "MIN",
                "market": "spread",
                "side": "MIN",
                "line": 4.5,
                "quote": "Vikings plus four and a half is the lean and the under",
                "rationale": "FLAGGED: Double lean to Vikings +4.5 and Under 42.5; notes Vikings might have a new QB.",
                "source_timestamp": 1365
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "Steve Fezzik",
                "game": "SF@DAL",
                "team": "DAL",
                "market": "spread",
                "side": "DAL",
                "line": 4.5,
                "quote": "Lean Dallas lean over",
                "rationale": "Leans Dallas +4.5 and Over 55.5 in potential shootout.",
                "source_timestamp": 1483
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "Ross Tucker",
                "game": "SF@DAL",
                "team": "DAL",
                "market": "spread",
                "side": "DAL",
                "line": 4.5,
                "quote": "I would agree with both of those",
                "rationale": "Agrees with leans on Dallas +4.5 and Over 55.5.",
                "source_timestamp": 1486
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "Steve Fezzik",
                "game": "LAC@BAL",
                "team": "BAL",
                "market": "spread",
                "side": "BAL",
                "line": -5.5,
                "quote": "five to five and a half lean Ravens",
                "rationale": "Leans Ravens -5.5; considers Chargers worst team in league and Ravens needing game with Brissett.",
                "source_timestamp": 1539
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "Ross Tucker",
                "game": "LAC@BAL",
                "team": None,
                "market": "total",
                "side": "UNDER",
                "line": 38.5,
                "quote": "I will lean to the under. I know it's 38 and a half",
                "rationale": "Leans Under 38.5 on MNF; does not see where points are scored.",
                "source_timestamp": 1542
            }
        ],
        "quote_timestamps": [
            {
                "topic": "WAS +8.5 Teaser Leg (Fezzik)",
                "timestamp": 931,
                "speaker": "Steve Fezzik",
                "quote": "I'll tease Washington. First leg I use. These will be two units"
            },
            {
                "topic": "WAS +8.5 Teaser Leg (Tucker)",
                "timestamp": 941,
                "speaker": "Ross Tucker",
                "quote": "Washington up to eight and a half"
            },
            {
                "topic": "TEN +10.5 Best Bet",
                "timestamp": 1076,
                "speaker": "Ross Tucker",
                "quote": "Titans plus 10 and a half two units is a best bet"
            },
            {
                "topic": "CLE +4.5 Pick",
                "timestamp": 1128,
                "speaker": "Ross Tucker",
                "quote": "give me Cleveland plus 4 and a half. Only one unit on that one"
            },
            {
                "topic": "BUF -2.5 Teaser Leg",
                "timestamp": 1253,
                "speaker": "Ross Tucker",
                "quote": "I'm teasing the Bills minus two and a half"
            },
            {
                "topic": "MIA@IND Under 40.5 Pick",
                "timestamp": 1297,
                "speaker": "Steve Fezzik",
                "quote": "I'm going to play under 40 and a half for two units"
            },
            {
                "topic": "CAR +7.5 Teaser Leg (Fezzik)",
                "timestamp": 1332,
                "speaker": "Steve Fezzik",
                "quote": "Carolina plus a 7 and a half absolutely goes into my teasers"
            },
            {
                "topic": "CAR +7.5 Teaser Leg (Tucker)",
                "timestamp": 1337,
                "speaker": "Ross Tucker",
                "quote": "Carolina up to plus 7 and a half"
            },
            {
                "topic": "LAR@ARI Under 40.5 (Fezzik)",
                "timestamp": 1384,
                "speaker": "Steve Fezzik",
                "quote": "I don't see that happening. I'm going to go under for two units"
            },
            {
                "topic": "LAR@ARI Under 40.5 Best Bet (Tucker)",
                "timestamp": 1408,
                "speaker": "Ross Tucker",
                "quote": "Arizona L under 40.5 two units. That is a good bet, Steve. And it's a best bet"
            },
            {
                "topic": "LV +3.5 Pick",
                "timestamp": 1456,
                "speaker": "Steve Fezzik",
                "quote": "take the Raiders plus the three and a half, one unit"
            },
            {
                "topic": "PIT +3.5 Pick",
                "timestamp": 1510,
                "speaker": "Ross Tucker",
                "quote": "I like the Steelers plus the three and a half. Two units"
            }
        ]
    }
    out_path = os.path.join(STG, f'youtube-{vid}.json')
    json.dump(d, open(out_path, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
    print(f'Wrote {out_path}')


def stage_pl():
    vid = 'pLohunqs7es'
    d = {
        "episode_id": f"youtube-{vid}",
        "status": "extracted",
        "transcript_source": "youtube_auto_captions",
        "show": "Sharp or Square",
        "channel": "Sharp or Square",
        "title": "NFL WEEK 10 BETS: Commanders-Giants, Vikings-Packers, Patriots-Lions, Bills-Jets, 49ers-Cowboys",
        "url": f"https://www.youtube.com/watch?v={vid}",
        "published_date": "2026-11-10T18:57:15Z",
        "week": 10,
        "season": 2026,
        "transcript_summary": "Chad Millman and Simon Hunter deliver early Week 10 bets, Simon Says (Cowboys +4.5), and Chad's Choice (Steelers +3.5). Simon Hunter bets SEA -3.0 early in anticipation of Kirk Cousins trade and rookie Mendoza starting for LV. Chad bets NYG -1.5 on TNF.",
        "coverage_check": {
            "runtime_seconds": 3820,
            "captions_last_seconds": 3810,
            "coverage_pct": 99.7
        },
        "extracted_picks": [
            {
                "game": "WAS@NYG",
                "team": "NYG",
                "player": None,
                "market": "spread",
                "side": "NYG",
                "line": -1.5,
                "price": None,
                "week": 10,
                "speaker": "Chad Millman",
                "source_timestamp": 361,
                "units": None,
                "best_bet": None,
                "quote": "I will say I bet the Giants at minus one and a half",
                "rationale": "Coaching mismatch on a short week; Giants statistically better team and can run the ball in expected rain; J.J. McCarthy expected to play."
            },
            {
                "game": "NE@DET",
                "team": "DET",
                "player": None,
                "market": "spread",
                "side": "DET",
                "line": -2.5,
                "price": None,
                "week": 10,
                "speaker": "Sharp or Square (both hosts)",
                "source_timestamp": 556,
                "units": None,
                "best_bet": None,
                "quote": "I did play the Lions at minus two and a half",
                "rationale": "Both hosts bet DET -2.5 in Munich. Lions defense top-10 in EPA/play and scoring defense since bye; Patriots defense surrendered 45 points at home to Packers; Drake Maye threw 3 INTs."
            },
            {
                "game": "SF@DAL",
                "team": "DAL",
                "player": None,
                "market": "spread",
                "side": "DAL",
                "line": 4.5,
                "price": None,
                "week": 10,
                "speaker": "Simon Hunter",
                "source_timestamp": 1067,
                "units": None,
                "best_bet": True,
                "quote": "Give me the Cowboys plus 4 and a half",
                "rationale": "Simon Says Official Best Bet of the Week. Market overreacting to 49ers blowout win vs Raiders (5 turnovers); Cowboys resilient home dog; Dak covers big numbers."
            },
            {
                "game": "PIT@CIN",
                "team": "PIT",
                "player": None,
                "market": "spread",
                "side": "PIT",
                "line": 3.5,
                "price": None,
                "week": 10,
                "speaker": "Chad Millman",
                "source_timestamp": 3778,
                "units": None,
                "best_bet": True,
                "quote": "Chad's choice, make no mistake about it, it's going to be the Pittsburgh Steelers plus three and a half",
                "rationale": "Chad's Choice Official Best Bet of the Week (endorsed by Simon). Bengals returning from Madrid without a bye facing Steelers well-rested off a bye."
            },
            {
                "game": "LAC@BAL",
                "team": "BAL",
                "player": None,
                "market": "spread",
                "side": "BAL",
                "line": -5.5,
                "price": None,
                "week": 10,
                "speaker": "Sharp or Square (both hosts)",
                "source_timestamp": 3689,
                "units": None,
                "best_bet": None,
                "quote": "at minus three minus three and a half on the Ravens and now it's five and a half",
                "rationale": "Simon bet BAL -3.0/-3.5 early and re-endorses up to -5.5. Chargers misread by markets all season; Herbert finger injury; Ravens stabilizing interior with Jurgens and Brissett at QB."
            },
            {
                "game": "SEA@LV",
                "team": "SEA",
                "player": None,
                "market": "spread",
                "side": "SEA",
                "line": -3.0,
                "price": None,
                "week": 10,
                "speaker": "Simon Hunter",
                "source_timestamp": 3286,
                "units": None,
                "best_bet": None,
                "quote": "immediately bet the minus three",
                "rationale": "Simon bet Seattle -3.0 early (would still bet -3.5) anticipating Kirk Cousins being traded to Minnesota and rookie Fernando Mendoza starting against Mike Macdonald defense."
            }
        ],
        "leans": [
            {
                "episode": f"youtube-{vid}",
                "speaker": "Simon Hunter",
                "game": "WAS@NYG",
                "team": "NYG",
                "market": "spread",
                "side": "NYG",
                "line": -2.5,
                "quote": "tough time where this was Sunday, I would be all over the commanders, but this just feels like another, you talk the public is on a nice run here",
                "rationale": "Simon leans public/Giants in prime time; finds it hard to back depleted Commanders without Terry McLaurin.",
                "source_timestamp": 455
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "Sharp or Square (both hosts)",
                "game": "HOU@CLE",
                "team": "CLE",
                "market": "spread",
                "side": "CLE",
                "line": 4.5,
                "quote": "anything above three was going to be an auto play on Cleveland here",
                "rationale": "Contest / lean play on Cleveland +4.5; Chad waiting to see if line hits 5.0, Simon notes auto-play in contest above 3.0.",
                "source_timestamp": 859
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "Sharp or Square (both hosts)",
                "game": "KC@ATL",
                "team": "ATL",
                "market": "spread",
                "side": "ATL",
                "line": 3.5,
                "quote": "Chad's choice, Atlanta Falcons. I'm going to be on the team that just against the team that just blew someone out",
                "rationale": "Chad's initial choice before switching to PIT; Simon agrees fade Mahomes as road favorite of 3.5, but hesitates on Falcons travel without bye.",
                "source_timestamp": 2873
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "Simon Hunter",
                "game": "CAR@NO",
                "team": "CAR",
                "market": "teaser_leg",
                "side": "CAR",
                "line": 7.5,
                "quote": "maybe I'll just take the safe route, just tease the Panthers up seven and a half",
                "rationale": "Simon considers safe route teaser on Panthers up to +7.5 in competitive divisional game, but stays away from side.",
                "source_timestamp": 2795
            }
        ],
        "quote_timestamps": [
            {
                "topic": "WAS@NYG NYG -1.5 Pick",
                "timestamp": 361,
                "speaker": "Chad Millman",
                "quote": "I will say I bet the Giants at minus one and a half"
            },
            {
                "topic": "NE@DET DET -2.5 Pick (Chad)",
                "timestamp": 556,
                "speaker": "Chad Millman",
                "quote": "I did play the Lions at minus two and a half"
            },
            {
                "topic": "NE@DET DET -2.5 Pick (Simon)",
                "timestamp": 560,
                "speaker": "Simon Hunter",
                "quote": "Yeah, so did I"
            },
            {
                "topic": "SF@DAL Simon Says DAL +4.5",
                "timestamp": 1067,
                "speaker": "Simon Hunter",
                "quote": "Give me the Cowboys plus 4 and a half"
            },
            {
                "topic": "SF@DAL Simon Says Verification",
                "timestamp": 1236,
                "speaker": "Chad Millman",
                "quote": "Simon says this week Dallas Cowboys 4 and a half"
            },
            {
                "topic": "PIT@CIN Chad's Choice Switch",
                "timestamp": 3662,
                "speaker": "Chad Millman",
                "quote": "Chad's choice. Pittsburgh Steelers making making a change"
            },
            {
                "topic": "PIT@CIN Chad's Choice Official",
                "timestamp": 3778,
                "speaker": "Chad Millman",
                "quote": "Chad's choice, make no mistake about it, it's going to be the Pittsburgh Steelers plus three and a half"
            },
            {
                "topic": "PIT@CIN Simon Endorsement",
                "timestamp": 3624,
                "speaker": "Simon Hunter",
                "quote": "Chad's choice plus three Steelers"
            },
            {
                "topic": "LAC@BAL Line Movement & Bet",
                "timestamp": 3689,
                "speaker": "Simon Hunter",
                "quote": "at minus three minus three and a half on the Ravens and now it's five and a half"
            },
            {
                "topic": "LAC@BAL Re-bet under 6",
                "timestamp": 3754,
                "speaker": "Simon Hunter",
                "quote": "if it's still below six, I'll still bet it here"
            },
            {
                "topic": "SEA@LV SEA -3.0 Early Bet",
                "timestamp": 3286,
                "speaker": "Simon Hunter",
                "quote": "immediately bet the minus three"
            },
            {
                "topic": "SEA@LV SEA -3.5 Follow-up",
                "timestamp": 3292,
                "speaker": "Simon Hunter",
                "quote": "Now it's up to minus three and a half. I'd still bet it"
            }
        ]
    }
    out_path = os.path.join(STG, f'youtube-{vid}.json')
    json.dump(d, open(out_path, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
    print(f'Wrote {out_path}')


def stage_ds():
    vid = '-_DSqkusksQ'
    d = {
        "episode_id": f"youtube-{vid}",
        "status": "extracted",
        "transcript_source": "youtube_auto_captions",
        "show": "The Action Network Podcast — Futures Watch",
        "channel": "The Action Network",
        "title": "NFL Trade Deadline REACTIONS: NFL Futures To Bet NOW!",
        "url": f"https://www.youtube.com/watch?v={vid}",
        "published_date": "2026-11-11T00:05:24Z",
        "week": 10,
        "season": 2026,
        "transcript_summary": "Brandon Kravitz and Brandon Anderson analyze the post-trade deadline NFL landscape, market movers, awards futures, and division finish escalators. Recorded Tuesday afternoon 11/10 post-trade deadline.",
        "coverage_check": {
            "runtime_seconds": 4127,
            "captions_last_seconds": 4105,
            "coverage_pct": 99.5
        },
        "extracted_picks": [
            {
                "game": "PIT@CIN",
                "team": "PIT",
                "player": None,
                "market": "spread",
                "side": "PIT",
                "line": 3.5,
                "price": None,
                "week": 10,
                "speaker": "Brandon Kravitz",
                "source_timestamp": 4068,
                "units": None,
                "best_bet": None,
                "quote": "Already bet the Steelers plus three and a half",
                "rationale": "Already bet Steelers +3.5. Bengals returning from Spain with no rest facing Steelers off a bye. Tough spot for Cincinnati; series split 3 of last 4 years."
            },
            {
                "game": None,
                "team": "NYJ",
                "player": "David Bailey",
                "market": "droy",
                "side": "OVER",
                "line": None,
                "price": 260,
                "week": 10,
                "speaker": "Brandon Anderson",
                "source_timestamp": 2014,
                "units": None,
                "best_bet": None,
                "quote": "I think David Bailey is going to win rookie of the year for them. I like him at plus 260",
                "rationale": "Official DROY future recommendation. 7.5 sacks through 9 games (15-sack pace) and leads NFL with 5 forced fumbles. Voters reward splash plays and turnover production over down-to-down consistency."
            },
            {
                "game": None,
                "team": "LV",
                "player": None,
                "market": "win_total",
                "side": "UNDER",
                "line": 7.5,
                "price": 100,
                "week": 10,
                "speaker": "Brandon Anderson",
                "source_timestamp": 2271,
                "units": None,
                "best_bet": None,
                "quote": "I like Raiders under seven and a half. Just even odds Raiders under",
                "rationale": "Official season win total future recommendation. Raiders defense allowed 30+ points in 6 straight games; 1-5 since hot start; rookie Fernando Mendoza taking over at QB against difficult closing schedule."
            },
            {
                "game": None,
                "team": "CAR / LV / CLE",
                "player": None,
                "market": "make_playoffs",
                "side": "NO",
                "line": None,
                "price": -105,
                "week": 10,
                "speaker": "Brandon Anderson",
                "source_timestamp": 2816,
                "units": None,
                "best_bet": None,
                "quote": "Panthers, Raiders, Browns, all to miss the playoffs. It's basically even odds. It's minus 105",
                "rationale": "Official 3-team playoff miss combo at -105. Panthers have depleted OL and secondary; Raiders turning to rookie QB; Browns face difficult AFC wild card math. Models project 70% probability to miss."
            },
            {
                "game": None,
                "team": "BAL",
                "player": None,
                "market": "division_finish",
                "side": "3rd place",
                "line": None,
                "price": 240,
                "week": 10,
                "speaker": "Brandon Anderson",
                "source_timestamp": 2408,
                "units": None,
                "best_bet": None,
                "quote": "Third in the division is plus 240. Second in the division is plus 650",
                "rationale": "Official division finish escalator on Ravens (3rd place +240, 2nd place +650). Ravens acquired Brissett and interior OL; final 4 games all in-division (PIT twice, CLE, CIN) with chance of Lamar Jackson returning."
            }
        ],
        "leans": [
            {
                "episode": f"youtube-{vid}",
                "speaker": "Brandon Anderson",
                "game": None,
                "team": "MIN",
                "market": "division_winner",
                "side": "MIN",
                "line": None,
                "quote": "Buy or sell Minnesota as a reby of the NFC North at top the standings plus 285",
                "rationale": "Buy or sell discussion on Vikings to win NFC North at +285 post-Kirk Cousins trade; optimistic on Cousins stability but cautious on NFC North division race.",
                "source_timestamp": 193
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "Brandon Anderson",
                "game": None,
                "team": "GB",
                "market": "mvp",
                "side": "Jordan Love",
                "line": None,
                "quote": "Jordan Love went from 25 to1 to win MVP 7 days ago to plus 650. Buy or sell",
                "rationale": "Sells Jordan Love MVP at +650 after one big game vs Patriots; warns against buying stock at peak.",
                "source_timestamp": 1087
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "Brandon Anderson",
                "game": None,
                "team": "ARI",
                "market": "oroy",
                "side": "Carson Beck",
                "line": None,
                "quote": "Carson Beck, by the way, 18 to1 to win offensive rookie of the year",
                "rationale": "Fades Carson Beck OROY at 18/1; no historical precedent for midseason quarterback replacement winning OROY on non-playoff team.",
                "source_timestamp": 1795
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "Brandon Anderson",
                "game": None,
                "team": "WAS",
                "market": "division_winner",
                "side": "WAS",
                "line": None,
                "quote": "If you like them there, they're 10 to one to win the division",
                "rationale": "Conditional look on Commanders NFC East 10/1 if they can defeat Giants on Thursday night.",
                "source_timestamp": 2077
            },
            {
                "episode": f"youtube-{vid}",
                "speaker": "Brandon Anderson",
                "game": "WAS@NYG",
                "team": "WAS",
                "market": "rushing_yards",
                "side": "UNDER",
                "line": None,
                "quote": "Jane Daniels not running as much. I'll be looking maybe at rushing unders for him",
                "rationale": "Looks ahead to Jayden Daniels rushing unders going forward as running volume decreases.",
                "source_timestamp": 2093
            }
        ],
        "quote_timestamps": [
            {
                "topic": "PIT +3.5 Pick (Kravitz)",
                "timestamp": 4068,
                "speaker": "Brandon Kravitz",
                "quote": "Already bet the Steelers plus three and a half"
            },
            {
                "topic": "David Bailey DROY +260 (Anderson)",
                "timestamp": 2014,
                "speaker": "Brandon Anderson",
                "quote": "I think David Bailey is going to win rookie of the year for them. I like him at plus 260"
            },
            {
                "topic": "LV Under 7.5 Wins +100 (Anderson)",
                "timestamp": 2271,
                "speaker": "Brandon Anderson",
                "quote": "I like Raiders under seven and a half. Just even odds Raiders under"
            },
            {
                "topic": "Miss Playoffs Combo -105 (Anderson)",
                "timestamp": 2816,
                "speaker": "Brandon Anderson",
                "quote": "Panthers, Raiders, Browns, all to miss the playoffs. It's basically even odds. It's minus 105"
            },
            {
                "topic": "Ravens Division Escalator (Anderson)",
                "timestamp": 2408,
                "speaker": "Brandon Anderson",
                "quote": "Third in the division is plus 240. Second in the division is plus 650"
            }
        ]
    }
    out_path = os.path.join(STG, f'youtube-{vid}.json')
    json.dump(d, open(out_path, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
    print(f'Wrote {out_path}')


if __name__ == '__main__':
    stage_t0()
    stage_gp()
    stage_pl()
    stage_ds()
    print('All 4 Week 10 Pass 1 episodes staged.')
