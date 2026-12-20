import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,subprocess
S=SMM_ROOT; sys.path.insert(0,os.path.join(_HERE,'../kit')); import kit
from PIL import Image,ImageDraw,ImageFont
F=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',int(s))
BG=(11,31,29); INK=(238,247,245); TEAL=(45,212,191); SUB=(143,181,174); BOX=(20,48,45); RED=(255,120,110); GRN=(80,220,150)
clues=[('$2T+','market value: past $2 trillion for the first time'),('+27%','in the week to 18 Dec'),('+12.8%','on Friday 18 Dec, to a record close'),('$155','record closing price, $155.07'),('NDX','joins the Nasdaq-100 next week')]
cols=[TEAL,GRN,GRN,TEAL,TEAL]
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
        d.text((W/2,1510),'ANTHROPIC',font=F('Black',96),fill=BG,anchor='mm')
        d.text((W/2,1605),'ANT · Nasdaq · close 18 Dec 2026',font=F('SemiBold',38),fill=BG,anchor='mm')
    d.text((70,1760),'Source: Nasdaq close 18 Dec 2026 (Yahoo Finance, Benzinga). Not advice.',font=F('Regular',28),fill=SUB)
    return im
for f in range(int(tend*fps)):
    frame(f/fps).save(f'{S}/ant/fr/{f:04d}.png')
subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(fps),'-i',f'{S}/ant/fr/%04d.png','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',f'{S}/ant/raw.mp4'],check=True)
print(kit.add_endcard_video(f'{S}/ant/raw.mp4',f'{S}/ant/ant_guess_the_stock_1080x1920.mp4','alfacat','9x16',3))
# cover = frame with all clues, no answer
frame(tc-0.01).save(f'{S}/ant/ant_cover_1080x1920.png')
# X / LinkedIn card 1200x1350? use 1080x1350 then band
im=Image.new('RGB',(1080,1350),BG); d=ImageDraw.Draw(im)
d.text((70,80),'ANTHROPIC (ANT) · WEEK TO 18 DEC 2026',font=F('Bold',32),fill=TEAL)
d.text((70,135),'+27% in a week.',font=F('ExtraBold',84),fill=GRN)
d.text((70,235),'Past $2 trillion.',font=F('ExtraBold',84),fill=INK)
rows=[('Friday 18 Dec','+12.8%'),('Close','$155.07, a record'),('Market value','above $2 trillion, a first'),('S&P 500, same week','about +3%'),('Next','joins the Nasdaq-100')]
y=400
for k,v in rows:
    d.line((70,y-14,1010,y-14),fill=(40,70,66),width=2)
    d.text((70,y),k,font=F('Medium',36),fill=SUB); d.text((1010,y),v,font=F('SemiBold',36),fill=INK,anchor='ra'); y+=96
d.text((70,y+20),'About nine times the S&P 500 gain that week.',font=F('Regular',32),fill=SUB)
d.text((70,1210),'Sources: Nasdaq close via Yahoo Finance, Benzinga, CNBC.',font=F('Regular',26),fill=SUB)
d.text((70,1250),'Educational, not investment advice.',font=F('Regular',26),fill=SUB)
im.save(f'{S}/ant/card_src.png')
for p,s in [('x','x'),('linkedin','li'),('threads','th')]:
    o=f'{S}/ant/ant_week_{s}.png'; kit.apply_band(f'{S}/ant/card_src.png',o,'alfacat',p); print(o.split('/')[-1],kit.qr_check(o))
