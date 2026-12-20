import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,math,random
S=SMM_ROOT; sys.path.insert(0,os.path.join(_HERE,'../kit')); import kit
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',int(s))
W,H=1080,1350; BG=(18,44,52); INK=(250,244,230); GOLD=(255,210,41); SUB=(200,214,206)
im=Image.new('RGB',(W,H),BG); glow=Image.new('RGB',(W,H),(0,0,0)); g=ImageDraw.Draw(glow); d=ImageDraw.Draw(im)
cols=[(255,210,41),(255,120,90),(120,220,150),(255,240,200),(255,170,60)]
pts=[(-40+(W+80)*i/18, 40+60*math.sin(math.pi*((i/18*3)%1))) for i in range(19)]
d.line(pts,fill=(60,80,70),width=3)
for i,(x,y) in enumerate(pts):
    c=cols[i%5]; g.ellipse((x-24,y-10,x+24,y+38),fill=c); d.ellipse((x-9,y+5,x+9,y+23),fill=c)
glow=glow.filter(ImageFilter.GaussianBlur(16)); im=Image.blend(im,Image.composite(glow,im,glow.convert('L')),0.55); d=ImageDraw.Draw(im)
x=80; y=170
d.text((x,y),'THIS WEEKEND ON MADEIRA',font=F('Bold',34),fill=GOLD); y+=56
d.text((x,y),'19–20 December',font=F('ExtraBold',84),fill=INK); y+=125
rows=[('SAT 19','Charity Christmas concert at the Cathedral · 21:00'),('SAT 19','Orienteering: AORAM season final'),
      ('SUN 20','Natal na Praça, Mercado dos Lavradores · 09:00'),('SUN 20','Christmas in Santana · from 10:00'),
      ('SUN 20','Madeira Ukulele Band at the Cathedral · 17:15'),('SUN 20','Christmas in Câmara de Lobos · 17:00'),('SUN 20','Arca d\'Ajuda road race · 4.7 km')]
for day,t in rows:
    d.text((x,y),day,font=F('Bold',30),fill=GOLD)
    d.text((x+150,y),t,font=F('Medium',32),fill=INK); y+=70
y+=20
d.text((x,y),'Trails today: 27 open · 1 partly open · 16 closed of 44',font=F('SemiBold',32),fill=SUB)
im.save(S+'/wkd/src.png')
o=S+'/wkd/weekend_19_20_dec_telegram.png'; kit.apply_band(S+'/wkd/src.png',o,'ativa','telegram'); print(kit.qr_check(o))
