# W13 Sunday + MNF card — Claude Team 2 (H2C2), built Sat 12/5 ~4:50 PM PT; refreshed ~8:30 PM PT

Inputs: BKR 13/13 2:56 PM, BEO 13/13 2:28 PM (Props Builder has SF@NYG rows), DKP 11,750 rows, fair-lines-w13-fri1205.json (weather NOT in model), Pass 3 157 picks, props intel 140, weather venue json. Proposals = wide menu; rules (R11-1, R12-x) grade official placed tickets only.

## Gate (reference only, run did not stop)
**8:30 PM rebuild: RED 1, S2 only.** BEO per-game boards are still thin for SF@NYG (84 rows) and DAL@SEA (98 rows), with no ATD markets. The full props are in the BEO Props Builder, which the cron doesn't read. Queue builder fix: the BEO cron names evening files by UTC date (`-2026-12-06-`), so the builder now takes the newest of `--date` / `--date`+1 (it had been reading the 2:28 PM boards).
Sat gate RED 9: S1/S2 (splits missing all 13 games; context-only per S13; AN primer refreshed 154 trends/30 systems), Q3 FTN 269h, E2 Grok 0 CSV, E6 transcripts=0 (Pass 3 digest is in), E9 3 pending, E10 27/37, M-news/M-qb (resolved below).

## QBs / roster gate
- **SF: Purdy rejoined the team Sat in NJ, reported starter** (Yahoo/multiple; Q personal, ankle cleared Fri). Mac Jones Q ankle. Fair line already assumed Purdy.
- CIN: Burrow Q (ankle, left Fri practice early); Taylor confident. Highest-risk leg on live #742743614 (CIN ML).
- ATL: Penix Q (back, DNP Fri); no Sat update found. Avoid ATL passing props; supports DET@ATL Under.
- NOT_FOUND names: Tank Dell = HOU WR (active since Oct return; missing from roster map), "Keelan Black" = Kaelon Black SF RB, Ollie Gordon II MIA RB, Travis Etienne Jr. NO RB (GB@NO tag correct) - suffix/spelling misses. Jordan Addison MIN = known roster_vet gap.
- BKR "unknown" 652 rows = game specials (score first/last, odd/even, TD/FG by quarter; odds null). **BKR has not posted Sunday ATD/FTD markets** (only DAL@SEA, 23 rows) - not a parser bug; recapture Sun AM.

## Model vs BKR (home line; edge = BKR - fair)
| Game | PT | BKR | Fair | Edge | Tot BKR/Fair | Model | Pass 3 / experts |
|---|---|---|---|---|---|---|---|
| MIA@DEN | 1:05 | DEN -17 | -13.3 | **MIA 3.7** | 36 / 38.6 | MIA | DEN -16.5 x2 (dissent) |
| JAX@CHI | 10:00 | CHI -3 | 0.0 | **JAX 3.0** | 43.5 / 44.9 (wx under) | JAX | JAX x4 |
| CAR@MIN | 1:25 | MIN -7 | -4.3 | **CAR 2.7** | 45 / 44.2 | CAR | CAR x3 |
| LAC@TB | 10:00 | TB -6 | -8.1 | TB 2.1 | 41.5 / 42.5 | TB | TB -6.5 |
| PHI@ARI | 1:05 | ARI +4 | +2.4 | ARI 1.6 | 38 / 40.5 | ARI | ARI +4.5 |
| WAS@TEN | 10:00 | TEN +3.5 | +5.1 | WAS 1.6 | 42.5 / 44.7 (storms) | WAS | TEN 7-2 (dissent) |
| HOU@PIT | SNF 5:20 | PIT +2 | +0.8 | PIT 1.2 | 36.5 / 40.0 (wind g47) | PIT | PIT teaser x4 |
| GB@NO | 10:00 | NO +5.5 | +6.4 | GB 0.9 | 43.5 / 43.4 | GB | GB 3-1 |
| SF@NYG | 10:00 | NYG +6.5 | +7.4 | SF 0.9 | 46 / 47.1 | SF | NYG 3-1 (dissent) |
| DAL@SEA | MNF 5:15 | SEA -7 | -6.2 | DAL 0.8 | 51.5 / 50.5 | DAL | - |
| CIN@CLE | 10:00 | CLE +7 | +7.3 | ~0 | 40.5 / 42.3 (rain g36) | - | CLE x6-7, Under x3 |
| BUF@NE | 1:25 | NE +9.5 | +9.7 | ~0 | 44 / 44.7 | BUF | split |
| DET@ATL | 10:00 | ATL +6.5 | +6.5 | 0 | **53.5 / 51.4 Under** | - | split |

