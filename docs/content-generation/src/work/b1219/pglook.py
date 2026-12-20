import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import json,sys,re,html
N=64
def shard(s):
    h=0
    for ch in s: h=(h*31+ord(ch))&0xffffffff
    return h%N
def get(slug):
    b=open(f'{SMM_ROOT}/work/b1219/pgw/{shard(slug)}.json','rb').read()
    nl=b.find(b'\n')
    if nl<0:
        idx=json.loads(b); return idx.get(slug)
    idx=json.loads(b[:nl]); 
    if slug not in idx: return None
    at,ln=idx[slug]; return json.loads(b[nl+1+at:nl+1+at+ln])
for w in sys.argv[1:]:
    r=get(w)
    if r is None: print('==',w,'NOT FOUND'); continue
    s=json.dumps(r,ensure_ascii=False)
    t=re.sub(r'<[^>]+>',' ',s); t=html.unescape(t); t=re.sub(r'\s+',' ',t)
    print('==',w, len(s)); print(t[:1800])
