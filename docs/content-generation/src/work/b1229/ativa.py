import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,json,subprocess; sys.path.insert(0,os.path.join(_HERE,'../../kit')); import kit
from PIL import Image,ImageDraw
S=SMM_ROOT; D=S+'/program/m/d'; T=S+'/work/b1229/tmp'
BG='#1F4D32'; INK='#F5F2EA'; GOLD='#FFD229'; SUB='#B9CBB9'; BOX='#2A5C3E'; F=kit.F
def wrap(d,t,f,w):
    out=[];cur=''
    for wd in t.split():
        c=(cur+' '+wd).strip()
        if d.textlength(c,font=f)<=w: cur=c
        else: out.append(cur);cur=wd
    out.append(cur);return out
def para(d,x,y,t,f,col,w,lh):
    for ln in wrap(d,t,f,w): d.text((x,y),ln,font=f,fill=col,anchor='lm'); y+=lh
    return y
def ship(d,cx,cy,s=1.0):
    d.polygon([(cx-110*s,cy),(cx+110*s,cy),(cx+80*s,cy+34*s),(cx-80*s,cy+34*s)],fill=INK)
    d.rectangle((cx-70*s,cy-26*s,cx+60*s,cy),fill=SUB); d.rectangle((cx-40*s,cy-50*s,cx+30*s,cy-26*s),fill='#8FAE96')
    d.rectangle((cx+38*s,cy-62*s,cx+54*s,cy-26*s),fill=GOLD)
# ---------------- r07 reel slides 1080x1920
W,H=1080,1920; x=96
def base(eyebrow):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    d.text((x,300),eyebrow,font=F('Bold',38),fill=GOLD,anchor='lm'); return im,d
sl=[]
im,d=base('NEW YEAR ON MADEIRA')
y=420
for ln in ['Cruise ships','for New Year’s Eve']: d.text((x,y),ln,font=F('Black',104),fill=INK,anchor='lm'); y+=122
ship(d,x+120,y+130,1.3)
para(d,x,y+330,'Which ships the port expects from 30 December to 1 January.',F('Regular',50),SUB,880,68)
sl.append(im)
days=[('WED 30 DECEMBER',[('Mein Schiff Relax','07:00 – 22:00'),('Balmoral','arrives 14:00, stays overnight')]),
      ('THU 31 DECEMBER · NEW YEAR’S EVE',[('Balmoral','in port until 23:59'),('Mein Schiff 3','07:00 – 01:00'),('Ventura','08:00 – 02:00'),('Hamburg','from 08:00, at anchor'),('Santa Maria Manuela','tall ship, from 08:00, at anchor')]),
      ('FRI 1 JANUARY',[('Mein Schiff 7','arrives 01:30, leaves on 2 January')])]
for ey,rows in days:
    im,d=base(ey); y=420
    for n,t in rows:
        d.rounded_rectangle((x-24,y,W-x+24,y+170),24,fill=BOX)
        d.text((x+10,y+60),n,font=F('ExtraBold',58),fill=INK,anchor='lm')
        d.text((x+10,y+122),t,font=F('Medium',42),fill=GOLD,anchor='lm'); y+=192
    d.text((x,H-240),'Port schedule: APRAM, as of 16 December 2026',font=F('Regular',34),fill=SUB,anchor='lm')
    sl.append(im)
im,d=base('CHECK ON THE DAY')
y=para(d,x,470,'Schedules change.',F('Black',96),INK,900,118)
y=para(d,x,y+40,'Every ship, day by day, with its times, in Madeira Ativa.',F('Medium',56),INK,880,76)
d.text((x,y+80),'azenha.ai/ativa/ships',font=F('Bold',56),fill=GOLD,anchor='lm')
d.text((x,H-240),'Port schedule: APRAM, as of 16 December 2026',font=F('Regular',34),fill=SUB,anchor='lm')
sl.append(im)
durs=[3.2,3.6,5.6,3.2,3.4]
paths=[]
for i,im in enumerate(sl): p=f'{T}/r07_{i}.png'; im.save(p); paths.append(p)
sl[0].save(D+'/1230-r07-ships-cover.png')
# build with xfade
inp=[];
for p,du in zip(paths,durs): inp+=['-loop','1','-t',str(du),'-i',p]
fc='';prev='[0:v]';off=0;XF=0.4
for i in range(1,len(paths)):
    off+=durs[i-1]-XF; o=f'[x{i}]'; fc+=f'{prev}[{i}:v]xfade=transition=fade:duration={XF}:offset={off:.2f}{o};'; prev=o
