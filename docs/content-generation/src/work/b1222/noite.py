import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys; sys.path.insert(0,os.path.join(_HERE,'../../kit')); import kit
from PIL import Image,ImageDraw
W=SMM_ROOT+'/work/b1222'; D=SMM_ROOT+'/program/m/d/'
BG,INK,GOLD,SUB='#1F4D32','#F5F2EA','#FFD229','#B9CBB9'
def band(w,h,plat,content):
    Image.new('RGB',(w,h),BG).save(W+'/_nb.png'); kit.apply_band(W+'/_nb.png',W+'/_nbo.png','ativa',plat)
    o=Image.open(W+'/_nbo.png').convert('RGB'); o.paste(content,(0,0)); return o
def wrap(dr,text,font,maxw):
    out=[];line=''
    for wd in text.split():
        t=(line+' '+wd).strip()
        if dr.textlength(t,font=font)<=maxw: line=t
        else: out.append(line); line=wd
    out.append(line); return out
def card(w,h,plat,story=False,wide=False):
    bh=round(min(h*(0.17 if h>w else 0.21),w*0.25)); th=h-bh
    im=Image.new('RGB',(w,th),BG); d=ImageDraw.Draw(im); m=round(w*0.08) if not wide else 90
    if wide:
        d.text((m,95),'TONIGHT · WEDNESDAY 23 DECEMBER',font=kit.F('Bold',34),fill=GOLD)
        d.text((m-4,150),'Noite do Mercado',font=kit.F('Black',128),fill=INK)
        d.text((m,320),'The last market night before Christmas,',font=kit.F('Regular',44),fill=INK)
        d.text((m,378),'at Mercado dos Lavradores.',font=kit.F('Regular',44),fill=INK)
        d.text((m,470),'From 20:00  ·  Free entry',font=kit.F('Bold',50),fill=GOLD)
        d.text((m,560),'Christmas on the island runs until 10 January.',font=kit.F('Regular',34),fill=SUB)
        d.text((m,606),'Every date in Madeira Ativa.',font=kit.F('Regular',34),fill=SUB)
        return band(w,h,plat,im)
    y=round(th*(0.16 if story else 0.09))
    d.text((m,y),'TONIGHT · 23 DECEMBER',font=kit.F('Bold',36),fill=GOLD); y+=70
    if story:
        d.text((m,y),'The last',font=kit.F('Regular',64),fill=INK); y+=90
    for ln in ['Noite do','Mercado']:
        d.text((m-6,y),ln,font=kit.F('Black',150),fill=INK); y+=160
    y+=40
    f=kit.F('Regular',48)
    for ln in wrap(d,('The last market night before Christmas, at Mercado dos Lavradores.' if not story else 'Before Christmas, at Mercado dos Lavradores.'),f,w-2*m):
        d.text((m,y),ln,font=f,fill=INK); y+=66
    y+=40
    d.text((m,y),'From 20:00 · Free entry',font=kit.F('Bold',56),fill=GOLD); y+=110
    f2=kit.F('Regular',38)
    for ln in wrap(d,'Christmas on the island runs until 10 January. Every date in Madeira Ativa.',f2,w-2*m):
        d.text((m,y),ln,font=f2,fill=SUB); y+=54
    print(plat,w,h,'last y',y,'of',th)
    return band(w,h,plat,im)
for out,args in [('1223-noite-ig.png',(1080,1350,'instagram')),('1223-noite-fb.png',(1080,1350,'facebook')),('1223-th-noite-do-mercado.png',(1080,1350,'threads'))]:
    card(*args).save(D+out)
card(1600,900,'x',wide=True).save(D+'1223-x-noite-do-mercado.png')
card(1080,1920,'instagram',story=True).save(D+'1223-s2-nights-story.png')
card(1080,1920,'facebook',story=True).save(D+'1223-s2-nights-story-fb.png')
for f in ['1223-noite-ig.png','1223-noite-fb.png','1223-th-noite-do-mercado.png','1223-x-noite-do-mercado.png','1223-s2-nights-story.png','1223-s2-nights-story-fb.png']: print(f,kit.qr_check(D+f))
