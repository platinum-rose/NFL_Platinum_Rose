import json,collections
def dec(a): return 1+a/100 if a>0 else 1+100/abs(a)
def am(d): return round((d-1)*100) if d>=2 else round(-100/(d-1))
def band(a):
    return '<=-350' if a<=-350 else '-349..-200' if a<=-200 else '-199..-121' if a<=-121 else '-120..-100' if a<0 else '+'
# row: game, market, book, price, tier(1-4), side_win(Y/N/na), qb, avail, why
T=collections.OrderedDict()
T['Single A: DET -9.5 (Platinum Rose PLAY)']=('BKR',20,[('TEN@DET','DET -9.5','BKR',-110,1,'Y','Goff (DKP Goff 250+ = SOFT)','Gibbs Q','Fair -11.9 (Wed FTN) vs -9.5 = 2.4 pts; Caesars sharp DET -8/-8.5 (line has moved since); TEN 2-10, SRS -9.8. Recheck if Gibbs OUT.')])
T['Single B: NYG +9 (Platinum Rose PLAY)']=('BKR',20,[('NYG@SEA','NYG +9','BKR',-103,1,'Y','Dart/Darnold','FREE','Fair SEA -7.0 vs -9 = 2.0 pts; SC line SEA -7 (2-pt middle window); Caesars sharp NYG at +7.5; rain 83%. Opposes DKP SEA-offense legs (partial hedge, not a stack).')])
T['Single C: LAC@LV Over 43.5 (Platinum Rose total)']=('BKR',20,[('LAC@LV','Over 43.5','BKR',-107,1,'na','Herbert/LV QB','Bowers Q','Fair total 45.5 vs 43.5 = 2.0; LV vs LAC HIGH secondary (6.75, deep/seam boosts). Bowers Q is the risk to the LV pass side.')])
T['Single D: BUF@GB Under 51 (Platinum Rose total, SNF)']=('BKR',20,[('BUF@GB','Under 51','BKR',-108,1,'na','Allen/Love','Jacobs Q','Fair total 48.4 vs 51 = 2.6; 25F at Lambeau. Runs against DKP Cook TD only loosely (partial hedge).')])
T['Single E (LEAN, optional): KC@CIN Under 48.5']=('BEO',20,[('KC@CIN','Under 48.5','BEO',-105,2,'na','Mahomes/Burrow','FREE','Fair total 45.9; rain HIGH 73%/7.5mm; Caesars sharp Under 47.5. BEO 48.5 -105 beats BKR 47.5 +110. BKR moved to 48.5 -108 at 5:14 PM; BEO 48.5 -105 still the better price. Fair edge 2.6 at 48.5, but the model has no weather term = LEAN.')])
T['Morning Parlay (slot 3)']=('BKR',10,[
 ('TEN@DET','DET -9.5','BKR',-110,1,'Y','Goff','Gibbs Q','Platinum Rose PLAY (bet the single first, R13-1).'),
 ('LAR@SF','SF ML','BKR',-240,2,'Y','Stafford/Purdy','Evans Q','Easy afternoon ML: fair SF -6.9, SRS 9.9 vs 4.5.'),
 ('BUF@GB','BUF ML (SNF cap)','BKR',-143,2,'Y','Allen/Love','Jacobs Q','SNF cap, last-resolving leg; fair BUF -2.9. Hedge GB if alive.')])
T['Afternoon Parlay (slot 4)']=('BKR',10,[
 ('NYG@SEA','NYG +9','BKR',-103,1,'Y','Dart/Darnold','FREE','Platinum Rose PLAY (single first).'),
 ('LAC@LV','Over 43.5','BKR',-107,1,'na','Herbert','Bowers Q','Platinum Rose total.'),
 ('BUF@GB','BUF ML (SNF cap)','BKR',-143,2,'Y','Allen/Love','Jacobs Q','Same SNF cap as Morning (template); duplicate leg flagged.')])
