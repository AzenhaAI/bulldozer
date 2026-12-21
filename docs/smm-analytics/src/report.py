"""Build posts.csv and report.md from the daily Instagram snapshots in data/instagram.
Each post keeps the metrics from the newest snapshot it appears in; the report groups by format and theme.
Usage: python3 src/report.py  (no network, reads only the JSON files)."""
import json,csv,pathlib,re,statistics as st
H=pathlib.Path(__file__).resolve().parent.parent; IN=H/'data'/'instagram'
snaps=sorted(IN.glob('ig_*.json'))
posts={}; fol=[]
for f in snaps:
    d=json.load(open(f)); fol.append((d['date'],d['me'].get('followers_count')))
    for p in d['posts']: posts[p['id']]=dict(p,seen=d['date'])
THEMES=[('quiz',r'guess|quiz|which|true or false|\?'),('stocks',r'stock|nasdaq|nvidia|anthropic'),('g20/countries',r'g20|countr|econom|debt'),('words',r'word|portugal or brazil|portuguese|olreite'),('trails',r'trail|levada|pr ?\d')]
def theme(c):
    c=c.lower(); return ','.join(t for t,rx in THEMES if re.search(rx,c)) or 'other'
rows=sorted(posts.values(),key=lambda p:p['timestamp'])
with open(H/'posts.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['date','type','views','reach','likes','comments','saved','shares','themes','caption','permalink'])
    for p in rows: w.writerow([p['timestamp'][:16],p.get('media_product_type'),p.get('views'),p.get('reach'),p.get('like_count'),p.get('comments_count'),p.get('saved'),p.get('shares'),theme(p['caption']),p['caption'].replace('\n',' '),p.get('permalink')])
def med(xs): xs=[x for x in xs if isinstance(x,(int,float))]; return st.median(xs) if xs else 0
L=['# Instagram report','',f'Snapshots: {snaps[0].stem[3:]} … {snaps[-1].stem[3:]} ({len(snaps)}). Posts tracked: {len(rows)}.','','## Followers','',' · '.join(f'{d}: {n}' for d,n in fol),'','## By format (median views)','']
for t in sorted({p.get('media_product_type') for p in rows}):
    g=[p for p in rows if p.get('media_product_type')==t]; L.append(f'- {t}: {len(g)} posts, median views {med([p.get("views") for p in g])}, median reach {med([p.get("reach") for p in g])}')
L+=['','## Reels by theme (median views)','']
for t,_ in THEMES+[('other','')]:
    g=[p for p in rows if p.get('media_product_type')=='REELS' and t in theme(p['caption']).split(',')]
    if g: L.append(f'- {t}: {len(g)} reels, median views {med([p.get("views") for p in g])}')
L+=['','## Top 5 by views','']
for p in sorted(rows,key=lambda p:-(p.get('views') or 0))[:5]: L.append(f'- {p.get("views")} views, reach {p.get("reach")} · {p["timestamp"][:10]} · {p["caption"][:70]!s}'.replace('\n',' '))
L+=['','## Bottom 5 reels by views','']
for p in sorted([p for p in rows if p.get('media_product_type')=='REELS'],key=lambda p:(p.get('views') or 0))[:5]: L.append(f'- {p.get("views")} views · {p["timestamp"][:10]} · {p["caption"][:70]}'.replace('\n',' '))
open(H/'report.md','w').write('\n'.join(L)+'\n'); print('\n'.join(L))