## SC five recheck
MIA +16.5, JAX +3.5, CAR +6.5, ARI +4.5, PIT +2.5 all hold (fair-vs-SC edges 3.2 / 3.5 / 2.2 / 2.1 / 1.7). **PIT vs wind:** keep. A 36.5 total with gusts to 47 compresses margins and adds variance, which helps the +2.5 dog; BKR HOU -2 is still under the key 3. Model PIT 1.2 at +2.

## Proposals (single book per ticket)
### BKR A — model dogs, PIT ML cap — $10 -> ~$152.28 (+1423)
- Sun 10:00 JAX @ CHI: JAX +3 (-111)
- Sun 1:05 PHI @ ARI: ARI +4 (-104)
- Sun 1:25 CAR @ MIN: CAR +7 (-110)
- SNF 5:20 HOU @ PIT: PIT  (+113)
### BKR B — afternoon template (fav MLs + model side), PIT ML cap — $10 -> ~$131.37 (+1214)
- Sun 10:00 SF @ NYG: SF  (-363; was -336)
- Sun 10:00 DET @ ATL: DET  (-296)
- Sun 1:05 MIA @ DEN: MIA +17 (-113)
- Sun 1:25 CAR @ MIN: CAR +7 (-110)
- SNF 5:20 HOU @ PIT: PIT  (+113)
### BKR C — totals, HOU ML cap (pairs with A/B PIT cap) — $10 -> ~$130.22 (+1202)
- Sun 10:00 DET @ ATL: Under 53.5 (-103)
- Sun 1:05 PHI @ ARI: Over 38 (-108)
- Sun 1:05 MIA @ DEN: Over 36 (-108)
- SNF 5:20 HOU @ PIT: HOU  (-128)
### BKR single MIA +17 — $20 -> ~$37.7 (-113)
- Sun 1:05 MIA @ DEN: MIA +17 (-113)
### BKR single JAX +3 — $20 -> ~$38.02 (-111)
- Sun 10:00 JAX @ CHI: JAX +3 (-111)
### BKR single CAR +7 — $20 -> ~$38.35 (-109)
- Sun 1:25 CAR @ MIN: CAR +7 (-109)
### BKR SC-five 5-team parlay (BKR numbers) — $15 -> ~$389.32 (+2495)
- Sun 1:05 MIA @ DEN: MIA +17 (-113)
- Sun 10:00 JAX @ CHI: JAX +3 (-111)
- Sun 1:25 CAR @ MIN: CAR +7 (-110)
- Sun 1:05 PHI @ ARI: ARI +4 (-104)
- SNF 5:20 HOU @ PIT: PIT +2 (-108)
### BEO P1 — consensus prop stack, 1 leg/game — $10 -> ~$216.37 (+2064)
- Sun 10:00 CIN @ CLE: Ja'Marr Chase Under rec yds 71.5 (-110; was 72.5 -114, line moved 1 against the Under)
- Sun 10:00 SF @ NYG: Devin Singletary Under rush yds 43.5 (-114)
- Sun 10:00 JAX @ CHI: Chris Rodriguez Jr. Under rush yds 47.5 (-115)
- Sun 10:00 DET @ ATL: Bijan Robinson Over rec yds 31.5 (-123)
- Sun 1:25 BUF @ NE: Rhamondre Stevenson Under carries 13.5 (-128)
### BEO TD lottery — 3 ATD, n>=2 sources each — $10 -> ~$336.0 (+3260)
- Sun 10:00 WAS @ TEN: Jayden Daniels ATD  (+250)
- Sun 10:00 JAX @ CHI: Rome Odunze ATD  (+220)
- Sun 10:00 GB @ NO: Tucker Kraft ATD  (+200)
- SC 2-team round robin ($10) on the same five per template.

Notes: A and B cap PIT ML, C caps HOU ML. If several survive to SNF, the caps hedge each other. Rodriguez U47.5 cuts against the rain (rain can raise rush volume), so swap in Mayfield U192.5 (-114) if you want; that line has already dropped 12 yds from the 204.5 source.

