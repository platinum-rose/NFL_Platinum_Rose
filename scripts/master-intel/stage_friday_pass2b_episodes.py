#!/usr/bin/env python3
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
STG = os.path.join(ROOT, 'data', 'shadow-harness', 'antigravity-staging')

def stage_mu():
    vid = 'Mu7rp2dud08'
    d = {
        "episode_id": f"youtube-{vid}",
        "status": "extracted",
        "transcript_source": "youtube_auto_captions",
        "show": "Warren Sharp",
        "channel": "Warren Sharp",
        "title": "(41-16, 72%) NFL Week 9 Best Bets & Player Props 2026: Bengals-Falcons, Jets-Chiefs",
        "url": f"https://www.youtube.com/watch?v={vid}",
        "published_date": "2026-11-06T12:00:03Z",
        "week": 9,
        "transcript_summary": "Warren Sharp presents his official Best Bet of the Week on Joe Burrow rushing yards over 5.5 (-113 at DK) in Madrid vs Falcons, backed by defensive single-high safety splits. Rich Hribar from Sharp Prop Squad delivers player props on Sam LaPorta over 42.5 rec yards, Gardner Minshew under 200.5 passing yards, and Jonah Coleman over 52.5 rush yards. Referee analyst Joe Gibbs analyzes Alex Kemp (GB@NE lean Green Bay and Over 45.5) and Kyle Sheffers (BUF@MIN lean Minnesota +3.5 home dog with Carson Wentz).",
        "coverage_check": {
            "runtime_seconds": 2152,
            "captions_last_seconds": 2150,
            "coverage_pct": 99.9
        },
        "extracted_picks": [
            {
                "game": "CIN@ATL",
                "team": None,
                "player": "Joe Burrow",
                "market": "rushing_yards",
                "side": "OVER",
                "line": 5.5,
                "price": -113,
                "week": 9,
                "speaker": "Warren Sharp",
                "source_timestamp": 1917,
                "units": None,
                "best_bet": True,
                "rationale": "Best Bet of the Week (41-16 show record). Burrow has cleared 5.5 rushing yards in 5 straight games (double digits in 4 of 5). Falcons play heavy single-high safety/Cover 3, against which Burrow scrambles at a 4.9% rate (3x higher than against two-high shells)."
            },
            {
                "game": "DET@MIA",
                "team": None,
                "player": "Sam LaPorta",
                "market": "receiving_yards",
                "side": "OVER",
                "line": 42.5,
                "price": None,
                "week": 9,
                "speaker": "Rich Hribar",
                "source_timestamp": 827,
                "units": None,
                "best_bet": None,
                "rationale": "Miami defense allows an 88% catch rate to tight ends (30th in yards per target, 32% of catches allowed to TEs). Jared Goff leads league in play-action efficiency, and LaPorta commands a 24% target share on play action with over 2.5 yards per route run."
            },
            {
                "game": "ARI@SEA",
                "team": None,
                "player": "Gardner Minshew",
                "market": "passing_yards",
                "side": "UNDER",
                "line": 200.5,
                "price": None,
                "week": 9,
                "speaker": "Rich Hribar",
                "source_timestamp": 920,
                "units": None,
                "best_bet": None,
                "rationale": "Seattle defense ranks #1 in NFL allowing only 169.1 passing yards per game, and only one QB (Caleb Williams) has reached 200 yards against them. Minshew starting confirmed."
            },
            {
                "game": "DEN@CAR",
                "team": None,
                "player": "Jonah Coleman",
                "market": "rushing_yards",
                "side": "OVER",
                "line": 52.5,
                "price": None,
                "week": 9,
                "speaker": "Rich Hribar",
                "source_timestamp": 1069,
                "units": None,
                "best_bet": None,
                "rationale": "Coleman played 90% of second-half snaps last week (JK Dobbins only 1 snap after halftime). Carolina allows 115 rushing yards per game to RBs (6 RBs have hit this over); Denver run offense faces softest rush defense on their schedule."
            }
        ],
        "leans": [
            {
                "episode": f"youtube-{vid}",
                "source_timestamp": 1388,
                "speaker": "Joe Gibbs",
                "game": "GB@NE",
                "team": "GB",
                "market": "spread",
                "side": "GB",
                "line": 3.0,
                "price": None,
                "rationale": "Lean on Green Bay +3.0 off extended rest. Alex Kemp referee crew calls high rate of automatic 1st downs on 3rd down.",
                "note": "AG flag: Friday injury report ruled out NE key weapons A.J. Brown, Hunter Henry, and TreVeyon Henderson."
            },
            {
                "episode": f"youtube-{vid}",
                "source_timestamp": 1403,
                "speaker": "Joe Gibbs",
                "game": "GB@NE",
                "team": None,
                "market": "total",
                "side": "OVER",
                "line": 45.5,
                "price": None,
                "rationale": "Lean on Over 45.5. Alex Kemp career 16-11 to the Over (60%) in non-conference games."
            },
            {
                "episode": f"youtube-{vid}",
                "source_timestamp": 1596,
                "speaker": "Joe Gibbs",
                "game": "BUF@MIN",
                "team": "MIN",
                "market": "spread",
                "side": "MIN",
                "line": 3.5,
                "price": None,
                "rationale": "Lean on Minnesota +3.5 home dog. Referee Kyle Sheffers is 30-9-3 ATS (60%) on home dogs over the past decade; Vikings are 4-0 SU with Sheffers officiating. Carson Wentz starting for Minnesota."
            }
        ],
        "quote_timestamps": [
            {
                "topic": "Sam LaPorta Prop",
                "timestamp": 827,
                "speaker": "Rich Hribar",
                "quote": "Sam Leaporta over 42 and a half receiving yards"
            },
            {
                "topic": "Joe Burrow Best Bet Price",
                "timestamp": 1917,
                "speaker": "Warren Sharp",
                "quote": "5 and a half minus 13"
            },
            {
                "topic": "Jonah Coleman Prop",
                "timestamp": 1069,
                "speaker": "Rich Hribar",
                "quote": "over Jonah Coleman's rushing yardage against the Carolina Panthers"
            }
        ],
        "analysis_notes": [
            {
                "note": "Warren Sharp Best Bet Burrow Rush Yards: line 5.5, price -113 at DK. Record 41-16 lifetime."
            }
        ]
    }
    with open(os.path.join(STG, f'youtube-{vid}.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, indent=2, ensure_ascii=False)
    print(f'Wrote youtube-{vid}.json')

def stage_bc():
    vid = 'BCjhcmBqSyU'
    d = {
        "episode_id": f"youtube-{vid}",
        "status": "extracted",
        "transcript_source": "youtube_auto_captions",
        "show": "The Action Network — Brandon's Playground",
        "channel": "The Action Network: Sports Betting Picks & Tips",
        "title": "NFL Week 9 Best Bets: Player Props, SGPs & Longshots | Brandon's Playground",
        "url": f"https://www.youtube.com/watch?v={vid}",
        "published_date": "2026-11-06T14:27:48Z",
        "week": 9,
        "transcript_summary": "Brandon Anderson and Matt Moore deliver Week 9 playground bets, player props, escalators, and contest four-square parlay. Brandon bets Jets +10 / +9.5 (luck ranking dog trend); Colston Loveland over 5.5 rec (+122) and TD (+165); Greg Dulcich over 3.5 rec (-120); Jahmyr Gibbs over 3.5 rec (-130); JSN anytime TD (-120); Josh Allen anytime TD (-105). Four-square parlay: Jets +9.5, Seahawks -11.5, Bucs +5.5, Texans -4.5.",
        "coverage_check": {
            "runtime_seconds": 3552,
            "captions_last_seconds": 3530,
            "coverage_pct": 99.4
        },
        "extracted_picks": [
            {
                "game": "NYJ@KC",
                "team": "NYJ",
                "player": None,
                "market": "spread",
                "side": "NYJ",
                "line": 10.0,
                "price": None,
                "week": 9,
                "speaker": "Brandon Anderson",
                "source_timestamp": 573,
                "units": None,
                "best_bet": None,
                "rationale": "Luck rankings system: double-digit underdogs in luck model are 24-2 ATS (83% cover rate). Deserve scores indicate Jets should be 6-2 rather than 2-6.",
                "note": "AG flag: Garrett Wilson ruled OUT Friday."
            },
            {
                "game": "TB@CHI",
                "team": None,
                "player": "Colston Loveland",
                "market": "receptions",
                "side": "OVER",
                "line": 5.5,
                "price": 122,
                "week": 9,
                "speaker": "Brandon Anderson",
                "source_timestamp": 1318,
                "units": None,
                "best_bet": None,
                "rationale": "Over 5.5 receptions at +122. Tampa Bay ranks bottom-10 in fantasy points allowed to tight ends for 4 straight seasons. With Caleb Williams blitzed by Todd Bowles, Loveland is primary hot read and designed target (6+ catches in 5 of last 6 games with Caleb)."
            },
            {
                "game": "TB@CHI",
                "team": None,
                "player": "Colston Loveland",
                "market": "anytime_touchdown",
                "side": "OVER",
                "line": 0.5,
                "price": 165,
                "week": 9,
                "speaker": "Brandon Anderson",
                "source_timestamp": 1334,
                "units": None,
                "best_bet": None,
                "rationale": "Anytime touchdown at +165. Loveland has scored in 4 of his last 6 games with Caleb Williams healthy; Bucs have surrendered touchdowns to tight ends at high rate."
            },
            {
                "game": "DET@MIA",
                "team": None,
                "player": "Greg Dulcich",
                "market": "receptions",
                "side": "OVER",
                "line": 3.5,
                "price": -120,
                "week": 9,
                "speaker": "Brandon Anderson",
                "source_timestamp": 1546,
                "units": None,
                "best_bet": None,
                "rationale": "Over 3.5 catches at -120. Lions defense allows an NFL-high 8.7 catches per game to tight ends (worst in league, 98 yards/game). Dulcich gets 78% of Miami tight end targets and 4+ catches in 4 straight healthy games."
            },
            {
                "game": "DET@MIA",
                "team": None,
                "player": "Jahmyr Gibbs",
                "market": "receptions",
                "side": "OVER",
                "line": 3.5,
                "price": -130,
                "week": 9,
                "speaker": "Brandon Anderson",
                "source_timestamp": 1615,
                "units": None,
                "best_bet": None,
                "rationale": "Over 3.5 catches at -130. Miami allows the most receiving touchdowns and high reception volume to pass-catching backs. Gibbs averages over 5 catches and 45 receiving yards per game."
            },
            {
                "game": "ARI@SEA",
                "team": None,
                "player": "Jaxon Smith-Njigba",
                "market": "anytime_touchdown",
                "side": "OVER",
                "line": 0.5,
                "price": -120,
                "week": 9,
                "speaker": "Brandon Anderson",
                "source_timestamp": 1987,
                "units": None,
                "best_bet": None,
                "rationale": "Anytime touchdown at -120. JSN has 9 touchdowns in 8 games. With Drew Lock starting vs Arizona, JSN dominated Cardinals in previous meeting (9 catches, 155 yards, 3 TDs)."
            },
            {
                "game": "BUF@MIN",
                "team": None,
                "player": "Josh Allen",
                "market": "anytime_touchdown",
                "side": "OVER",
                "line": 0.5,
                "price": -105,
                "week": 9,
                "speaker": "Brandon Anderson",
                "source_timestamp": 2962,
                "units": None,
                "best_bet": None,
                "rationale": "Anytime touchdown at -105. Allen has scored 9 touchdowns in 7 games and accounts for over one-third of Buffalo's rushing touchdowns."
            },
            {
                "game": "TB@CHI",
                "team": "TB",
                "player": None,
                "market": "spread",
                "side": "TB",
                "line": 5.5,
                "price": None,
                "week": 9,
                "speaker": "Brandon Anderson",
                "source_timestamp": 3193,
                "units": None,
                "best_bet": None,
                "rationale": "Included in four-square parlay. Numbers indicate slight value on Bucs catching 5.5 points against Bears."
            },
            {
                "game": "HOU@LAC",
                "team": "HOU",
                "player": None,
                "market": "spread",
                "side": "HOU",
                "line": -4.5,
                "price": None,
                "week": 9,
                "speaker": "Brandon Anderson",
                "source_timestamp": 3206,
                "units": None,
                "best_bet": None,
                "rationale": "Included in four-square parlay. Texans laying 4.5; Chargers offense struggling severely to generate scoring."
            },
            {
                "game": "ARI@SEA",
                "team": "SEA",
                "player": None,
                "market": "spread",
                "side": "SEA",
                "line": -11.5,
                "price": None,
                "week": 9,
                "speaker": "Matt Moore",
                "source_timestamp": 3269,
                "units": None,
                "best_bet": None,
                "rationale": "Official contest play. Backing Seattle laying 11.5; Drew Lock is a capable replacement QB while Arizona transitions to Minshew."
            }
        ],
        "leans": [
            {
                "episode": f"youtube-{vid}",
                "source_timestamp": 3224,
                "speaker": "Brandon Anderson",
                "game": "BUF@MIN",
                "team": "MIN",
                "market": "spread",
                "side": "MIN",
                "line": 3.5,
                "price": None,
                "rationale": "Lean on Vikings +3.5. Model identified ugly underdog value."
            },
            {
                "episode": f"youtube-{vid}",
                "source_timestamp": 3228,
                "speaker": "Brandon Anderson",
                "game": "NYG@PHI",
                "team": "PHI",
                "market": "spread",
                "side": "PHI",
                "line": 3.5,
                "price": None,
                "rationale": "Lean on Eagles +3.5. Model identified ugly home underdog value."
            },
            {
                "episode": f"youtube-{vid}",
                "source_timestamp": 3232,
                "speaker": "Brandon Anderson",
                "game": "LAR@WAS",
                "team": "WAS",
                "market": "spread",
                "side": "WAS",
                "line": 5.5,
                "price": None,
                "rationale": "Lean on Commanders +5.5 vs Rams."
            }
        ],
        "quote_timestamps": [
            {
                "topic": "Jets Pick",
                "timestamp": 573,
                "speaker": "Brandon Anderson",
                "quote": "Jets plus 10, that's the initial bet"
            },
            {
                "topic": "JSN Touchdown Price",
                "timestamp": 1987,
                "speaker": "Brandon Anderson",
                "quote": "JSN touchdown minus 120"
            },
            {
                "topic": "Josh Allen Touchdown Price",
                "timestamp": 2962,
                "speaker": "Brandon Anderson",
                "quote": "Allen touchdown minus 105"
            }
        ],
        "analysis_notes": [
            {
                "note": "DraftKings Four Square Parlay (Brandon Anderson): Jets +9.5, Seahawks -11.5, Bucs +5.5, Texans -4.5 at +1250 odds."
            }
        ]
    }
    with open(os.path.join(STG, f'youtube-{vid}.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, indent=2, ensure_ascii=False)
    print(f'Wrote youtube-{vid}.json')

def stage_ez():
    vid = 'EZOAMBBA8AE'
    d = {
        "episode_id": f"youtube-{vid}",
        "status": "extracted",
        "transcript_source": "youtube_auto_captions",
        "show": "BettingPros — Player Props",
        "channel": "BettingPros",
        "title": "Top 10 NFL Player Props Picks for Week 9 | Prop Bets & TD Scorers (2026)",
        "url": f"https://www.youtube.com/watch?v={vid}",
        "published_date": "2026-11-06T16:47:16Z",
        "week": 9,
        "transcript_summary": "Tara Roberts and Andrew Erickson present their top 10 player props and anytime touchdown selections for Week 9. Props include Mike Washington under 10.5 rush attempts, Ashton Jeanty over 35.5 rec yards, George Pickens over 62.5 rec yards, Justin Jefferson over 77.5 rec yards, Drew Lock under 28.5 pass attempts, Jordan Love over 1.5 passing TDs, Tetairoa McMillan under 5.5 receptions, Ryan Flournoy over 35.5 rec yards, Caleb Douglas over 38.5 rec yards, and D'Andre Swift over 16.5 rush attempts.",
        "coverage_check": {
            "runtime_seconds": 2512,
            "captions_last_seconds": 2490,
            "coverage_pct": 99.1
        },
        "extracted_picks": [
            {
                "game": "LV@SF",
                "kickoff_utc": "2026-11-08T21:25:00.000Z",
                "team": None,
                "player": "Mike Washington",
                "market": "rushing_attempts",
                "side": "UNDER",
                "line": 10.5,
                "price": None,
                "week": 9,
                "speaker": "Tara Roberts",
                "source_timestamp": 129,
                "units": None,
                "best_bet": None,
                "rationale": "Under 10.5 rush attempts. Washington has only cleared this line once all season (last week's game script blowout vs Jets). Clint Kubiak indicated backfield split returning more toward Ashton Jeanty."
            },
            {
                "game": "LV@SF",
                "team": None,
                "player": "Ashton Jeanty",
                "market": "receiving_yards",
                "side": "OVER",
                "line": 35.5,
                "price": None,
                "week": 9,
                "speaker": "Andrew Erickson",
                "source_timestamp": 243,
                "units": None,
                "best_bet": None,
                "rationale": "Over 35.5 receiving yards. Raiders trailing as double-digit road underdog forces heavy checkdown volume to running back."
            },
            {
                "game": "DAL@IND",
                "team": None,
                "player": "George Pickens",
                "market": "receiving_yards",
                "side": "OVER",
                "line": 62.5,
                "price": None,
                "week": 9,
                "speaker": "Tara Roberts",
                "source_timestamp": 480,
                "units": None,
                "best_bet": None,
                "rationale": "Over 62.5 receiving yards. Pickens is the focal point of the passing game against a vulnerable secondary."
            },
            {
                "game": "BUF@MIN",
                "team": None,
                "player": "Justin Jefferson",
                "market": "receiving_yards",
                "side": "OVER",
                "line": 77.5,
                "price": None,
                "week": 9,
                "speaker": "Andrew Erickson",
                "source_timestamp": 645,
                "units": None,
                "best_bet": None,
                "rationale": "Over 77.5 receiving yards. Carson Wentz starting unlocks Jefferson's downfield vertical ceiling against Buffalo."
            },
            {
                "game": "ARI@SEA",
                "team": None,
                "player": "Drew Lock",
                "market": "pass_attempts",
                "side": "UNDER",
                "line": 28.5,
                "price": None,
                "week": 9,
                "speaker": "Tara Roberts",
                "source_timestamp": 722,
                "units": None,
                "best_bet": None,
                "rationale": "Under 28.5 pass attempts. Lock starting post-Darnold news; Seattle projected to play with comfortable lead and lean heavily on run game."
            },
            {
                "game": "GB@NE",
                "team": None,
                "player": "Jordan Love",
                "market": "passing_touchdowns",
                "side": "OVER",
                "line": 1.5,
                "price": None,
                "week": 9,
                "speaker": "Andrew Erickson",
                "source_timestamp": 914,
                "units": None,
                "best_bet": None,
                "rationale": "Over 1.5 passing touchdowns. Love consistently delivers multiple passing scores against opposing secondaries."
            },
            {
                "game": "DEN@CAR",
                "team": None,
                "player": "Tetairoa McMillan",
                "market": "receptions",
                "side": "UNDER",
                "line": 5.5,
                "price": None,
                "week": 9,
                "speaker": "Tara Roberts",
                "source_timestamp": 1122,
                "units": None,
                "best_bet": None,
                "rationale": "Under 5.5 receptions. Denver's perimeter pass coverage severely limits primary wide receiver target efficiency."
            },
            {
                "game": "DAL@IND",
                "team": None,
                "player": "Ryan Flournoy",
                "market": "receiving_yards",
                "side": "OVER",
                "line": 35.5,
                "price": None,
                "week": 9,
                "speaker": "Andrew Erickson",
                "source_timestamp": 1319,
                "units": None,
                "best_bet": None,
                "rationale": "Over 35.5 receiving yards. Expanding route participation in Dallas offense creates value on a modest yardage number."
            },
            {
                "game": "DET@MIA",
                "kickoff_utc": "2026-11-08T18:00:00.000Z",
                "team": None,
                "player": "Caleb Douglas",
                "market": "receiving_yards",
                "side": "OVER",
                "line": 38.5,
                "price": None,
                "week": 9,
                "speaker": "Tara Roberts",
                "source_timestamp": 1529,
                "units": None,
                "best_bet": None,
                "rationale": "Over 38.5 receiving yards. Rookie wide receiver for Miami Dolphins has gone over 38.5 in 3 of 4 games (43+ in all 3). Detroit Lions allow an NFL-worst almost 300 receiving yards per game (96 yards/game to WR1s). High game total at 50.5 with Dolphins trailing will drive heavy pass volume from Malik Willis.",
                "note": "AG flag: Corrected game from NYJ@KC to DET@MIA per Miami Dolphins roster."
            },
            {
                "game": "TB@CHI",
                "team": None,
                "player": "D'Andre Swift",
                "market": "rushing_attempts",
                "side": "OVER",
                "line": 16.5,
                "price": None,
                "week": 9,
                "speaker": "Andrew Erickson",
                "source_timestamp": 1722,
                "units": None,
                "best_bet": None,
                "rationale": "Over 16.5 rush attempts. Chicago controls time of possession and feeds Swift heavy volume to grind out fourth quarters."
            }
        ],
        "leans": [
            {
                "episode": f"youtube-{vid}",
                "source_timestamp": 1895,
                "speaker": "Andrew Erickson",
                "game": "ARI@SEA",
                "team": None,
                "player": "Zach Charbonnet",
                "market": "anytime_touchdown",
                "side": "OVER",
                "line": 0.5,
                "price": 150,
                "rationale": "Anytime touchdown at +150."
            },
            {
                "episode": f"youtube-{vid}",
                "source_timestamp": 2025,
                "speaker": "Tara Roberts",
                "game": "DEN@CAR",
                "team": None,
                "player": "Chuba Hubbard",
                "market": "anytime_touchdown",
                "side": "OVER",
                "line": 0.5,
                "price": None,
                "rationale": "Anytime touchdown."
            },
            {
                "episode": f"youtube-{vid}",
                "source_timestamp": 2080,
                "speaker": "Andrew Erickson",
                "game": "DET@MIA",
                "team": None,
                "player": "Greg Dulcich",
                "market": "anytime_touchdown",
                "side": "OVER",
                "line": 0.5,
                "price": None,
                "rationale": "Anytime touchdown."
            },
            {
                "episode": f"youtube-{vid}",
                "source_timestamp": 2151,
                "speaker": "Tara Roberts",
                "game": "CIN@ATL",
                "team": None,
                "player": "Kyle Pitts",
                "market": "first_touchdown",
                "side": "OVER",
                "line": 0.5,
                "price": 800,
                "rationale": "First Atlanta team touchdown at +800."
            }
        ],
        "quote_timestamps": [
            {
                "topic": "Mike Washington Prop",
                "timestamp": 129,
                "speaker": "Tara Roberts",
                "quote": "Mike Washington under 10 and a half rushing attempts"
            },
            {
                "topic": "Drew Lock Prop",
                "timestamp": 722,
                "speaker": "Tara Roberts",
                "quote": "Drew Lockach under 28 and a half"
            },
            {
                "topic": "Jordan Love Prop",
                "timestamp": 914,
                "speaker": "Andrew Erickson",
                "quote": "Jordan Love on passing touchdowns. One and a half"
            }
        ],
        "analysis_notes": []
    }
    with open(os.path.join(STG, f'youtube-{vid}.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, indent=2, ensure_ascii=False)
    print(f'Wrote youtube-{vid}.json')

def stage_eh():
    vid = 'eHq820lcs8E'
    d = {
        "episode_id": f"youtube-{vid}",
        "status": "extracted",
        "transcript_source": "youtube_auto_captions",
        "show": "The Action Network — The Favorites",
        "channel": "The Action Network: Sports Betting Picks & Tips",
        "title": "NFL Week 9 Betting Preview & Against The Spread Picks! | The Favorites",
        "url": f"https://www.youtube.com/watch?v={vid}",
        "published_date": "2026-11-05T14:29:14Z",
        "week": 9,
        "transcript_summary": "Brandon Kravitz, Kendra Middleton, and John finalize their official five-pick contest card presented by DraftKings: Carolina Panthers +2.5, Arizona Cardinals +11.5, Cincinnati Bengals -3.5, Buffalo Bills -3.5, and New England Patriots -2.5. Notes on injuries: Flagged Patriots -2.5 as A.J. Brown, Hunter Henry, and TreVeyon Henderson were ruled out Friday; flagged Cardinals +11.5 as Bam Knight was ruled out Friday; flagged Bengals -3.5 as Brian Robinson Jr. was ruled out Friday for Atlanta.",
        "coverage_check": {
            "runtime_seconds": 4329,
            "captions_last_seconds": 4347,
            "coverage_pct": 100.4
        },
        "extracted_picks": [
            {
                "game": "DEN@CAR",
                "team": "CAR",
                "player": None,
                "market": "spread",
                "side": "CAR",
                "line": 2.5,
                "price": None,
                "week": 9,
                "speaker": "The Favorites show (Brandon Kravitz & Kendra Middleton; joint contest plays)",
                "source_timestamp": 4305,
                "units": None,
                "best_bet": None,
                "note": "contest play (Action Network Final Five); not called a best bet",
                "rationale": "Official Final Five Contest Play. Backing Carolina +2.5 at home against Denver."
            },
            {
                "game": "ARI@SEA",
                "team": "ARI",
                "player": None,
                "market": "spread",
                "side": "ARI",
                "line": 11.5,
                "price": None,
                "week": 9,
                "speaker": "The Favorites show (Brandon Kravitz & Kendra Middleton; joint contest plays)",
                "source_timestamp": 4307,
                "units": None,
                "best_bet": None,
                "note": "contest play (Action Network Final Five); not called a best bet | AG flag: Arizona RB Bam Knight ruled OUT Friday.",
                "rationale": "Official Final Five Contest Play. Taking double-digit underdog Cardinals +11.5 in contest."
            },
            {
                "game": "CIN@ATL",
                "team": "CIN",
                "player": None,
                "market": "spread",
                "side": "CIN",
                "line": -3.5,
                "price": None,
                "week": 9,
                "speaker": "The Favorites show (Brandon Kravitz & Kendra Middleton; joint contest plays)",
                "source_timestamp": 4308,
                "units": None,
                "best_bet": None,
                "note": "contest play (Action Network Final Five); not called a best bet | AG flag: Atlanta RB Brian Robinson Jr. ruled OUT Friday.",
                "rationale": "Official Final Five Contest Play. Backing Bengals -3.5 in Madrid, Spain against Falcons."
            },
            {
                "game": "BUF@MIN",
                "team": "BUF",
                "player": None,
                "market": "spread",
                "side": "BUF",
                "line": -3.5,
                "price": None,
                "week": 9,
                "speaker": "The Favorites show (Brandon Kravitz & Kendra Middleton; joint contest plays)",
                "source_timestamp": 4302,
                "units": None,
                "best_bet": None,
                "note": "contest play (Action Network Final Five); not called a best bet",
                "rationale": "Official Final Five Contest Play. Laying 3.5 points with Josh Allen and Buffalo on Monday Night Football against Carson Wentz and Minnesota."
            },
            {
                "game": "GB@NE",
                "team": "NE",
                "player": None,
                "market": "spread",
                "side": "NE",
                "line": -2.5,
                "price": None,
                "week": 9,
                "speaker": "The Favorites show (Brandon Kravitz & Kendra Middleton; joint contest plays)",
                "source_timestamp": 4304,
                "units": None,
                "best_bet": None,
                "note": "contest play (Action Network Final Five); not called a best bet | AG flag: Friday injury report ruled out NE key weapons A.J. Brown, Hunter Henry, and TreVeyon Henderson.",
                "rationale": "Official Final Five Contest Play. Taking Patriots -2.5 at home against Green Bay."
            }
        ],
        "leans": [
            {
                "episode": f"youtube-{vid}",
                "source_timestamp": 4287,
                "speaker": "The Favorites show (Brandon Kravitz & Kendra Middleton; joint contest plays)",
                "game": "LAR@WAS",
                "team": "WAS",
                "market": "spread",
                "side": "WAS",
                "line": 5.5,
                "price": None,
                "rationale": "Consensus lean: hosts debated including Washington +5.5 in their final five ('We should have had Washington in here')."
            },
            {
                "episode": f"youtube-{vid}",
                "source_timestamp": 4256,
                "speaker": "The Favorites show (Brandon Kravitz & Kendra Middleton; joint contest plays)",
                "game": "NYJ@KC",
                "team": "NYJ",
                "market": "spread",
                "side": "NYJ",
                "line": 9.5,
                "price": None,
                "rationale": "Debated Jets +9.5 for final five before swapping to Buffalo."
            }
        ],
        "quote_timestamps": [
            {
                "topic": "Final Five Panthers",
                "timestamp": 4305,
                "speaker": "The Favorites show (Brandon Kravitz & Kendra Middleton; joint contest plays)",
                "quote": "Panthers plus 2 and 1/2"
            },
            {
                "topic": "Final Five Cardinals",
                "timestamp": 4307,
                "speaker": "The Favorites show (Brandon Kravitz & Kendra Middleton; joint contest plays)",
                "quote": "Cardinals plus 11 12"
            },
            {
                "topic": "Final Five Bills and Patriots",
                "timestamp": 4302,
                "speaker": "The Favorites show (Brandon Kravitz & Kendra Middleton; joint contest plays)",
                "quote": "the Bills - 3 and 1/2 on Monday night, and the Patriots minus 2 1/2 against the Packers"
            }
        ],
        "analysis_notes": [
            {
                "note": "The Favorites Final Five Contest Card: CAR +2.5, ARI +11.5, CIN -3.5, BUF -3.5, NE -2.5."
            }
        ]
    }
    with open(os.path.join(STG, f'youtube-{vid}.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, indent=2, ensure_ascii=False)
    print(f'Wrote youtube-{vid}.json')

def stage_jr():
    vid = 'jRxxvVGGJBE'
    d = {
        "episode_id": f"youtube-{vid}",
        "status": "extracted",
        "transcript_source": "youtube_auto_captions",
        "show": "Ross Tucker Football Podcast",
        "channel": "Ross Tucker",
        "title": "Greg Cosell's 2026 NFL Week 9 PREVIEW: Part 2 + Jaguars - Ravens REACTION",
        "url": f"https://www.youtube.com/watch?v={vid}",
        "published_date": "2026-11-06T05:00:37Z",
        "week": 9,
        "transcript_summary": "Film preview and Thursday Night Football reaction show with Greg Cosell and Ross Tucker. Zero betting picks or lines given on air. Detailed film analysis on Jaguars' 33-10 win over Ravens, Mike Washington's effectiveness in Colts backfield, Bucs offensive line vs Bears front, and Kirk Cousins' play.",
        "coverage_check": {
            "runtime_seconds": 1709,
            "captions_last_seconds": 1706,
            "coverage_pct": 99.8
        },
        "extracted_picks": [],
        "leans": [],
        "quote_timestamps": [
            {
                "topic": "Film Analysis on Mike Washington",
                "timestamp": 709,
                "speaker": "Greg Cosell",
                "quote": "Mike Washington is a better runner"
            }
        ],
        "analysis_notes": [
            {
                "note": "Film review show — no betting picks made on air. Detailed tape breakdown on Mike Washington, Bucs-Bears lines, and TNF recap."
            }
        ]
    }
    with open(os.path.join(STG, f'youtube-{vid}.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, indent=2, ensure_ascii=False)
    print(f'Wrote youtube-{vid}.json')

def stage_17():
    vid = '17g_BFh2vEY'
    d = {
        "episode_id": f"youtube-{vid}",
        "status": "extracted",
        "transcript_source": "youtube_auto_captions",
        "show": "BettingPros — Sunday Night Football",
        "channel": "BettingPros",
        "title": "NFL Sunday Night Football Bets & Player Props: Buccaneers vs. Bears Picks (Week 9)",
        "url": f"https://www.youtube.com/watch?v={vid}",
        "published_date": "2026-11-06T21:51:03Z",
        "week": 9,
        "transcript_summary": "Sunday Night Football preview for TB@CHI with Tara Roberts and Scott Bogman. Scott Bogman bets Caleb Williams over 21.5 completions (+107) and D'Andre Swift over 65.5 rushing yards (-115). Tara Roberts bets Colston Loveland over 52.5 receiving yards. Bogman takes Tampa Bay +6 to cover (predicts 26-24 Bears); Roberts takes Chicago -6 (predicts 28-20 Bears).",
        "coverage_check": {
            "runtime_seconds": 1566,
            "captions_last_seconds": 1544,
            "coverage_pct": 98.6
        },
        "extracted_picks": [
            {
                "game": "TB@CHI",
                "team": None,
                "player": "Caleb Williams",
                "market": "pass_completions",
                "side": "OVER",
                "line": 21.5,
                "price": 107,
                "week": 9,
                "speaker": "Scott Bogman",
                "source_timestamp": 493,
                "units": None,
                "best_bet": None,
                "rationale": "Over 21.5 pass completions at +107. Williams has completed 22+ in 4 of last 5 games (including 24 at Seattle, 30 at Atlanta, 22 vs NE). High pass volume expected against Tampa Bay run defense."
            },
            {
                "game": "TB@CHI",
                "team": None,
                "player": "Colston Loveland",
                "market": "receiving_yards",
                "side": "OVER",
                "line": 52.5,
                "price": None,
                "week": 9,
                "speaker": "Tara Roberts",
                "source_timestamp": 536,
                "units": None,
                "best_bet": None,
                "rationale": "Over 52.5 receiving yards. Loveland has cleared this line in 4 of his past 5 games (65+ yards in three straight). Tampa Bay has consistently surrendered big yardage games to tight ends."
            },
            {
                "game": "TB@CHI",
                "team": None,
                "player": "D'Andre Swift",
                "market": "rushing_yards",
                "side": "OVER",
                "line": 65.5,
                "price": -115,
                "week": 9,
                "speaker": "Scott Bogman",
                "source_timestamp": 654,
                "units": None,
                "best_bet": None,
                "rationale": "Over 65.5 rushing yards at -115. Chicago leads the NFL in time of possession (over 35 minutes) and feeds Swift heavy second-half carries to close out games."
            },
            {
                "game": "TB@CHI",
                "team": "TB",
                "player": None,
                "market": "spread",
                "side": "TB",
                "line": 6.0,
                "price": None,
                "week": 9,
                "speaker": "Scott Bogman",
                "source_timestamp": 1438,
                "units": None,
                "best_bet": None,
                "rationale": "Score prediction 26-24 Chicago; Tampa Bay covers the 6-point spread in a tight, competitive prime-time game."
            },
            {
                "game": "TB@CHI",
                "team": "CHI",
                "player": None,
                "market": "spread",
                "side": "CHI",
                "line": -6.0,
                "price": None,
                "week": 9,
                "speaker": "Tara Roberts",
                "source_timestamp": 1431,
                "units": None,
                "best_bet": None,
                "rationale": "Score prediction 28-20 Chicago; Bears cover 6 points at home continuing their prime-time surge."
            }
        ],
        "leans": [],
        "quote_timestamps": [
            {
                "topic": "Caleb Williams Completions",
                "timestamp": 493,
                "speaker": "Scott Bogman",
                "quote": "Caleb over 21 and a half and get that plus money at plus 107"
            },
            {
                "topic": "D'Andre Swift Rush Yards",
                "timestamp": 654,
                "speaker": "Scott Bogman",
                "quote": "DeAndre Swift over 65 and a half rushing yards. This one is at minus 115"
            }
        ],
        "analysis_notes": []
    }
    with open(os.path.join(STG, f'youtube-{vid}.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, indent=2, ensure_ascii=False)
    print(f'Wrote youtube-{vid}.json')

if __name__ == '__main__':
    stage_mu()
    stage_bc()
    stage_ez()
    stage_eh()
    stage_jr()
    stage_17()
