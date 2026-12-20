import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)'); _REPO=os.path.normpath(os.path.join(_HERE,'../../../..'))
import sys,json,math,subprocess
S=SMM_ROOT; sys.path.insert(0,os.path.join(_HERE,'../kit')); import kit
from PIL import Image,ImageDraw,ImageFont
F=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',int(s))
G={'USA':('USA','am'),'CHN':('China','as'),'DEU':('Germany','eu'),'JPN':('Japan','as'),'GBR':('UK','eu'),'IND':('India','as'),'FRA':('France','eu'),'RUS':('Russia','eu'),'ITA':('Italy','eu'),'BRA':('Brazil','am'),'CAN':('Canada','am'),'KOR':('S. Korea','as'),'MEX':('Mexico','am'),'AUS':('Australia','oc'),'TUR':('Türkiye','as'),'IDN':('Indonesia','as'),'SAU':('Saudi Arabia','as'),'ARG':('Argentina','am'),'ZAF':('South Africa','af')}
COL={'am':(255,176,0),'as':(255,95,109),'eu':(92,160,255),'oc':(80,220,170),'af':(190,140,255)}
def load(f):
    r={}
    for x in json.load(open(f'{_REPO}/src/data/macro/{f}.json'))['data']:
        if x['period']=='2026' and x['iso'] in G: r[x['iso']]=x['value']
    return r
gdp=load('imf-gdp-usd'); pc=load('imf-gdp-per-capita'); gr=load('imf-gdp-growth')
BG=(23,25,31); FG=(255,255,255); SUB=(154,160,171); GRID=(48,52,62)
def chart(W,H,x0,y0,x1,y1,t=1.0,shown=None,hl=None,SS=2):
    """returns RGBA layer of the plot area drawn at SS supersampling"""
    im=Image.new('RGB',(W*SS,H*SS),BG); d=ImageDraw.Draw(im)
    lx=lambda v: x0+(math.log10(v)-math.log10(2000))/(math.log10(190000)-math.log10(2000))*(x1-x0)
    ly=lambda v: y1-(v-(-4))/(8-(-4))*(y1-y0)
    for v,l in [(3000,'$3K'),(10000,'$10K'),(30000,'$30K'),(100000,'$100K')]:
        x=lx(v); d.line([(x*SS,y0*SS),(x*SS,y1*SS)],fill=GRID,width=2); d.text((x*SS,(y1+14)*SS),l,font=F('Medium',22*SS),fill=SUB,anchor='ma')
    for v in [-2,0,2,4,6]:
        y=ly(v); d.line([(x0*SS,y*SS),(x1*SS,y*SS)],fill=(90,96,110) if v==0 else GRID,width=3 if v==0 else 2); d.text(((x0-12)*SS,y*SS),f'{v:+d}%' if v else '0%',font=F('Medium',22*SS),fill=SUB,anchor='rm')
    order=sorted(G,key=lambda i:-gdp[i])
    for i in order:
        if shown is not None and i not in shown: continue
        k=shown[i] if shown is not None else 1.0
        r=math.sqrt(gdp[i])/math.sqrt(32642)*105*k
        x,y=lx(pc[i]),ly(gr[i]); c=COL[G[i][1]]
        fill=tuple(int(BG[j]+(c[j]-BG[j])*0.55) for j in range(3))
        d.ellipse(((x-r)*SS,(y-r)*SS,(x+r)*SS,(y+r)*SS),fill=fill,outline=c,width=3*SS)
    LAB={'USA':(26,52,'mm'),'CHN':(0,0,'mm'),'IND':(0,-40,'mb'),'DEU':(-12,-40,'rb'),'JPN':(-36,0,'rm'),'GBR':(-40,-2,'rm'),'FRA':(0,32,'ma'),'ITA':(-16,30,'ra'),'CAN':(30,16,'la'),'AUS':(26,-30,'lb'),'KOR':(0,-28,'mb'),'RUS':(0,30,'ma'),'BRA':(-28,-8,'rb'),'MEX':(-30,8,'rm'),'TUR':(0,-26,'mb'),'IDN':(0,-28,'mb'),'SAU':(0,-26,'mb'),'ARG':(16,4,'lm'),'ZAF':(0,20,'ma')}
    for i in order:
        if shown is not None and (i not in shown or shown[i]<0.99): continue
        x,y=lx(pc[i]),ly(gr[i]); dx,dy,an=LAB[i]
        big=i in('USA','CHN')
        d.text(((x+dx)*SS,(y+dy)*SS),G[i][0],font=F('Bold',(28 if big else 23)*SS),fill=FG,anchor=an,stroke_width=3*SS,stroke_fill=BG)
    return im.resize((W,H),Image.LANCZOS)