## 8 PM refresh — BKR line moves vs the 2:56 PM card
- **SF@NYG: NYG +6.5 -> +7.5 (-112), total 46 -> 47, SF ML -336 -> -363.** This is the Purdy-starts move. Fair is +7.4, so the SF 0.9 edge is gone (~0, NYG 0.1). The NYG 3-1 expert dissent now has the better number but no model edge. B keeps the SF ML; the cost shows in its payout.
- **GB@NO: NO +5.5 -> +6 (-109), total 43.5 -> 44.** Fair is +6.4, so the GB edge drops to 0.4. GB ML on the live ticket is unaffected.
- Unchanged: JAX@CHI 3/43.5, CIN@CLE 7/40.5, DET@ATL 6.5/53.5, LAC@TB 6/41.5, WAS@TEN 3.5/42.5, MIA@DEN 17/36, PHI@ARI 4/38, BUF@NE 9.5/44, CAR@MIN 7/45 (CAR -110 -> -109), HOU@PIT 2/36.5, DAL@SEA 7/51.5. The model plays (MIA, JAX, CAR, ARI, PIT) all keep their numbers.
- BEO 8:16 PM capture: Chase rec 72.5 -> 71.5; Stevenson U13.5 -125 -> -128; Mayfield 193.5 -> 192.5. The other P1 and ATD legs are unchanged. **BKR Sunday ATD/FTD are still not posted** (only DAL@SEA). Recapture Sun ~9 AM.

## Grok W13 fold-in (23 picks: Cody Brown 7 coach-quote props, Holka 10, Gartenberg 5, Feng/@thepowerrank 1)
Roster gate: all 18 names map to their expected team on roster-map 12/5 18:00Z. Tank Dell (HOU WR) is the known roster-map gap; he is active per the card's QB/roster section. Numbers are the BEO 8:16 PM / BKR 8:05 PM prices.
| Pick (source) | Grok # | Best current | Use |
|---|---|---|---|
| Perine O39.5 rush (CB) | 39.5 | BEO 38.5 -105 | **G1** (rain plus Burrow Q supports run volume; fits P1 Chase Under) |
| Roush O19.5 rec yds (CB) | 19.5 | BEO 20.5 +100 | **G1** |
| Q. Johnston O17.5 rec yds (CB) | 17.5 | BEO 18.5 -112 | **G1** |
| K. Coleman Jr O9.5 rec yds (CB) | 9.5 | BEO 11.5 -111 | **G1** (number moved 2; MIA +17 script = pass volume) |
| Raridon O2.5 rec (CB) | 2.5 | BEO 2.5 +141 | **G1** (best price on the list) |
| Kraft O2.5 rec (CB) | 2.5 | BEO 3.5 -125 | Skip: the number is gone. Kraft stays in the ATD lottery |
| Montgomery O39.5 rush (CB) vs U40 (Holka) | 39.5/40 | BEO 41.5 -114 | **Coin Flip** (sources split). Skip |
| Burden O59.5 rec yds (Feng) | 59.5 | BEO 60.5 -114 | Menu only; leans against live U44.5 (see conflicts) |
| Cook O89.5 rush (Gartenberg) | 89.5 | BEO 89.5 -115 | Menu/swap; correlates with live BUF ML |
| St. Brown O70 rec yds (Gartenberg) | 70 | BKR/BEO 76.5 | Skip: line moved 6.5, and it cuts against C's DET@ATL Under |
| DET -6.5 (Gartenberg) | -6.5 | BKR -6.5 -108 | Converges with B's DET ML; model edge 0. No new ticket |
| Gibbs 2+ rush TD (Holka) | 1.5 | not posted (BEO ATD -400) | Skip; also cuts against C's Under |
| Bijan ATD, Cook ATD (Holka) | - | BEO -210 / -165 | **G2** |
| CMC ATD (Holka + Gartenberg) | - | not posted (BEO SF@NYG thin, BKR unposted) | Add to G2 Sun AM if posted |
| JSN ATD (Holka + Gartenberg x2) | - | BKR -209 | **S4 MNF single** (stacks SEA exposure; see conflicts) |
| Holka HOU@PIT parlay (Marks O11.5 rec yds, Dell O2.5 rec, Metcalf O2.5 rec, Stroud O19.5 cmp, Montgomery U40) | - | BKR -107 / -108 / -122 / O20.5 +110 (19+ -188) | **SGP** (4 legs, Montgomery dropped) |

