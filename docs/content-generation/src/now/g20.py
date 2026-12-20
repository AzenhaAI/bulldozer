import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)'); _REPO=os.path.normpath(os.path.join(_HERE,'../../../..'))
import sys,json
S=SMM_ROOT; sys.path.insert(0,os.path.join(_HERE,'../kit')); import kit
from PIL import Image,ImageDraw,ImageFont
F=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',int(s))
G20=['USA','CHN','DEU','JPN','GBR','IND','FRA','RUS','ITA','BRA','CAN','KOR','MEX','AUS','TUR','IDN','SAU','ARG','ZAF']
NAME={'USA':'USA','CHN':'China','DEU':'Germany','JPN':'Japan','GBR':'UK','IND':'India','FRA':'France','RUS':'Russia','ITA':'Italy','BRA':'Brazil','CAN':'Canada','KOR':'South Korea','MEX':'Mexico','AUS':'Australia','TUR':'Türkiye','IDN':'Indonesia','SAU':'Saudi Arabia','ARG':'Argentina','ZAF':'South Africa'}
def load(f):
    d=json.load(open(f'{_REPO}/src/data/macro/{f}.json'))['data']; r={}
    for x in d:
        if x['period']=='2026': r[x['iso']]=x['value']
    return r
gdp=load('imf-gdp-usd'); pc=load('imf-gdp-per-capita')
A=sorted(G20,key=lambda i:-gdp[i]); B=sorted(G20,key=lambda i:-pc[i])
ra={i:A.index(i)+1 for i in G20}; rb={i:B.index(i)+1 for i in G20}
json.dump({'gdp':[(i,gdp[i]) for i in A],'pc':[(i,pc[i]) for i in B]},open('g20.json','w'))
W,H=1080,1500; BG=(23,25,31); FG=(255,255,255); AC=(255,176,0); SUB=(154,160,171); LINE=(58,63,74)
im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
d.text((60,50),'G20 · IMF WORLD ECONOMIC OUTLOOK, OCT 2026',font=F('Bold',24),fill=AC)
d.text((60,90),'Same 19 countries,',font=F('ExtraBold',58),fill=FG)
d.text((60,156),'two rankings',font=F('ExtraBold',58),fill=FG)
top=290; rowh=56; xl=60; xr=W-60
d.text((xl,top-44),'By total GDP, 2026',font=F('SemiBold',26),fill=SUB)
d.text((xr,top-44),'By GDP per person',font=F('SemiBold',26),fill=SUB,anchor='ra')
fmtT=lambda v:f'${v/1000:.2f}T' if v>=1000 else f'${v:.0f}B'
fmtK=lambda v:f'${v/1000:.1f}K'
movers={'AUS','IND','CHN','CAN'}
ly=lambda r: top+(r-1)*rowh+rowh//2
# connector lines first
for i in G20:
    c=AC if i in movers else LINE; w=4 if i in movers else 2
    d.line([(450,ly(ra[i])),(630,ly(rb[i]))],fill=c,width=w)
for i in A:
    y=ly(ra[i]); hl=i in movers
    d.text((xl,y),f'{ra[i]:>2}',font=F('SemiBold',26),fill=SUB,anchor='lm')
    d.text((xl+44,y),NAME[i],font=F('Bold' if hl else 'Medium',28),fill=AC if hl else FG,anchor='lm')
    d.text((440,y),fmtT(gdp[i]),font=F('Regular',25),fill=SUB,anchor='rm')
for i in B:
    y=ly(rb[i]); hl=i in movers
    d.text((640,y),fmtK(pc[i]),font=F('Regular',25),fill=SUB,anchor='lm')
    d.text((xr-44,y),NAME[i],font=F('Bold' if hl else 'Medium',28),fill=AC if hl else FG,anchor='rm')
    d.text((xr,y),f'{rb[i]:>2}',font=F('SemiBold',26),fill=SUB,anchor='rm')
y=top+19*rowh+30
d.text((60,y),'GDP at current prices, US dollars, 2026. Source: IMF World Economic Outlook,',font=F('Regular',22),fill=SUB)
d.text((60,y+30),'October 2026. 19 member countries; the EU and the African Union are not ranked.',font=F('Regular',22),fill=SUB)
src=S+'/now/g20_src.png'; im.save(src)
for plat,suf in [('x','x'),('linkedin','li'),('threads','th')]:
    out=S+f'/now/g20_gdp_vs_per_person_{suf}.png'; kit.apply_band(src,out,'bulldozer',plat); print(out.split('/')[-1],kit.qr_check(out))
print('ranks',{i:(ra[i],rb[i]) for i in movers})
