# W15 weather/venue review (Open-Meteo, same schema as 2026-w14-weather-venue.json). Run on Windows (VM proxy blocks open-meteo).
import json, urllib.request, datetime, subprocess
V = {'PHI': ('Lincoln Financial Field', 39.9008, -75.1675, False), 'BUF': ('Highmark Stadium', 42.7738, -78.7870, False), 'GB': ('Lambeau Field', 44.5013, -88.0622, False),
     'TEN': ('Nissan Stadium', 36.1665, -86.7713, False), 'NYG': ('MetLife Stadium', 40.8135, -74.0745, False), 'PIT': ('Acrisure Stadium', 40.4468, -80.0158, False),
     'TB': ('Raymond James Stadium', 27.9759, -82.5033, False), 'WAS': ('Northwest Stadium', 38.9077, -76.8645, False), 'CAR': ('Bank of America Stadium', 35.2258, -80.8528, False),
     'KC': ('GEHA Field at Arrowhead', 39.0489, -94.4839, False), 'HOU': ('NRG Stadium', 0, 0, True), 'ARI': ('State Farm Stadium', 0, 0, True), 'LV': ('Allegiant Stadium', 0, 0, True),
     'LAR': ('SoFi Stadium', 0, 0, True), 'MIN': ('U.S. Bank Stadium', 0, 0, True)}
fl = json.load(open('reports/intel/w15-model/fair-lines-w15-fri.json', encoding='utf-8'))
import time
def getj(u):
    for i in range(4):
        r = subprocess.run(['curl.exe', '-s', '-m', '45', u], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip().startswith('{'): return json.loads(r.stdout)
        time.sleep(3)
    raise RuntimeError('open-meteo failed: ' + u)
rows = []
for g in fl['games']:
    gid = g['game']; aw, hm = gid.split('@'); ko = g['kickoff_utc']
    name, lat, lon, dome = V[hm]
    if dome:
        rows.append(dict(game=gid, venue_team=hm, kickoff_hour_utc=ko[:13], temp_c=None, temp_f=None, precip_prob_pct=None, precip_mm=None, wind_kmh=None, gust_kmh=None, materiality='none', note=f'{name} (dome/roof)')); continue
    u = f'https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=temperature_2m,precipitation_probability,precipitation,wind_speed_10m,wind_gusts_10m&timezone=UTC&forecast_days=5'
    h = getj(u)['hourly']
    k0 = h['time'].index(ko[:13] + ':00'); sl = slice(k0, k0 + 4)
    t = sum(h['temperature_2m'][sl]) / 4; pp = max(h['precipitation_probability'][sl]); pm = round(sum(h['precipitation'][sl]), 1)
    w = max(h['wind_speed_10m'][sl]); gu = max(h['wind_gusts_10m'][sl])
    mat = 'high' if (w >= 32 or gu >= 50 or (pp >= 70 and pm >= 4)) else 'moderate' if (w >= 24 or gu >= 40 or (pp >= 50 and pm >= 1)) else 'low'
    rows.append(dict(game=gid, venue_team=hm, kickoff_hour_utc=ko[:13], temp_c=round(t, 1), temp_f=round(t * 9 / 5 + 32), precip_prob_pct=pp, precip_mm=pm, wind_kmh=w, gust_kmh=gu, materiality=mat, note=f'{name} (open)'))
out = dict(schema='week_weather_venue_review_v1', season=2026, week=15, captured_at=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
           provider='Open-Meteo (Windows curl)', source_url='https://api.open-meteo.com/v1/forecast', status='ok',
           caveats='Kickoff hour + 3 hours, max wind/gust/precip-prob, summed precip, mean temp. Domes/roofs set to none. Forecast as of Fri 12/18 evening PT.',
           materiality_thresholds={'high': 'wind>=32 km/h or gust>=50 or (precip>=70% and >=4 mm)', 'moderate': 'wind>=24 or gust>=40 or (precip>=50% and >=1 mm)'}, rows=rows)
json.dump(out, open('data/research-intel/review/2026-w15-weather-venue.json', 'w', encoding='utf-8'), indent=1)
for r in rows: print(r['game'], r['materiality'], r['temp_f'], 'wind', r['wind_kmh'], 'gust', r['gust_kmh'], 'pp', r['precip_prob_pct'], r['precip_mm'])
