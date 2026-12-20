import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,math,random
S=SMM_ROOT; sys.path.insert(0,os.path.join(_HERE,'../kit')); import kit
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',int(s))
W,H=1080,1350; random.seed(7)
# deep night gradient
bg=Image.new('RGB',(W,H)); px=bg.load()
for y in range(H):
    c=(18,44,52)
    for x in range(W): px[x,y]=c
# garland: catenary of warm lights with glow
glow=Image.new('RGB',(W,H),(0,0,0)); g=ImageDraw.Draw(glow); d=ImageDraw.Draw(bg)
cols=[(255,210,41),(255,120,90),(120,220,150),(255,240,200),(255,170,60)]
def garland(y0,sag,n,phase):
    pts=[]
    for i in range(n+1):
        x=-40+(W+80)*i/n; y=y0+sag*math.sin(math.pi*((i/n*3+phase)%1))
        pts.append((x,y))
    d.line(pts,fill=(60,80,70),width=3)
    for i,(x,y) in enumerate(pts):
        c=cols[(i+int(phase*10))%len(cols)]
        g.ellipse((x-26,y-26+14,x+26,y+26+14),fill=c)
        d.ellipse((x-9,y+5,x+9,y+23),fill=c)
garland(40,70,18,0.0)
garland(1000,55,16,0.3)
glow=glow.filter(ImageFilter.GaussianBlur(18))
bg=Image.blend(bg,Image.composite(glow,bg,glow.convert('L')),0.55)
d=ImageDraw.Draw(bg)
# stars
for _ in range(70):
    x,y=random.choice([(random.randint(0,W),random.randint(130,175)),(random.randint(760,W),random.randint(180,620)),(random.randint(0,W),random.randint(720,950))]); r=random.choice([1,1,2,2,3])
    d.ellipse((x-r,y-r,x+r,y+r),fill=(255,244,214))
def star(cx,cy,R,col):
    p=[]
    for k in range(10):
        a=-math.pi/2+k*math.pi/5; rr=R if k%2==0 else R*0.42
        p.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    d.polygon(p,fill=col)
star(910,250,46,(255,210,41))
x=90; y=200
d.text((x,y),'15–23 DECEMBER · 6 A.M.',font=F('Bold',36),fill=(255,210,41)); y+=70
for ln in ['Missas','do Parto']:
    d.text((x,y),ln,font=F('ExtraBold',132),fill=(250,244,230)); y+=140
y+=30
for ln in ['Nine dawn masses before Christmas,','all over the island.']:
    d.text((x,y),ln,font=F('Regular',46),fill=(232,236,228)); y+=60
y+=30
for ln in ['After mass: breakfast outside the church,','with traditional Christmas songs.']:
    d.text((x,y),ln,font=F('SemiBold',42),fill=(255,210,41)); y+=56
src=S+'/now/missas_festive_src.png'; bg.save(src)
for plat,suf in [('instagram','ig'),('facebook','fb')]:
    o=S+f'/now/missas_festive_{suf}.png'; kit.apply_band(src,o,'ativa',plat); print(o,kit.qr_check(o))
