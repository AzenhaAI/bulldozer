import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)'); _REPO=os.path.normpath(os.path.join(_HERE,'../../../../..'))
import sys,json; sys.path.insert(0,os.path.join(_HERE,'../../kit')); import kit
from PIL import Image,ImageDraw
S=SMM_ROOT; D=S+'/program/m/d'; T=S+'/work/b1229/tmp'
M=_REPO+'/src/data/macro/'
BG='#17191F'; W_='#FFFFFF'; AC='#FFB000'; SUB='#9AA0AB'; GRID='#2A2D36'; F=kit.F
def L(f): return json.load(open(M+f))['data']
def wrap(d,t,f,w):
    out=[];cur=''
    for wd in t.split():
        c=(cur+' '+wd).strip()
        if d.textlength(c,font=f)<=w: cur=c
        else: out.append(cur);cur=wd
    out.append(cur);return out
# ---------- X chart: growth of 10 largest economies
gdp={r['entity']:r['value'] for r in L('imf-gdp-usd.json') if r['period']=='2026'}
gr={r['entity']:r['value'] for r in L('imf-gdp-growth.json') if r['period']=='2026'}
top=sorted(gdp,key=lambda e:-gdp[e])[:10]
rows=sorted(top,key=lambda e:-gr[e]); json.dump({e:[gdp[e],gr[e]] for e in top},open(T+'/growth_rows.json','w'))
W,H=1600,1000; im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); x0=80
d.text((x0,70),'BULLDOZER STATS · 2026 IN ONE CHART',font=F('SemiBold',26),fill=AC,anchor='lm')
d.text((x0,135),'How fast the 10 largest economies grew in 2026',font=F('ExtraBold',54),fill=W_,anchor='lm')
d.text((x0,192),'Real GDP growth, %. Countries ranked by 2026 GDP in US$ make the top 10.',font=F('Regular',28),fill=SUB,anchor='lm')
lx=330; rx=1400; mx=8.0; top_y=250; rh=62
sc=lambda v:lx+(rx-lx)*v/mx
for v in range(0,9,2):
    d.line((sc(v),top_y-10,sc(v),top_y+rh*10),fill=GRID,width=2)
    d.text((sc(v),top_y+rh*10+22),f'{v}%',font=F('Medium',22),fill=SUB,anchor='mm')
for i,e in enumerate(rows):
    y=top_y+i*rh+rh/2
    d.text((lx-20,y),e,font=F('SemiBold',30),fill=W_,anchor='rm')
    d.rounded_rectangle((lx,y-20,max(sc(gr[e]),lx+8),y+20),4,fill=AC)
    d.rectangle((lx,y-20,lx+5,y+20),fill=AC)
    d.text((sc(gr[e])+14,y),f'{gr[e]:+.1f}%'.replace('+','+'),font=F('Bold',30),fill=W_,anchor='lm')