fc+=f'{prev}format=yuv420p,fps=30[v]'
0 and subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',fc,'-map','[v]','-c:v','libx264','-crf','20','-r','30',T+'/r07_raw.mp4'],check=True)
#print(kit.add_endcard_video(T+'/r07_raw.mp4',D+'/1230-r07-ships-reel.mp4','ativa','9x16',3))
# ---------------- NYE post 1080x1350
def nye(W,H,story=False):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); x=86; y=110 if not story else 260
    d.text((x,y),'31 DECEMBER · MIDNIGHT',font=F('Bold',36),fill=GOLD,anchor='lm'); y+=105
    for ln in ['Midnight','over Madeira']: d.text((x,y),ln,font=F('Black',112),fill=INK,anchor='lm'); y+=118
    y+=60
    d.text((x,y),'8',font=F('Black',150),fill=GOLD,anchor='lm'); d.text((x+230,y),'58',font=F('Black',150),fill=GOLD,anchor='lm'); y+=105
    d.text((x,y),'minutes',font=F('Regular',42),fill=INK,anchor='lm'); d.text((x+230,y),'launch sites',font=F('Regular',42),fill=INK,anchor='lm'); y+=70
    d.text((x,y),'26 on the slopes above the bay · 25 along the shore',font=F('Medium',34),fill=SUB,anchor='lm'); d.text((x,y+46),'5 at sea · 2 on Porto Santo',font=F('Medium',34),fill=SUB,anchor='lm'); y+=46*2+30
    y=para(d,x,y,'Guinness World Records, 2006: the largest fireworks display in the world.',F('SemiBold',40),INK,900,54)+24
    y=para(d,x,y,'Four cruise ships and the tall ship Santa Maria Manuela are on the port schedule for 31 December.',F('Regular',40),INK,900,54)+30
    if story:
        y=para(d,x,y+40,'Every ship, day by day, in Madeira Ativa',F('Bold',46),GOLD,900,60)
    para(d,x,y,'Programme: Events Madeira. Ship calls: APRAM. Checked 16 Dec 2026.',F('Regular',28),SUB,900,38)
    return im
nye(1080,1350).save(T+'/nye.png')
for tag,pl in (('ig','instagram'),('fb','facebook')):
    o=f'{D}/1231-nye-{tag}.png'; kit.apply_band(T+'/nye.png',o,'ativa',pl); print(o[-20:],kit.qr_check(o))
nye(1080,1920,True).save(T+'/nyes.png'); o=D+'/1231-nye-story.png'; kit.apply_band(T+'/nyes.png',o,'ativa','instagram'); print('story',kit.qr_check(o))
# ---------------- NYE pin 1000x1500
W,H=1000,1500; im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); x=70
d.text((x,90),'MADEIRA TRAVEL TIPS · 31 DECEMBER',font=F('Bold',28),fill=GOLD,anchor='lm')
d.text((x,175),'New Year fireworks',font=F('Black',78),fill=INK,anchor='lm')
d.text((x,258),'on Madeira, in numbers',font=F('Bold',54),fill=SUB,anchor='lm')
y=305
for big,lab in [('8 min','of fireworks at midnight'),('58','launch sites around the bay, at sea and on Porto Santo')]:
    d.rounded_rectangle((x-20,y,W-50,y+165),20,fill=BOX)
    d.text((x+10,y+60),big,font=F('Black',74),fill=GOLD,anchor='lm'); para(d,x+10,y+120,lab,F('Medium',30),INK,840,36); y+=180
# breakdown bars
d.rounded_rectangle((x-20,y,W-50,y+300),20,fill=BOX); yy=y+48
d.text((x+10,yy),'Where the 58 sites are',font=F('Bold',36),fill=INK,anchor='lm'); yy+=60
for n,lab in [(26,'slopes above the bay'),(25,'along the shore'),(5,'at sea'),(2,'Porto Santo')]:
    d.text((x+10,yy),str(n),font=F('Black',40),fill=GOLD,anchor='lm')
    bw=int(430*n/26); d.rounded_rectangle((x+80,yy-14,x+80+max(bw,8),yy+14),4,fill=GOLD)
    d.text((x+80+max(bw,8)+16,yy),lab,font=F('Medium',30),fill=INK,anchor='lm'); yy+=54
y+=315
for big,lab in [('2006','Guinness World Records: the largest fireworks display in the world'),('4 + 1','cruise ships plus the tall ship Santa Maria Manuela on the 31 December port schedule')]:
    d.rounded_rectangle((x-20,y,W-50,y+185),20,fill=BOX)
    d.text((x+10,y+60),big,font=F('Black',74),fill=GOLD,anchor='lm'); para(d,x+10,y+120,lab,F('Medium',30),INK,840,36); y+=200
d.text((x,y+20),'Events Madeira and APRAM, checked 16 Dec 2026',font=F('Regular',26),fill=SUB,anchor='lm')
im.save(T+'/nyepin.png'); o=D+'/1231-pin-nye-fireworks.png'; kit.apply_band(T+'/nyepin.png',o,'ativa','pinterest'); print('pin',kit.qr_check(o))
