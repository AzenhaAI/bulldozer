import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,math,random
S=SMM_ROOT; sys.path.insert(0,os.path.join(_HERE,'../kit')); import kit
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',int(s))
BG=(16,52,48); GOLD=(255,206,64); INK=(248,243,230); SUB=(190,214,200)
def leaf(d,cx,cy,ang,L,Wd,col):
    pts=[]
    for k in range(24):
        t=k/23*math.pi*2; x=L/2*math.cos(t); y=Wd/2*math.sin(t)
        pts.append((cx+x*math.cos(ang)-y*math.sin(ang), cy+x*math.sin(ang)+y*math.cos(ang)))
    d.polygon(pts,fill=col)
def wreath(d,cx,cy,R):
    for side in (-1,1):
        for i in range(10):
            th=math.radians(158-i*13)   # angle from top, clockwise
            x=cx+side*R*math.sin(th); y=cy-R*math.cos(th)
            tx=side*math.cos(th); ty=math.sin(th)   # tangent direction (upwards along the arc)
            ang=math.atan2(-ty,tx) if False else math.atan2(math.sin(th)*1.0, side*math.cos(th))
            out=0.55
            leaf(d,x+side*12*math.sin(th),y-12*math.cos(th),ang-side*out,64,24,GOLD)
            leaf(d,x-side*12*math.sin(th),y+12*math.cos(th),ang+side*out,54,20,(226,176,38))
def card(W,H,top):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); random.seed(3)
    base=H-70; cxi=W//2
    isl=[(cxi-330,base),(cxi-260,base-70),(cxi-170,base-110),(cxi-90,base-190),(cxi-20,base-150),(cxi+40,base-230),(cxi+120,base-160),(cxi+210,base-120),(cxi+300,base-60),(cxi+350,base)]
    d.polygon(isl,fill=(30,96,74))
    for k in range(4):
        y=base+6+k*12; d.line([(cxi-420+k*30,y),(cxi+440-k*30,y)],fill=(52,120,128),width=4)
    cx=W//2; cy=top+260
    wreath(d,cx,cy,215)
    d.text((cx,cy-10),'12',font=F('Black',250),fill=INK,anchor='mm')
    d.text((cx,cy+282),'YEARS IN A ROW',font=F('Bold',34),fill=GOLD,anchor='mm')
    y=cy+372
    d.text((cx,y),"World's Leading",font=F('ExtraBold',76),fill=INK,anchor='mm'); y+=88
    d.text((cx,y),'Island Destination',font=F('ExtraBold',76),fill=INK,anchor='mm'); y+=80
    d.text((cx,y),'MADEIRA · WORLD TRAVEL AWARDS 2026',font=F('SemiBold',32),fill=SUB,anchor='mm')
    d.text((cx,top-60),'★  ★  ★',font=F('Bold',40),fill=GOLD,anchor='mm')
    return im
for W,H,top,name in [(1080,1350,170,'feed'),(1080,1920,420,'story')]:
    card(W,H,top).save(S+f'/now/wta2_{name}_src.png')
for src,out,plat in [('feed','wta_madeira_12_ig','instagram'),('feed','wta_madeira_12_fb','facebook'),('feed','wta_madeira_12_th','threads'),('story','wta_madeira_12_story','instagram')]:
    o=S+f'/now/{out}.png'; kit.apply_band(S+f'/now/wta2_{src}_src.png',o,'ativa',plat); print(out,kit.qr_check(o))
