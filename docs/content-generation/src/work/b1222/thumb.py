import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys; sys.path.insert(0,os.path.join(_HERE,'../../kit')); import kit
from PIL import Image,ImageDraw
W=SMM_ROOT+'/work/b1222'; OUT=SMM_ROOT+'/program/m/d/1222-yt-sport-thumb.jpg'
def topfill(src_png, box, size, x_shift=0):
    im=Image.open(src_png).convert('RGB').crop(box); tw,th=size
    pw,ph=im.size; cw=round(ph*tw/th)
    if cw<=pw: x0=max(0,min(pw-cw,(pw-cw)//2+x_shift)); im=im.crop((x0,0,x0+cw,ph))
    else: ch=round(pw*th/tw); y0=(ph-ch)//2; im=im.crop((0,y0,pw,y0+ch))
    return im.resize(size,Image.LANCZOS)
bh=round(min(720*0.21,1280*0.25)); TH=720-bh
ph=topfill(W+'/fr/sp_0.3.png',(146,298,1774,852),(1280,TH),120)
g=Image.new('L',(1280,TH),0); d=ImageDraw.Draw(g)
for y in range(TH): d.line((0,y,1280,y),fill=int(max(0,(y-200)/(TH-200))**1.2*240))
ph=Image.composite(Image.new('RGB',(1280,TH),'#16382A'),ph,g)
d=ImageDraw.Draw(ph)
d.text((60,TH-185),'SPORT & NATURE',font=kit.F('ExtraBold',40),fill='#FFD229')
d.text((54,TH-145),'on Madeira',font=kit.F('Black',124),fill='#F5F2EA')
blank=Image.new('RGB',(1280,720),'#16382A'); blank.save(W+'/_blank.png')
kit.apply_band(W+'/_blank.png',W+'/thumb_band.png','ativa','youtube')
o=Image.open(W+'/thumb_band.png').convert('RGB'); o.paste(ph,(0,0)); o.save(W+'/thumb_final.png'); o.save(OUT,quality=90)
print(kit.qr_check(OUT))