### BEO G1 — Grok coach-quote props, 1 leg/game — $10 -> ~$338.60 (+3286)
- Sun 10:00 CIN @ CLE: Samaje Perine Over rush yds 38.5 (-105)
- Sun 10:00 JAX @ CHI: Sam Roush Over rec yds 20.5 (+100)
- Sun 10:00 LAC @ TB: Quentin Johnston Over rec yds 18.5 (-112)
- Sun 1:05 MIA @ DEN: Kevin Coleman Jr. Over rec yds 11.5 (-111)
- Sun 1:25 BUF @ NE: Eli Raridon Over receptions 2.5 (+141)
### BEO G2 — Holka ATD pair — $10 -> ~$23.71 (+137)
- Sun 10:00 DET @ ATL: Bijan Robinson ATD (-210)
- Sun 1:25 BUF @ NE: James Cook ATD (-165)
- Sun AM: add CMC ATD (SF@NYG 10:00) if BEO posts it. It is a 2-source pick.
### BKR SNF SGP — Holka HOU@PIT — $10 -> up to ~$142 (independent product; the SGP builder will price it lower)
- SNF 5:20: Woody Marks O11.5 rec yds (-107) / Tank Dell O2.5 rec (-108) / DK Metcalf O2.5 rec (-122) / C.J. Stroud O20.5 cmp (+110; Holka's 19.5 is the alt 19+ at -188)
- Standalone only. Never put it on a ticket with a PIT or HOU ML cap (the SNF cap must be the last leg). Wind gusting to 47 favors short completions, but the 36.5 total caps the volume.
### BKR MNF single — JSN ATD — $20 -> ~$29.57 (-209)
- MNF 5:15 DAL @ SEA: Jaxon Smith-Njigba ATD (-209). This is the only BKR ATD posted this week. Three Grok mentions across two sources.

Open slots: none of the new proposals use open slots, and the live #742743614 still holds its 2 (the max).

## Conflicts with live BKR #742743614 (JAX@CHI U44.5 / CIN ML / GB ML / TB ML 10 AM, MIA +18 1:05, BUF ML 1:25, SEA ML MNF; 2 open slots)
- **JAX@CHI total:** the model leans Over (44.9) against your U44.5 leg. Weather (rain, gusts 34) and BKR 43.5 back the Under. Don't add any JAX@CHI Over. JAX +3 is compatible.
- **CIN ML:** Burrow Q plus heavy rain in CLE, and experts are 6-7x CLE +7. A CLE +7 bet would be a partial hedge (both cash if CIN wins by 1-6). CLE ML would be a direct conflict.
- **SEA ML MNF vs model DAL +7:** not a direct conflict. A DAL +7 hedge on Monday middles a SEA 1-6 win. Decide that in Hedge Watch Monday if the ticket is alive.
- **MIA +18 vs DEN -16.5 expert votes x2:** the experts dissent but the model agrees with your leg (3.7 edge).
- **Concentration:** GB/TB/BUF ML are already on the live ticket, so the new tickets avoid them, except MIA (B/C/single/SC) and CAR/JAX overlap across A/SC/singles. R11-1 $60/game will bind if A+B+single+SC all go on MIA/CAR/JAX. Flag after placement.
- **Open slots (2, BKR -110 each):** hold them as hedge tools. If you fill them, use games not on the ticket that resolve before MNF so SEA ML stays the last leg: PIT +2 (SNF) and ARI +4 (1:05) are the model picks.
- **Grok fold-in vs #742743614:** Burden O60.5 and Roush O20.5 (G1) are CHI pass-game overs, so they lean against your JAX@CHI U44.5 leg. Roush is the lower-volume TE (G1), and Burden stays off the tickets. Perine O38.5 (G1) and P1's Chase Under fit a CIN rain/run script that also suits your CIN ML. Cook ATD/O89.5 (G2) are positively correlated with your BUF ML. **JSN ATD (S4) adds to your SEA ML exposure.** It runs opposite to the Monday DAL +7 middle idea, so you'd pick one or the other.
- **R11-1 $60/game (flag after placement):** CIN@CLE (P1 Chase + G1 Perine + live CIN ML), BUF@NE (P1 + G1 + G2 + live BUF ML) and MIA@DEN (B/C/single/SC + G1 + live MIA +18) are the games most likely to bind.
