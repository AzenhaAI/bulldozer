import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys
S=SMM_ROOT; sys.path.insert(0,os.path.join(_HERE,'../kit')); import kit
from PIL import Image,ImageDraw,ImageFont
F=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',int(s))
BG=(31,77,50); INK=(245,242,234); GOLD=(255,210,41); SUB=(185,203,185)
def card(W,H,y0,out_src):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); x=90
    y=y0
    d.text((x,y),'WORLD TRAVEL AWARDS 2026',font=F('Bold',38),fill=GOLD); y+=80
    d.text((x-8,y),'12',font=F('Black',330),fill=GOLD); 
    d.text((x+400,y+95),'years',font=F('ExtraBold',84),fill=INK); d.text((x+400,y+190),'in a row',font=F('ExtraBold',84),fill=INK); y+=400
    for ln in ["World's Leading","Island Destination"]:
        d.text((x,y),ln,font=F('ExtraBold',86),fill=INK); y+=100
    y+=30
    d.text((x,y),'Madeira, every year since 2015.',font=F('Regular',46),fill=SUB); y+=90
    for ln in ['Trails, levadas, festas, races and buses:','the island in one app.']:
        d.text((x,y),ln,font=F('SemiBold',44),fill=GOLD); y+=58
    im.save(out_src); return y
card(1080,1350,110,S+'/now/wta_feed_src.png')
card(1080,1920,330,S+'/now/wta_story_src.png')
for src,out,plat in [('wta_feed_src','wta_madeira_12_ig','instagram'),('wta_feed_src','wta_madeira_12_fb','facebook'),('wta_feed_src','wta_madeira_12_th','threads'),('wta_story_src','wta_madeira_12_story','instagram')]:
    o=S+f'/now/{out}.png'; kit.apply_band(S+f'/now/{src}.png',o,'ativa',plat); print(out,kit.qr_check(o))