def legend(d,x,y,fs=22):
    for k,l in [('am','Americas'),('eu','Europe'),('as','Asia'),('oc','Oceania'),('af','Africa')]:
        d.ellipse((x,y-9,x+18,y+9),fill=COL[k]); d.text((x+26,y),l,font=F('Medium',fs),fill=SUB,anchor='lm'); x+=38+d.textlength(l,font=F('Medium',fs))+18
# ---- still 1080x1350
def still(W,H,name,plats):
    im=chart(W,H,110,300,W-50,H-190); d=ImageDraw.Draw(im)
    d.text((60,50),'G20 · IMF WORLD ECONOMIC OUTLOOK, OCT 2026',font=F('Bold',24),fill=(255,176,0))
    d.text((60,88),'Big, rich or fast?',font=F('ExtraBold',64),fill=FG)
    d.text((60,168),'Bubble = size of the economy. Right = richer per person.',font=F('Regular',28),fill=SUB)
    d.text((60,204),'Up = growing faster in 2026.',font=F('Regular',28),fill=SUB)
    legend(d,110,262)
    d.text((W-50,H-120),'GDP per person, US$ (log scale) →',font=F('Medium',22),fill=SUB,anchor='ra')
    d.text((60,H-80),'Real GDP growth 2026, GDP and GDP per person at current prices. 19 member countries.',font=F('Regular',20),fill=SUB)
    d.text((60,H-52),'Source: IMF World Economic Outlook, October 2026.',font=F('Regular',20),fill=SUB)
    src=f'{S}/g20b/{name}_src.png'; im.save(src)
    for p,suf in plats:
        o=f'{S}/g20b/g20_bubbles_{suf}.png'; kit.apply_band(src,o,'bulldozer',p); print(o.split('/')[-1],kit.qr_check(o))
still(1080,1350,'feed',[('instagram','ig'),('x','x'),('threads','th'),('linkedin','li'),('facebook','fb')])
# ---- video 1080x1920, 30fps
W,H=1080,1920; fps=30
seq=sorted(G,key=lambda i:gr[i])   # slowest first, India last
T0=1.6; step=0.36; pop=0.3; tend=T0+step*len(seq)+2.6
n=int(tend*fps)
for f in range(n):
    t=f/fps; shown={}
    for k,i in enumerate(seq):
        a=(t-(T0+k*step))/pop
        if a>0: shown[i]=min(1,a)*(1.12 if 0.7<a<1.3 else 1) if a<1.3 else 1.0
    im=chart(W,H,120,470,W-50,H-330,shown=shown,SS=1 if f%1 else 2); d=ImageDraw.Draw(im)
    d.text((60,110),'G20 ECONOMIES · 2026',font=F('Bold',30),fill=(255,176,0))
    d.text((60,160),'Which one is growing',font=F('ExtraBold',76),fill=FG); d.text((60,246),'fastest?',font=F('ExtraBold',76),fill=FG)
    d.text((60,360),'Bubble = size · right = richer · up = faster',font=F('Regular',30),fill=SUB)
    legend(d,120,430,20)
    cur=[i for i in seq if i in shown]
    if cur:
        i=cur[-1]; last=len(cur)==len(seq)
        txt=f'{G[i][0]}  {gr[i]:+.1f}%'
        d.text((W/2,H-240),txt,font=F('ExtraBold',72 if last else 56),fill=(255,176,0) if last else FG,anchor='mm')
        if last and t>T0+step*len(seq)+0.5: d.text((W/2,H-160),'Did you guess it?',font=F('SemiBold',38),fill=SUB,anchor='mm')
    d.text((60,H-90),'Source: IMF World Economic Outlook, Oct 2026',font=F('Regular',22),fill=SUB)
    im.save(f'{S}/g20b/fr/{f:04d}.png')
subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(fps),'-i',f'{S}/g20b/fr/%04d.png','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',f'{S}/g20b/raw.mp4'],check=True)
print(kit.add_endcard_video(f'{S}/g20b/raw.mp4',f'{S}/g20b/g20_fastest_1080x1920.mp4','bulldozer','9x16',3))
print({G[i][0]:gr[i] for i in seq})
