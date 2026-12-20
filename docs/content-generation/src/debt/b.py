import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)'); _REPO=os.path.normpath(os.path.join(_HERE,'../../../..'))
import sys,json,subprocess
S=SMM_ROOT; sys.path.insert(0,os.path.join(_HERE,'../kit')); import kit
from PIL import Image,ImageDraw,ImageFont
F=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',int(s))
NAME={'USA':'USA','CHN':'China','DEU':'Germany','JPN':'Japan','GBR':'UK','IND':'India','FRA':'France','RUS':'Russia','ITA':'Italy','BRA':'Brazil','CAN':'Canada','KOR':'South Korea','MEX':'Mexico','AUS':'Australia','TUR':'Türkiye','IDN':'Indonesia','SAU':'Saudi Arabia','ARG':'Argentina','ZAF':'South Africa'}
v={}
for x in json.load(open(_REPO+'/src/data/macro/imf-govt-debt.json'))['data']:
    if x['period']=='2026' and x['iso'] in NAME: v[x['iso']]=x['value']
order=sorted(v,key=lambda i:v[i])  # lowest first
print([(NAME[i],v[i]) for i in order])
BG=(23,25,31); FG=(255,255,255); AC=(255,176,0); SUB=(154,160,171); BAR=(70,76,90)
W,H,fps=1080,1920,30; T0=1.6; st=0.42; n=len(order); tq=T0+st*n; tr=tq+1.8; tend=tr+3.0
mx=max(v.values())
def frame(t):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    d.text((70,120),'G20 · IMF, 2026',font=F('Bold',34),fill=AC)
    d.text((70,170),'Which G20 country',font=F('ExtraBold',80),fill=FG); d.text((70,262),'owes the most?',font=F('ExtraBold',80),fill=FG)
    d.text((70,370),'Government debt, % of GDP',font=F('Regular',34),fill=SUB)
    top=450; rh=58; x0=330; x1=W-160
    shown=[i for k,i in enumerate(order) if t>=T0+st*k]
    # draw highest at top: rank list by value desc among shown
    for r,i in enumerate(sorted(shown,key=lambda i:-v[i])):
        y=top+r*rh; last=(i==order[-1])
        hide=(last and t<tr)
        d.text((x0-20,y+rh/2),NAME[i] if not hide else '???',font=F('Bold' if last else 'Medium',32),fill=AC if (last and not hide) else FG,anchor='rm')
        w=(x1-x0)*v[i]/mx
        d.rounded_rectangle((x0,y+10,x0+w,y+rh-10),radius=8,fill=AC if last else BAR)
        d.text((x0+w+12,y+rh/2),f'{v[i]:.0f}%',font=F('SemiBold',30),fill=FG,anchor='lm')
    if tq<=t<tr:
        c=3-int((t-tq)/0.6); d.text((W/2,1640),f'Guess the top one… {max(1,c)}',font=F('Bold',52),fill=AC,anchor='mm')
    if t>=tr:
        d.text((W/2,1640),f'{NAME[order[-1]]}: {v[order[-1]]:.0f}% of GDP',font=F('ExtraBold',64),fill=AC,anchor='mm')
        d.text((W/2,1720),'Did you guess it?',font=F('SemiBold',40),fill=SUB,anchor='mm')
    d.text((70,1820),'Source: IMF World Economic Outlook, Oct 2026 · general government gross debt',font=F('Regular',24),fill=SUB)
    return im
for f in range(int(tend*fps)): frame(f/fps).save(f'{S}/debt/fr/{f:04d}.png')
subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(fps),'-i',f'{S}/debt/fr/%04d.png','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',f'{S}/debt/raw.mp4'],check=True)
print(kit.add_endcard_video(f'{S}/debt/raw.mp4',f'{S}/debt/g20_debt_quiz_1080x1920.mp4','bulldozer','9x16',3))
frame(tq+0.1).save(f'{S}/debt/cover.png')
frame(tend-0.1).save(f'{S}/debt/final_src.png')