T['SuperContest 5-team (slot 6A, BKR numbers)']=('BKR',15,[
 ('TEN@DET','DET -9.5','BKR',-110,1,'Y','Goff','Gibbs Q','SC DET -9.5; fair -11.9 (2.4).'),
 ('CHI@MIA','MIA +17','BKR',-108,1,'Y','McCord (Willis NOT activated)','FREE','BKR moved CHI -15.5 to -17 after the Willis news (5:14 PM); SC +16.5; fair +14.5 (Wed, partly Willis-era ratings); Tuley + Caesars MIA plus points.'),
 ('TB@BAL','TB +2','BKR',-103,2,'Y','Mayfield/BAL QB','FREE','SC TB +2.5; fair BAL -0.8 (SC edge 1.7).'),
 ('LAC@LV','LV -3','BKR',-107,2,'Y','LV QB/Herbert','Bowers Q','SC LV -3; fair -4.3 (1.3).'),
 ('ATL@CLE','CLE -3','BKR',-117,2,'Y','Dalton/CLE QB','FREE','SC CLE -3.5; fair -4.7 (1.2). Runs against ATL+pts sharp x3 (Caesars, Tuley, lockandcash): conflict flagged.')])
T['BEO Morning Prop Stack 4-leg (slot 7c)']=('BEO',5,[
 ('TEN@DET','Elic Ayomanor o32.5 rec yds','BEO',-115,3,'N','Ward','FREE','@salbets_ o2.5 rec (receptions not posted at BEO/BKR); 2nd-most routes W13 with Robinson + Dike out; TEN trails as a 9.5-pt dog.'),
 ('TB@BAL','Emeka Egbuka o45.5 rec yds','BEO',-114,3,'N','Mayfield','FREE','@salbets_ o3.5 rec; 21% target share; BAL 7th-most rec production allowed per play; BAL vs TB HIGH secondary (5.63) is the other side. DKP Otton 3+ rec = SOFT (other player).'),
 ('KC@CIN','Kenneth Walker III o82.5 rush yds','BEO',-115,2,'Y','Mahomes','FREE','CIN #1 light-box rate on RB runs (37%), #1 in 10+ yd runs allowed; Walker #2 success rate vs light boxes (@SharpFootball); rain HIGH favors the run.'),
 ('KC@CIN','Chase Brown u28.5 rush yds','BEO',-118,3,'N','Burrow','FREE','CIN run game an afterthought (PFT 12/12); 2 legs in this game = BEO cap.')])
T['BEO ATD 7-leg (slot 7e)']=('BEO',5,[
 ('KC@CIN','Kenneth Walker III anytime TD','BEO',-190,2,'Y','Mahomes','FREE','KC RB1; CIN #1 light-box rate on RB runs; rain HIGH.'),
 ('ATL@CLE','Bijan Robinson anytime TD','BEO',-115,2,'N','Dalton','FREE','ATL RB1; CLE RB Judkins OUT (shorter CLE drives). DKP Bijan 80+ rush = SOFT (other market).'),
 ('HOU@WAS','Woody Marks anytime TD','BEO',110,3,'Y','Stroud','FREE','HOU RB1 (RB1 coverage gate).'),
 ('HOU@WAS','Jacory Croskey-Merritt anytime TD','BEO',-115,3,'N','Daniels','FREE','WAS RB1 (the W11 miss); 2 legs in this game = BEO cap.'),
 ('IND@PHI','Saquon Barkley anytime TD','BEO',100,3,'Y','PHI QB','FREE','PHI RB1; fair total 44.3 vs 42.5. DKP JT TD is IND (other team).'),
 ('LAR@SF','Blake Corum anytime TD','BEO',-115,3,'N','Stafford','FREE','BEO prices Corum as LAR\'s likeliest scorer (-115 vs Kyren +180). CMC skipped (DKP HARD).'),
 ('CHI@MIA','Rome Odunze anytime TD','BEO',155,3,'Y','Caleb','FREE','CHI by 17 vs McCord; Loveland OUT and Swift Q shift red-zone looks.')])
T['SNF Tier 1 (BUF@GB, BKR SGP)']=('BKR',10,[
 ('BUF@GB','Under 51','BKR',-108,1,'na','Allen/Love','FREE','Fair 48.4, 25F.'),
 ('BUF@GB','Josh Allen u1.5 pass TD','BKR',-153,2,'na','Allen','FREE','Cold, low total; Allen TDs come on the ground.'),
 ('BUF@GB','Josh Allen o6.5 carries','BKR',-125,2,'na','Allen','FREE','Rushing share rises in the cold.'),
 ('BUF@GB','Jordan Love u265.5 pass yds','BKR',-114,2,'na','Love','FREE','Under script; BUF D.')])
