import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,subprocess
S=SMM_ROOT; sys.path.insert(0,os.path.join(_HERE,'../kit')); import kit
from PIL import Image,ImageDraw,ImageFont
F=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',int(s))
BG=(11,31,29); INK=(238,247,245); TEAL=(45,212,191); SUB=(143,181,174); BOX=(20,48,45); RED=(255,120,110); GRN=(80,220,150)
clues=[('#3','US company by market value: $3.6 trillion'),('−26%','share price in 2026 so far'),('−43%','below its 52-week high'),
       ('+11.8%','on 17 Dec: the biggest jump of any $500B+ company'),('15.9','price ÷ earnings (P/E)')]
cols=[TEAL,RED,RED,GRN,TEAL]
W,H,fps=1080,1920,30; T0=1.4; st=1.5; tc=T0+st*len(clues); tr=tc+1.8; tend=tr+3.2
def frame(t):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    d.text((70,150),'GUESS THE STOCK',font=F('Bold',40),fill=TEAL)
    d.text((70,205),'5 clues. One company.',font=F('ExtraBold',78),fill=INK)
    y=360
    for k,(big,txt) in enumerate(clues):
        a=(t-(T0+st*k))/0.35
        if a<=0: break
        a=min(1,a); off=int((1-a)*40)
        d.rounded_rectangle((60,y+off,W-60,y+off+180),radius=26,fill=BOX)
        d.text((100,y+off+22),big,font=F('ExtraBold',72),fill=cols[k])
        # wrap txt
        words=txt.split(); lines=[];cur=''
        for w in words:
            tt=(cur+' '+w).strip()
            if d.textlength(tt,font=F('Medium',38))<560: cur=tt
            else: lines.append(cur);cur=w
        lines.append(cur)
        for i,l in enumerate(lines[:3]): d.text((400,y+off+34+i*48),l,font=F('Medium',38),fill=INK)
        y+=200
    if tc<=t<tr:
        n=3-int((t-tc)/0.6); d.text((W/2,1550),str(max(1,n)),font=F('Black',150),fill=TEAL,anchor='mm')
    if t>=tr:
        d.rounded_rectangle((60,1430,W-60,1670),radius=30,fill=TEAL)
        d.text((W/2,1510),'NVIDIA',font=F('Black',100),fill=BG,anchor='mm')
        d.text((W/2,1605),'NVDA · close 17 Dec 2026',font=F('SemiBold',38),fill=BG,anchor='mm')
    d.text((70,1760),'Data: AlfaCat, close 17 Dec 2026. Not investment advice.',font=F('Regular',28),fill=SUB)
    return im
for f in range(int(tend*fps)):
    frame(f/fps).save(f'{S}/nvda/fr/{f:04d}.png')
subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(fps),'-i',f'{S}/nvda/fr/%04d.png','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',f'{S}/nvda/raw.mp4'],check=True)
print(kit.add_endcard_video(f'{S}/nvda/raw.mp4',f'{S}/nvda/nvda_guess_the_stock_1080x1920.mp4','alfacat','9x16',3))
# cover = frame with all clues, no answer
frame(tc-0.01).save(f'{S}/nvda/nvda_cover_1080x1920.png')
# X / LinkedIn card 1200x1350? use 1080x1350 then band
im=Image.new('RGB',(1080,1350),BG); d=ImageDraw.Draw(im)
d.text((70,80),'NVIDIA · 17 DEC 2026',font=F('Bold',34),fill=TEAL)
d.text((70,135),'+11.8% in a day.',font=F('ExtraBold',84),fill=GRN)
d.text((70,235),'Still −26% this year.',font=F('ExtraBold',84),fill=RED)
rows=[('Market value','$3.6 trillion · #3 in the US'),('52-week range','$118.25 – $243.37'),('Close 17 Dec','$137.77 (43% below the high)'),('P/E','15.9'),('Beta','2.5: swings 2.5× the market')]
y=400
for k,v in rows:
    d.line((70,y-14,1010,y-14),fill=(40,70,66),width=2)
    d.text((70,y),k,font=F('Medium',36),fill=SUB); d.text((1010,y),v,font=F('SemiBold',36),fill=INK,anchor='ra'); y+=96
d.text((70,y+20),'The biggest one-day gain of any company',font=F('Regular',32),fill=SUB); d.text((70,y+62),'worth more than $500 billion.',font=F('Regular',32),fill=SUB)
d.text((70,1250),'Data: AlfaCat, close 17 Dec 2026. Educational, not investment advice.',font=F('Regular',26),fill=SUB)
im.save(f'{S}/nvda/card_src.png')
for p,s in [('x','x'),('linkedin','li'),('threads','th')]:
    o=f'{S}/nvda/nvda_day_{s}.png'; kit.apply_band(f'{S}/nvda/card_src.png',o,'alfacat',p); print(o.split('/')[-1],kit.qr_check(o))
