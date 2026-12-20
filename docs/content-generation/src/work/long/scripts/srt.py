import re
def t2s(t):
    h,m,s=t.replace(',','.').split(':'); return int(h)*3600+int(m)*60+float(s)
def s2t(x):
    ms=int(round(x*1000)); h,ms=divmod(ms,3600000); m,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'
def read(p):
    txt=open(p,encoding='utf-8-sig').read().replace('\r\n','\n').strip()
    cues=[]
    for b in re.split(r'\n\s*\n',txt):
        L=b.split('\n'); i=0
        if '-->' not in L[0]: i=1
        a,b2=[x.strip() for x in L[i].split('-->')]
        cues.append([t2s(a),t2s(b2),'\n'.join(L[i+1:])])
    return cues
def write(cues,p):
    with open(p,'w',encoding='utf-8') as f:
        f.write('\n\n'.join(f'{k}\n{s2t(a)} --> {s2t(b)}\n{t}' for k,(a,b,t) in enumerate(cues,1))+'\n')
def trim(cues,cut):
    out=[]
    for a,b,t in cues:
        if a>=cut-0.05: continue
        out.append([a,min(b,cut),t])
    return out
def replace(cues,old,new,count=1):
    n=0
    for c in cues:
        if old in c[2]: c[2]=c[2].replace(old,new); n+=1
    assert n==count,(old,n)
    return cues
