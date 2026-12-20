import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,json; sys.path.insert(0,os.path.join(_HERE,'../../kit')); import kit
from PIL import Image,ImageDraw
W=SMM_ROOT+'/work/b1222'; OUT=SMM_ROOT+'/program/m/d/1222-li-alfacat-themes.png'
d=json.load(open(W+'/dl/indices.json')); ds=d['dates']; i0=ds.index('2025-12-31'); last=ds[-1]
want=[('themes','CYSC','Cybersecurity stocks'),('themes','SEMI','Semiconductor stocks'),('lines','AIDX','AI stocks'),('lines','ALFA','All US stocks (AlfaCat Composite)'),
      ('lines','QQQ','Nasdaq 100 index'),('lines','VOO','S&P 500 index'),('themes','GLP1','GLP-1 stocks'),('themes','DEFN','Defence stocks'),('themes','APWR','Power-for-AI stocks')]
rows=[]
for g,k,lab in want:
    t=next(x for x in d[g] if x['key']==k); v=t['values']; rows.append((lab,round((v[-1]/v[i0]-1)*100,1),k))
rows.sort(key=lambda r:-r[1]); json.dump({'asof':last,'rows':rows},open(W+'/li_rows.json','w'),indent=1); print(last,rows)
BG,INK,TEAL,SUB='#0B1F1D','#EEF7F5','#2DD4BF','#8FB5AE'; NEG='#5E7F79'; IDX='#EEF7F5'
bh=round(min(1350*0.17,1080*0.25)); TH=1350-bh
im=Image.new('RGB',(1080,TH),BG); dr=ImageDraw.Draw(im)
dr.text((72,70),'ALFACAT · THEME BASKETS',font=kit.F('Bold',26),fill=TEAL)
dr.text((72,108),'2026 so far, by theme',font=kit.F('ExtraBold',62),fill=INK)
dr.text((72,190),f'US stocks, change since 31 Dec 2025 · end-of-day close {int(last[8:])} Dec 2026',font=kit.F('Regular',27),fill=SUB)
x0=560; scale=(1080-72-110-x0)/max(r[1] for r in rows)
neg=min(r[1] for r in rows); x0=72+390+int(-neg*scale)+10 if neg<0 else x0
scale=(1080-72-120-x0)/max(r[1] for r in rows)
y=262; rh=76
for lab,val,k in rows:
    isidx=k in('VOO','QQQ'); col=IDX if isidx else (TEAL if val>=0 else NEG)
    f=kit.F('SemiBold' if not isidx else 'Bold',29)
    labs=lab if len(lab)<26 else lab.replace(' (AlfaCat Composite)','')
    dr.text((72,y+rh/2-4),labs,font=f,fill=INK,anchor='lm')
    if lab.startswith('All US'): dr.text((72,y+rh/2+26),'AlfaCat Composite',font=kit.F('Regular',21),fill=SUB,anchor='lm')
    w=int(val*scale)
    if val>=0: dr.rectangle((x0,y+20,x0+max(w,3),y+rh-28),fill=col); tx=x0+max(w,3)+12; anc='lm'
    else: dr.rectangle((x0+w,y+20,x0,y+rh-28),fill=col); tx=x0+12; anc='lm'
    s=f'{val:+.1f}%'.replace('-','−')
    dr.text((tx,y+rh/2-4),s,font=kit.F('Bold',30),fill=INK,anchor=anc)
    y+=rh
dr.line((x0,255,x0,y),fill='#2A4A46',width=2)
dr.text((72,y+14),"Theme baskets and the Composite are AlfaCat's own indices of US stocks.",font=kit.F('Regular',22),fill=SUB)
dr.text((72,y+44),'Index lines in white. Source: AlfaCat end-of-day data. Not investment advice.',font=kit.F('Regular',22),fill=SUB)
Image.new('RGB',(1080,1350),BG).save(W+'/_b2.png'); kit.apply_band(W+'/_b2.png',W+'/_b2o.png','alfacat','linkedin')
o=Image.open(W+'/_b2o.png').convert('RGB'); o.paste(im,(0,0)); o.save(OUT); print(kit.qr_check(OUT), y)
