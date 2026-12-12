#!/usr/bin/env python3
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
STG = os.path.join(ROOT, 'data', 'shadow-harness', 'antigravity-staging')

def stage_f0():
    vid = 'F0YFKBQRENI'
    d = {
        "episode_id": f"youtube-{vid}",
        "status": "extracted",
        "transcript_source": "youtube_auto_captions",
        "show": "BettingPros — The Daily Juice",
        "channel": "BettingPros",
        "title": "4 BETS BETS for Thursday Night Football: NFL Picks & College Football Predictions",
        "url": f"https://www.youtube.com/watch?v={vid}",
        "published_date": "2026-11-05T06:11:42Z",
        "week": 9,
        "transcript_summary": "Matt Perrault breaks down Thursday Night Football (JAX@BAL) and college football / NHL plays. Perrault lays -9.5 with Jacksonville (-110) on TNF and plays a 6-point teaser pairing JAX -3.5 with SEA -2.5 (post-Darnold news with Drew Lock starting) at -120 for 1.2 units.",
        "coverage_check": {
            "runtime_seconds": 807,
            "captions_last_seconds": 800,
            "coverage_pct": 99.1
        },
        "extracted_picks": [
            {
                "game": "JAX@BAL",
                "team": "JAX",
                "player": None,
                "market": "spread",
                "side": "JAX",
                "line": -9.5,
                "price": -110,
                "week": 9,
                "speaker": "Matt Perrault",
                "source_timestamp": 314,
                "units": 1.0,
                "best_bet": None,
                "rationale": "Ravens starting 3rd-string UConn QB Joe Fagnano with Lamar Jackson and Tyler Huntley on IR; Jacoby Brissett acquired via trade but inactive tonight. Ravens are 2-10 ATS at home since 2025; Trevor Lawrence 10-3 ATS as favorite."
            },
            {
                "game": "JAX@BAL",
                "team": "JAX",
                "player": None,
                "market": "spread",
                "side": "JAX",
                "line": -3.5,
                "price": -120,
                "week": 9,
                "speaker": "Matt Perrault",
                "source_timestamp": 334,
                "units": 1.2,
                "best_bet": None,
                "rationale": "6-point teaser leg teasing Jacksonville from -9.5 down to -3.5, paired with Seattle -2.5 on Sunday for 1.2 units at -120."
            },
            {
                "game": "ARI@SEA",
                "team": "SEA",
                "player": None,
                "market": "spread",
                "side": "SEA",
                "line": -2.5,
                "price": -120,
                "week": 9,
                "speaker": "Matt Perrault",
                "source_timestamp": 465,
                "units": 1.2,
                "best_bet": None,
                "rationale": "6-point teaser leg teasing Seattle from -8.5 down to -2.5 against Arizona. Drew Lock starting post-Darnold news; Macdonald is 5-0 ATS vs Cardinals."
            }
        ],
        "leans": [
            {
                "episode": f"youtube-{vid}",
                "source_timestamp": 295,
                "speaker": "Matt Perrault",
                "game": "JAX@BAL",
                "team": None,
                "market": "total",
                "side": "PASS",
                "line": 39.5,
                "price": None,
                "rationale": "Total has crashed to 39.5; passes on total as too low to bet or tease."
            }
        ],
        "quote_timestamps": [
            {
                "topic": "JAX -9.5 Pick",
                "timestamp": 314,
                "speaker": "Matt Perrault",
                "quote": "I'm going to lay the nine and a half points with the Jacksonville Jaguars"
            },
            {
                "topic": "Drew Lock Starting Post-Darnold News",
                "timestamp": 440,
                "speaker": "Matt Perrault",
                "quote": "Drew Lock is playing"
            },
            {
                "topic": "Teaser Legs",
                "timestamp": 465,
                "speaker": "Matt Perrault",
                "quote": "at minus 120 for 1.2 unit"
            }
        ]
    }
    with open(os.path.join(STG, f'youtube-{vid}.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, indent=2, ensure_ascii=False)
    print(f'Wrote youtube-{vid}.json')

def stage_1w():
    vid = '1WvWNHJbOT0'
    d = {
        "episode_id": f"youtube-{vid}",
        "status": "extracted",
        "transcript_source": "youtube_auto_captions",
        "show": "Sharp or Square",
        "channel": "The Volume",
        "title": "SHARP NFL Week 9 Bets: Giants-Eagles, Packers-Patriots, Jets-Chiefs, Bucs-Bears, Broncos-Panthers",
        "url": f"https://www.youtube.com/watch?v={vid}",
        "published_date": "2026-11-05T18:04:41Z",
        "week": 9,
        "transcript_summary": "Thursday Sharp Calls and Brass Balls show. Simon Hunter and Chad Millman review professional betting syndicate movements. Brass Balls Pick of the Week is Tampa Bay Buccaneers +6.5 against the Chicago Bears. Simon confirms his two biggest confidence bets are Carolina Panthers +3.0 and Seattle Seahawks -8.5. Chad selects Miami Dolphins +7.0 in Sharp vs Square.",
        "coverage_check": {
            "runtime_seconds": 3723,
            "captions_last_seconds": 3700,
            "coverage_pct": 99.4
        },
        "extracted_picks": [
            {
                "game": "TB@CHI",
                "team": "TB",
                "player": None,
                "market": "spread",
                "side": "TB",
                "line": 6.5,
                "price": None,
                "week": 9,
                "speaker": "Simon Hunter + Chad Millman (joint)",
                "source_timestamp": 1444,
                "units": None,
                "best_bet": True,
                "rationale": "Brass Balls Pick of the Week. Market overreacting to Chicago's Monday night blowout; Tampa Bay defense has elite DVOA metrics and is getting 6.5 points at peak Bears hype."
            },
            {
                "game": "DEN@CAR",
                "team": "CAR",
                "player": None,
                "market": "spread",
                "side": "CAR",
                "line": 3.0,
                "price": None,
                "week": 9,
                "speaker": "Simon Hunter",
                "source_timestamp": 3604,
                "units": None,
                "best_bet": True,
                "rationale": "Simon Hunter's biggest confidence bet of the week. Took large position on Carolina at +3.0 as sharp syndicate action bought down the line."
            },
            {
                "game": "ARI@SEA",
                "team": "SEA",
                "player": None,
                "market": "spread",
                "side": "SEA",
                "line": -8.5,
                "price": None,
                "week": 9,
                "speaker": "Simon Hunter",
                "source_timestamp": 3648,
                "units": None,
                "best_bet": True,
                "rationale": "Simon's favorite favorite of the week. Backing Seattle laying 8.5 at home against Arizona; pros heavily backing Seattle post-Darnold injury news."
            },
            {
                "game": "DET@MIA",
                "team": "MIA",
                "player": None,
                "market": "spread",
                "side": "MIA",
                "line": 7.0,
                "price": None,
                "week": 9,
                "speaker": "Chad Millman",
                "source_timestamp": 3658,
                "units": None,
                "best_bet": None,
                "rationale": "Chad Millman's pick in Sharp vs Square contest. Taking Miami +7.0 at home against Detroit."
            }
        ],
        "leans": [
            {
                "episode": f"youtube-{vid}",
                "source_timestamp": 273,
                "speaker": "Simon Hunter",
                "game": "CIN@ATL",
                "team": "ATL",
                "market": "spread",
                "side": "ATL",
                "line": 3.0,
                "price": None,
                "rationale": "Sharp calls intel: pros heavily backing Atlanta at +3 vs Bengals in Madrid."
            },
            {
                "episode": f"youtube-{vid}",
                "source_timestamp": 319,
                "speaker": "Simon Hunter",
                "game": "DAL@IND",
                "team": "IND",
                "market": "spread",
                "side": "IND",
                "line": 5.5,
                "price": None,
                "rationale": "Sharp calls intel: sharp money moved Colts from +6.5 down to +5.5 vs Cowboys."
            },
            {
                "episode": f"youtube-{vid}",
                "source_timestamp": 377,
                "speaker": "Simon Hunter",
                "game": "GB@NE",
                "team": "NE",
                "market": "spread",
                "side": "NE",
                "line": -3.5,
                "price": None,
                "rationale": "Sharp calls intel: two pro syndicates took large positions on Patriots moving line from -2.5 to -3.5."
            },
            {
                "episode": f"youtube-{vid}",
                "source_timestamp": 468,
                "speaker": "Simon Hunter",
                "game": "BUF@MIN",
                "team": "MIN",
                "market": "spread",
                "side": "MIN",
                "line": 3.5,
                "price": None,
                "rationale": "Sharp calls intel: pros backing Vikings +3.5 with Carson Wentz, waiting for potential move to +4.0 or +4.5 by Monday."
            }
        ],
        "quote_timestamps": [
            {
                "topic": "Brass Balls Pick: Buccaneers",
                "timestamp": 1444,
                "speaker": "Chad Millman",
                "quote": "Tampa Bay Buccaneers trading at 6 and a half"
            },
            {
                "topic": "Simon's Confidence Bets",
                "timestamp": 3604,
                "speaker": "Simon Hunter",
                "quote": "Carolina, Seattle, definitely right now as we sit here, those are my two biggest confidence bets."
            },
            {
                "topic": "Chad's Dolphins Pick",
                "timestamp": 3658,
                "speaker": "Chad Millman",
                "quote": "Seven. Seven is publicly and widely available"
            }
        ]
    }
    with open(os.path.join(STG, f'youtube-{vid}.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, indent=2, ensure_ascii=False)
    print(f'Wrote youtube-{vid}.json')

def stage_hd():
    vid = 'hd9zdjvmNUo'
    picks_data = [
        ("JAX@BAL", "JAX", 386, "I'm going to take the Jaguars to win. Predicts 24-16 Jaguars."),
        ("CIN@ATL", "CIN", 542, "I'll take Cincinnati in a pretty close one."),
        ("DEN@CAR", "DEN", 620, "I think I'll take the Broncos to win a close game late."),
        ("DAL@IND", "DAL", 690, "I'll pick the Cowboys to win the game. Predicts 27-17 Cowboys."),
        ("NYJ@KC", "KC", 731, "Chiefs win the game pretty clearly. Pull away late to win."),
        ("DET@MIA", "DET", 839, "I'm going to take the Lions, but I think it's close."),
        ("CLE@NO", "CLE", 1050, "I'll take the Browns to bounce back. Predicts 20-17 Browns."),
        ("NYG@PHI", "NYG", 1073, "Yeah, I'm picking the Giants. Eagles last two 2nd halves really bad."),
        ("LAR@WAS", "LAR", 1137, "Rams are the better team. I think they'll win the game."),
        ("HOU@LAC", "HOU", 1238, "I will take the Houston Texans to win."),
        ("LV@SF", "SF", 1298, "Very tough spot for the Raiders. Give me the Niners."),
        ("GB@NE", "NE", 1352, "I'll take though the Patriots in a awesome close game to pull it out. 28-27."),
        ("ARI@SEA", "SEA", 1425, "I'll take the Seahawks to get it done."),
        ("TB@CHI", "CHI", 1529, "I'll take the Bears, the Bears to win this one."),
        ("BUF@MIN", "BUF", 1590, "Ultimately, I'll take the Bills to figure it out enough that they win.")
    ]

    extracted_picks = []
    for game, team, ts, rat in picks_data:
        extracted_picks.append({
            "game": game,
            "team": team,
            "player": None,
            "market": "pickem_pick",
            "side": team,
            "line": None,
            "price": None,
            "week": 9,
            "speaker": "Ross Tucker",
            "source_timestamp": ts,
            "units": None,
            "best_bet": None,
            "rationale": rat
        })

    d = {
        "episode_id": f"youtube-{vid}",
        "status": "extracted",
        "transcript_source": "youtube_auto_captions",
        "show": "Ross Tucker Football Podcast",
        "channel": "Ross Tucker",
        "title": "2026 NFL Week 9 PICKS!",
        "url": f"https://www.youtube.com/watch?v={vid}",
        "published_date": "2026-11-04T12:08:59Z",
        "week": 9,
        "transcript_summary": "Ross Tucker makes his official straight-up score predictions and pick'em selections for every game on the Week 9 NFL slate.",
        "coverage_check": {
            "runtime_seconds": 1721,
            "captions_last_seconds": 1650,
            "coverage_pct": 95.9
        },
        "extracted_picks": extracted_picks,
        "leans": [],
        "quote_timestamps": [
            {
                "topic": "JAX Pick",
                "timestamp": 386,
                "speaker": "Ross Tucker",
                "quote": "I'm going to take the Jaguars"
            },
            {
                "topic": "Giants Pick",
                "timestamp": 1073,
                "speaker": "Ross Tucker",
                "quote": "Yeah, I'm picking the Giants."
            }
        ]
    }
    with open(os.path.join(STG, f'youtube-{vid}.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, indent=2, ensure_ascii=False)
    print(f'Wrote youtube-{vid}.json')

def stage_0a():
    vid = '0AX1W1o8D2k'
    d = {
        "episode_id": f"youtube-{vid}",
        "status": "extracted",
        "transcript_source": "youtube_auto_captions",
        "show": "Even Money Podcast",
        "channel": "Ross Tucker",
        "title": "2026 NFL Week 9 PROP BETS & PARLAYS",
        "url": f"https://www.youtube.com/watch?v={vid}",
        "published_date": "2026-11-05T15:02:30Z",
        "week": 9,
        "transcript_summary": "Even Money Thursday line-movement recap and prop show with Steve Fezzik and guest Dr. David Chao. Fezzik bets Chargers season win total Under 4.5 (-140). Tucker & Fezzik note 3 points of closing line value on JAX@BAL Under 42.5 moving to 39.5. Dr. Chao notes Ravens roster outside QB is relatively healthy and leans BAL +10.",
        "coverage_check": {
            "runtime_seconds": 1630,
            "captions_last_seconds": 1620,
            "coverage_pct": 99.4
        },
        "extracted_picks": [
            {
                "game": None,
                "team": "LAC",
                "player": None,
                "market": "futures",
                "side": "UNDER",
                "line": 4.5,
                "price": -140,
                "week": 9,
                "speaker": "Steve Fezzik",
                "source_timestamp": 1530,
                "units": None,
                "best_bet": None,
                "rationale": "Season win total prop. Chargers under 4.5 wins at -140; Chargers haven't won a game and would need to go 5-5 to beat the under."
            }
        ],
        "leans": [
            {
                "episode": f"youtube-{vid}",
                "source_timestamp": 1249,
                "speaker": "Dr. David Chao",
                "game": "JAX@BAL",
                "team": "BAL",
                "market": "spread",
                "side": "BAL",
                "line": 10.0,
                "price": None,
                "rationale": "Lean on Ravens +10. Baltimore roster outside quarterback is relatively healthy (Henry, Flowers, upgraded OL); line movement to double digits has moved too far."
            }
        ],
        "quote_timestamps": [
            {
                "topic": "Chargers Win Total Prop",
                "timestamp": 1530,
                "speaker": "Steve Fezzik",
                "quote": "The Chargers under four and a half wins minus 140"
            },
            {
                "topic": "JAX/BAL Line Movement Value",
                "timestamp": 154,
                "speaker": "Ross Tucker",
                "quote": "Steve, it's 39 a half now. Three points of value on the total already."
            }
        ]
    }
    with open(os.path.join(STG, f'youtube-{vid}.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, indent=2, ensure_ascii=False)
    print(f'Wrote youtube-{vid}.json')

if __name__ == '__main__':
    stage_f0()
    stage_1w()
    stage_hd()
    stage_0a()
