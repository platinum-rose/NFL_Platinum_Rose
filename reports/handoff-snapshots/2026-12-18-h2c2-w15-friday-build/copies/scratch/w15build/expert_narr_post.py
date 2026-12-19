# Re-apply the W15 fixes to reports/intel/expert-narratives-2026-w15.md after re-running
# scripts/master-intel/expert_narratives_from_picks.py --week 15 (that script writes a W13 header and calls podcast picks "approved").
# Run from repo root: python3 scratch/w15build/expert_narr_post.py
import json, re
p = 'reports/intel/expert-narratives-2026-w15.md'; s = open(p, encoding='utf-8').read()
if 'UNAPPROVED CONTEXT' in s: raise SystemExit('already applied')
g = json.load(open('reports/intel/gates/w15-final-gate-friday.json'))
det = str(next(c for c in g['checks'] if c['id'] == 'E10').get('detail'))
miss = (re.search(r'missing:\s*(.*)', det).group(1).strip().rstrip('.') if 'missing:' in det else det)
pub = json.load(open('data/podcasts/publisher-transcript-picks-2026-w15.json')); pp = pub.get('picks') or pub.get('rows') or []
L = s.splitlines(); i = next(k for k, l in enumerate(L) if l.startswith('Compiled '))
L[i] = ('Compiled Friday evening 2026-12-18 by Claude from the Week 15 podcast/YouTube picks file (`data/podcasts/youtube-extracted-picks-2026-w15.json`) '
        'and the matchup-verified article and feed rows (`reports/intel/expert-verification-2026-w15.md`). '
        "**The podcast/YouTube and publisher-transcript picks are UNAPPROVED CONTEXT: pending Andy's review, never counted as expert support.** "
        'The same pick from one show via audio and YouTube counts as one opinion. Bracketed notes compare each pick with the per-game synthesis.')
s = '\n'.join(L).replace('## Podcast and YouTube hosts', "## Podcast and YouTube hosts (unapproved podcast context, pending Andy's review)", 1)
add = ['', "## Publisher-transcript picks (unapproved podcast context, pending Andy's review)", '',
       f'Hand-extracted from free publisher VTT transcripts (`data/podcasts/publisher-transcript-picks-2026-w15.json`, {len(pp)} rows). Shown for reference only.']
for r in pp[:20]:
    who = r.get('speaker') or r.get('expert') or r.get('host') or 'Unnamed host'; show = r.get('show') or r.get('source') or ''
    add.append(f"- {who}{' (' + show + ')' if show else ''}: {r.get('game', '')} **{r.get('pick') or r.get('selection')}**" + (f" ({r.get('kind') or r.get('type')})" if (r.get('kind') or r.get('type')) else ''))
add += ['', '## Preferred experts with no Week 15 card found', '', f"Gate E10 (Fri 6:18 PM PT): {det.split(';')[1].strip() if ';' in det else ''}.", f'- Missing: {miss}']
open(p, 'w', encoding='utf-8').write(s.rstrip() + '\n' + '\n'.join(add) + '\n'); print('applied')
