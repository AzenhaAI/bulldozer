import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)'); _REPO=os.path.normpath(os.path.join(_HERE,'../../../../..'))
import sys,json,statistics
sys.path.insert(0,os.path.join(_HERE,'../../kit')); import kit
from PIL import Image,ImageDraw
S=SMM_ROOT
d=json.load(open(_REPO+'/src/data/surveys/hofstede-masculinity.json'))
rows=sorted([r for r in d['data'] if r.get('value') is not None],key=lambda r:(-r['value'],r['entity']))
n=len(rows); med=statistics.median([r['value'] for r in rows]); print(n,med)
W,H=1200,675; BG='#17191f'; ACC='#ffb000'; SUB='#9aa0ab'; BAR='#3b3f4a'
im=Image.new('RGB',(W,H),BG); dr=ImageDraw.Draw(im)
L=60; R=W-60
dr.text((L,40),f'HOFSTEDE · MASCULINITY · {n} COUNTRIES',font=kit.F('Bold',21),fill=ACC)
dr.text((L,72),'Slovakia scores 110. Sweden, 5.',font=kit.F('Bold',46),fill='white')
dr.text((L,132),'High: achievement and competition. Low: cooperation and quality of life.',font=kit.F('Regular',22),fill=SUB)
top=225; base=555; vmax=110
step=(R-L)/n; bw=step*0.72
hl={'Slovakia':'Slovakia 110','Japan':'Japan 95','Portugal':'Portugal 31','Sweden':'Sweden 5'}
def y(v): return base-(base-top)*v/vmax
for i,r in enumerate(rows):
    x0=L+i*step; x1=x0+bw; c=ACC if r['entity'] in hl else BAR
    dr.rectangle((x0,y(r['value']),x1,base),fill=c)
# median line
ym=y(med); xx=L
while xx<R: dr.line((xx,ym,min(xx+8,R),ym),fill='#5a5f6b',width=2); xx+=14
dr.text((R,ym-6),f'median {med:g}',font=kit.F('Medium',18),fill=SUB,anchor='rb')
dr.line((L,base,R,base),fill='#5a5f6b',width=2)
f=kit.F('Bold',22)
for i,r in enumerate(rows):
    if r['entity'] not in hl: continue
    x0=L+i*step; xc=x0+bw/2; t=hl[r['entity']]; tw=dr.textlength(t,font=f)
    tx=max(L,min(xc-tw/2,R-tw))
    if r['entity']=='Slovakia': tx=L
    if r['entity']=='Sweden': tx=R-tw
    if r['entity']=='Japan':
        dr.text((x0+bw+10,y(r['value'])+4),t,font=f,fill='white',anchor='lt'); continue
    dr.text((tx,y(r['value'])-10),t,font=f,fill='white',anchor='ls')
dr.text((L,base+12),'Highest',font=kit.F('Regular',19),fill=SUB)
dr.text((R,base+12),'Lowest',font=kit.F('Regular',19),fill=SUB,anchor='ra')
dr.text((L,base+52),'Source: Hofstede cultural dimensions, G. Hofstede (geerthofstede.com), 2010 index values. Scale mostly 0–100.',font=kit.F('Regular',17),fill='#7d838e')
src=S+'/work/b1219/x_masc_src.png'; im.save(src)
out=S+'/program/m/d/1221-x-masculinity.png'
kit.apply_band(src,out,'bulldozer','x'); print(kit.qr_check(out))
for r in rows:
    if r['entity'] in hl: print(r['entity'], r['value'], rows.index(r)+1)