d.text((x0,H-50),'Source: IMF World Economic Outlook, October 2026 (2026 = IMF estimate). Portugal: +2.1%.',font=F('Regular',24),fill=SUB,anchor='lm')
im.save(T+'/x_raw.png'); kit.apply_band(T+'/x_raw.png',D+'/1230-x-growth-2026.png','bulldozer','x'); print('x',kit.qr_check(D+'/1230-x-growth-2026.png'))
# ---------- facts
pop={r['entity']:r['value'] for r in L('imf-population.json') if r['period']=='2026'}
gpi=[r for r in L('gpi-global-peace.json') if r['period']=='2025']; gpi.sort(key=lambda r:r['value'])
le=[r for r in L('wb-life-expectancy.json') if r['period']=='2024']; le.sort(key=lambda r:-r['value'])
ren=[r['entity'] for r in L('owid-renewables.json') if r['period']=='2024' and r['value']>=99.95]
gmax=max(gr,key=lambda e:gr[e])
facts=dict(pop=pop['India'],gdp=gdp['United States'],gmax=(gmax,gr[gmax],len(gr)),gpi=(gpi[0]['entity'],gpi[0]['value'],len(gpi)),le=(le[0]['entity'],le[0]['value'],len(le)),ren=(len(ren),ren))
print(facts); json.dump(facts,open(T+'/facts.json','w'))
SLIDES=[
 ('India','1.48 billion','people: the most populous country in 2026','IMF World Economic Outlook, Oct 2026 (2026 estimate)'),
 ('United States','$32.6 trillion','GDP: the largest economy in 2026, in current US dollars','IMF World Economic Outlook, Oct 2026 (2026 estimate)'),
 ('Guyana','+22.3%',f'real GDP growth in 2026: the fastest of {facts["gmax"][2]} economies','IMF World Economic Outlook, Oct 2026 (2026 estimate)'),
 ('Iceland','1.095',f'Global Peace Index score: the most peaceful of {facts["gpi"][2]} countries (lower = more peaceful)','Global Peace Index 2025, Institute for Economics & Peace, via QoG'),
 ('Monaco','86.5 years',f'life expectancy at birth: the longest of {facts["le"][2]} countries and territories','World Bank Open Data, 2024'),
]
assert abs(facts['pop']-1476.626)<.01 and facts['gmax'][1]==22.3 and facts['gpi'][0]=='Iceland' and facts['le'][0]=='Monaco'
# ---------- carousel 1080x1350
def slide(i):
    W,H=1080,1350; im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); x=90
    d.text((x,110),'THE WORLD AT NEW YEAR',font=F('SemiBold',30),fill=AC,anchor='lm')
    d.text((W-90,110),f'{i+1}/6',font=F('SemiBold',30),fill=SUB,anchor='rm')
    if i==0:
        y=330
        for ln in ['2026 in','5 numbers']: d.text((x,y),ln,font=F('Black',140),fill=W_,anchor='lm'); y+=165
        y+=40
        for ln in wrap(d,'The most people, the biggest economy, the fastest growth, the most peace and the longest lives.',F('Regular',44),880):
            d.text((x,y),ln,font=F('Regular',44),fill=SUB,anchor='lm'); y+=60
        d.text((x,1180),'Swipe →',font=F('Bold',48),fill=AC,anchor='lm')
    else:
        c,big,lab,src=SLIDES[i-1]
        d.text((x,330),c,font=F('Bold',64),fill=W_,anchor='lm')
        fs=170
        while d.textlength(big,font=F('Black',fs))>900: fs-=6
        d.text((x,520),big,font=F('Black',fs),fill=AC,anchor='lm')
        y=690
        for ln in wrap(d,lab,F('Medium',46),880): d.text((x,y),ln,font=F('Medium',46),fill=W_,anchor='lm'); y+=62
        if i==5:
            y+=60
            for ln in wrap(d,'Where does your country land? 300+ public datasets, a source under every number.',F('Regular',40),880):
                d.text((x,y),ln,font=F('Regular',40),fill=SUB,anchor='lm'); y+=54
        d.line((x,1160,W-x,1160),fill=GRID,width=2)
        for j,ln in enumerate(wrap(d,'Source: '+src,F('Regular',30),900)): d.text((x,1205+j*40),ln,font=F('Regular',30),fill=SUB,anchor='lm')
    p=f'{T}/c{i+1}.png'; im.save(p); return p
for i in range(6):
    p=slide(i)
    for tag,pl in (('ig','instagram'),('fb','facebook')):
        o=f'{D}/1229-bd-newyear-0{i+1}-{tag}.png'; kit.apply_band(p,o,'bulldozer',pl); print(o[-26:],kit.qr_check(o))
# ---------- pin 1000x1500
W,H=1000,1500; im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); x=70
d.text((x,90),'WORLD DATA · NEW YEAR',font=F('SemiBold',28),fill=AC,anchor='lm')
d.text((x,170),'The world at New Year',font=F('Black',76),fill=W_,anchor='lm')
d.text((x,245),'5 numbers to end 2026',font=F('Bold',48),fill=SUB,anchor='lm')
P=[('1.48 bn','people in India, the most populous country','IMF WEO Oct 2026'),
   ('$32.6 tn','GDP of the United States, the largest economy','IMF WEO Oct 2026'),
   ('+22.3%','growth in Guyana, the fastest of 191 economies','IMF WEO Oct 2026'),
   ('1.095','Iceland, the most peaceful of 160 countries','Global Peace Index 2025'),
   (str(facts['ren'][0]),'countries made all their electricity from renewables','Our World in Data, 2024')]
y=330
for big,lab,src in P:
    d.rounded_rectangle((x-20,y,W-50,y+190),18,fill='#20232B')
    d.text((x+10,y+70),big,font=F('Black',72),fill=AC,anchor='lm')
    yy=y+128
    for ln in wrap(d,lab,F('Medium',32),820): d.text((x+10,yy),ln,font=F('Medium',32),fill=W_,anchor='lm'); yy+=40
    d.text((W-80,y+70),src,font=F('Regular',22),fill=SUB,anchor='rm')
    y+=212
d.text((x,y+25),'2026 values for IMF data are IMF estimates.',font=F('Regular',24),fill=SUB,anchor='lm')
im.save(T+'/pin.png'); o=D+'/1229-pin-world-new-year.png'; kit.apply_band(T+'/pin.png',o,'bulldozer','pinterest'); print('pin',kit.qr_check(o))