T['SNF Tier 2 (BUF@GB, BKR SGP)']=('BKR',5,[
 ('BUF@GB','GB team total u24.5','BKR',-116,2,'na','Love','FREE','Different legs from Tier 1 (no shared anchor).'),
 ('BUF@GB','BUF team total u26.5','BKR',-102,2,'na','Allen','FREE',''),
 ('BUF@GB','Dalton Kincaid u37.5 rec yds','BKR',-107,3,'na','Allen','FREE',''),
 ('BUF@GB','Christian Watson u72.5 rec yds','BKR',108,3,'na','Love','FREE',''),
 ('BUF@GB','1H Under 24.5','BKR',-116,3,'na','Allen/Love','FREE','')])
T['SNF Tier 3 Moonshot (BUF@GB, BKR SGP)']=('BKR',5,[
 ('BUF@GB','Under 51','BKR',-108,1,'na','','FREE','Moonshot may reuse legs.'),
 ('BUF@GB','Jordan Love u1.5 pass TD','BKR',139,3,'na','Love','FREE',''),
 ('BUF@GB','Josh Allen u1.5 pass TD','BKR',-153,2,'na','Allen','FREE',''),
 ('BUF@GB','D.J. Moore u49.5 rec yds','BKR',-111,3,'na','Allen','FREE',''),
 ('BUF@GB','Christian Watson u72.5 rec yds','BKR',108,3,'na','Love','FREE',''),
 ('BUF@GB','1H Under 24.5','BKR',-116,3,'na','','FREE',''),
 ('BUF@GB','GB team total u24.5','BKR',-116,2,'na','','FREE','')])
lines=[];checks=[];summ=[]
for name,(book,stake,legs) in T.items():
    d=1
    for l in legs: d*=dec(l[3])
    price=am(d) if len(legs)>1 else legs[0][3]
    ret=stake*d
    lines.append(f"\n### {name} — {book} — **${stake}** — {price:+d}{' (est.; SGP reprices)' if 'SGP' in name else ''} — returns about ${ret:,.0f}\n")
    lines.append("| Game | Market & line | Book | Price | Band | Tier | Side expected to win? | QB exposure | Availability | Why |\n|---|---|---|---|---|---|---|---|---|---|")
    for g,m,b,p,t,s,q,a,w in legs:
        lines.append(f"| {g} | {m} | {b} | {p:+d} | {band(p)} | {t} | {s} | {q} | {a} | {w} |")
    c=collections.Counter(l[0] for l in legs)
    hits=[]
    n120=sum(1 for l in legs if -120<=l[3]<=-100 and l[4]>2)
    if n120: hits.append(f"{n120} leg(s) in -120..-100 without tier 1-2")
    dogs=[l for l in legs if (' +' in l[1] and l[1].split()[0].isupper() and len(l[1].split()[0])<=3)]
    if dogs: hits.append(f"{len(dogs)} spread-dog leg(s), each with matchup+price case in Why")
    if any(l[3]<=-290 and 'ML' in l[1] for l in legs): hits.append("ML <= -290 leg")
    short=sum(1 for l in legs if l[3]<=-200)
    if short>2: hits.append(f"{short} legs shorter than -200 (FLAG)")
    if book=='BEO' and 'SGP' not in name and max(c.values())>2: hits.append("BEO >2 legs in one game (FLAG)")
    if any(l[3]<=-350 for l in legs): hits.append("leg past -350 barrier (FLAG)")
    checks.append(f"| {name} | {len(legs)} | {price:+d} | {'; '.join(hits) or 'clean'} |")
    summ.append((name,book,stake,price))
open('scratch/w14-card-tickets.md','w').write("\n".join(lines))
open('scratch/w14-card-selfcheck.md','w').write("| Ticket | Legs | Price (computed) | Self-check |\n|---|---|---|---|\n"+"\n".join(checks))
tot=sum(s for _,_,s,_ in summ); print('total stake',tot)
for s in summ: print(s)
print(open('scratch/w14-card-selfcheck.md').read())
