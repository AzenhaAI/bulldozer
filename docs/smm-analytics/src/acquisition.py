"""Weekly user-acquisition numbers from the stores admin (read-only).
Reads https://admin.azenha.ai/agent/read/snapshot (the proxy adds the READ_SECRET bearer),
writes acquisition_weekly.csv and acquisition_metrics.json next to report.md.
Usage: python3 src/acquisition.py [snapshot.json]   (a local file skips the network)."""
import json, sys, subprocess, csv, pathlib, datetime as dt, collections as C

H = pathlib.Path(__file__).resolve().parent.parent
URL = 'https://admin.azenha.ai/agent/read/snapshot'

def load():
    if len(sys.argv) > 1: return json.load(open(sys.argv[1]))
    out = subprocess.run(['curl', '-sS', '-m', '90', '-f', URL, '-H', 'Authorization: Bearer dummy'],
                         capture_output=True, text=True)
    if out.returncode: sys.exit(f'admin read failed: {out.stderr.strip()}')
    return json.loads(out.stdout)

def wk(day):
    y, w, _ = dt.date.fromisoformat(day).isocalendar(); return f'{y}-W{w:02d}'

d = load()
weeks = sorted({wk(x) for x in d['site']['daily']})
last_full = wk((dt.date.fromisoformat(d['date']) - dt.timedelta(days=7)).isoformat())
weeks = [w for w in weeks if w <= last_full][-8:]

rows = {w: C.Counter() for w in weeks}
for day, v in d['site']['daily'].items():
    w = wk(day)
    if w not in rows: continue
    r = rows[w]
    for f in ('sessions', 'engaged_sessions', 'engagement_sec', 'downloads', 'sessions_mobile', 'engaged_mobile'):
        r[f] += v.get(f) or 0
    r['sessions_SG'] += (v.get('countries') or {}).get('SG', 0)
for app, a in d['apps'].items():
    for day, v in a['ios'].get('daily', {}).items():
        w = wk(day)
        if w in rows:
            an = v.get('analytics') or {}
            rows[w]['ios_first_downloads'] += an.get('first_downloads', v.get('downloads', 0)) or 0
            rows[w]['ios_impressions'] += an.get('impressions', 0) or 0
            rows[w][f'ios_{app}'] += an.get('first_downloads', v.get('downloads', 0)) or 0
    for day, v in a['android'].get('daily', {}).items():
        w = wk(day)
        if w in rows:
            rows[w]['android_installs'] += v.get('installs', 0) or 0
            rows[w][f'android_{app}'] += v.get('installs', 0) or 0
for site, v in d['search'].items():
    for day, secs in v['daily'].items():
        w = wk(day)
        if w not in rows: continue
        for m in secs.values():
            if isinstance(m, dict):
                rows[w]['gsc_impressions'] += m.get('impressions', 0); rows[w]['gsc_clicks'] += m.get('clicks', 0)
wau = {r['week']: r['wau'] for r in d['usage']['uniques']['weekly'] if r['app'] == 'all' and r['platform'] == 'all'}
for w in weeks:
    monday = dt.date.fromisocalendar(int(w[:4]), int(w[-2:]), 1).isoformat()
    rows[w]['wau_apps'] = wau.get(monday, '')

cols = ['sessions', 'engaged_sessions', 'sessions_SG', 'engagement_sec', 'downloads', 'ios_impressions',
        'ios_first_downloads', 'android_installs', 'gsc_impressions', 'gsc_clicks', 'wau_apps']
with open(H / 'acquisition_weekly.csv', 'w', newline='') as f:
    wr = csv.writer(f); wr.writerow(['week'] + cols)
    for w in weeks: wr.writerow([w] + [rows[w].get(c, 0) for c in cols])

p = d['site']['profile']
src = [{'source': s, 'sessions': n, 'engaged': e, 'engaged_rate': round(e / n, 2) if n else None, 'engagement_sec': t}
       for s, n, e, t, _ in p['quality_source']]
ctry = [{'country': s, 'sessions': n, 'engaged': e, 'engaged_rate': round(e / n, 2) if n else None}
        for s, n, e, t, _ in p['quality_country'][:12]]
browsers = [{'browser': f'{b} / {o}', 'sessions': n, 'engaged': e, 'engaged_rate': round(e / n, 2) if n else None}
            for b, o, n, e, t, _ in p['quality_browser'][:8]]
ret = C.defaultdict(C.Counter)
for r in d['usage']['retention']: ret[r['app']][r['day_n']] += r['n']
retention = {a: {'installs': c[0], 'd1': c[1], 'd7': c[7],
                 'd1_rate': round(c[1] / c[0], 3) if c[0] else None,
                 'd7_rate': round(c[7] / c[0], 3) if c[0] else None} for a, c in ret.items()}
ios_src = C.defaultdict(C.Counter)
for app, a in d['apps'].items():
    for day, v in a['ios'].get('daily', {}).items():
        if wk(day) in weeks[-4:]:
            for k, n in (v.get('analytics') or {}).items():
                if k.startswith('source:'): ios_src[app][k[7:]] += n
json.dump({'snapshot': d['generated'], 'weeks': weeks, 'sources': src, 'countries': ctry, 'browsers': browsers,
           'retention_since': d['usage']['since'], 'retention': retention, 'ios_download_sources_4w': ios_src,
           'landing_top': p['landing'][:10]},
          open(H / 'acquisition_metrics.json', 'w'), ensure_ascii=False, indent=1)
print('snapshot', d['generated'])
for w in weeks: print(w, {c: rows[w].get(c, 0) for c in cols})
