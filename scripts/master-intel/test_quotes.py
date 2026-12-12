import os, re

def check_quote(vid, timestamp, quote_str):
    txt_path = os.path.join('data', 'shadow-harness', 'antigravity-staging', f'youtube-{vid}.captions.txt')
    lines = open(txt_path, encoding='utf-8').readlines()
    rows = []
    for l in lines:
        m = re.match(r'\[(?:(\d+):)?(\d+):(\d+)\]\s*(.*)', l)
        if m:
            rows.append(((int(m[1] or 0))*3600 + int(m[2])*60 + int(m[3]), m[4]))
    def norm(s): return re.sub(r'[^a-z0-9 ]', ' ', s.lower()).split()
    tw = ' '.join(norm(' '.join(x for s, x in rows if timestamp - 90 <= s <= timestamp + 90)))
    qs = [p for p in re.split(r'\.\.\.|…', quote_str) if len(norm(p)) >= 3]
    ok = all(' '.join(norm(p)) in tw for p in qs) if qs else False
    print(f'{vid} @{timestamp}: ok={ok} -> quote="{quote_str[:60]}"')
    if not ok:
        print('  Surrounding text:', tw[:300])

print("--- Mu7rp2dud08 ---")
check_quote('Mu7rp2dud08', 827, 'Sam Leaporta over 42 and a half receiving yards')
check_quote('Mu7rp2dud08', 1917, '5 and a half minus 13')
check_quote('Mu7rp2dud08', 1069, 'over Jonah Coleman\'s rushing yardage against the Carolina Panthers')

print("--- BCjhcmBqSyU ---")
check_quote('BCjhcmBqSyU', 573, 'Jets plus 10, that\'s the initial bet')
check_quote('BCjhcmBqSyU', 1987, 'JSN touchdown minus 120')
check_quote('BCjhcmBqSyU', 2962, 'Allen touchdown minus 105')

print("--- EZOAMBBA8AE ---")
check_quote('EZOAMBBA8AE', 129, 'Mike Washington under 10 and a half rushing attempts')
check_quote('EZOAMBBA8AE', 722, 'Drew Lockach under 28 and a half')
check_quote('EZOAMBBA8AE', 914, 'Jordan Love on passing touchdowns. One and a half')

print("--- eHq820lcs8E ---")
check_quote('eHq820lcs8E', 4305, 'Panthers plus 2 and 1/2')
check_quote('eHq820lcs8E', 4307, 'Cardinals plus 11 12')
check_quote('eHq820lcs8E', 4302, 'the Bills - 3 and 1/2 on Monday night, and the Patriots minus 2 1/2 against the Packers')

print("--- jRxxvVGGJBE ---")
check_quote('jRxxvVGGJBE', 709, 'Mike Washington is a better runner')

print("--- 17g_BFh2vEY ---")
check_quote('17g_BFh2vEY', 493, 'Caleb over 21 and a half and get that plus money at plus 107')
check_quote('17g_BFh2vEY', 654, 'DeAndre Swift over 65 and a half rushing yards. This one is at minus 115')
