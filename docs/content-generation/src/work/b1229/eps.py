import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys; sys.path.insert(0,os.path.join(_HERE,'../../kit')); import kit
from PIL import Image,ImageDraw
S=SMM_ROOT; D=S+'/program/m/d'
im=Image.open(D+'/1219-pin-alfacat-beta.png').convert('RGB'); d=ImageDraw.Draw(im)
BG=(11,31,29); BOX=(18,48,44); TEAL='#2DD4BF'; INK='#EEF7F5'; SUB=(144,182,176)
d.rectangle((0,0,1080,1320),fill=BG)
F=kit.F; x=122
d.text((x,180),'INVESTING BASICS · GLOSSARY',font=F('Medium',27),fill=TEAL,anchor='lm')
d.text((x,272),'What is EPS?',font=F('Bold',92),fill=INK,anchor='lm')
def wrap(t,f,w):
    out=[];cur=''
    for wd in t.split():
        c=(cur+' '+wd).strip()
        if d.textlength(c,font=f)<=w: cur=c
        else: out.append(cur);cur=wd
    out.append(cur);return out
f=F('Regular',42); y=445
for ln in wrap("Earnings per share: the company's profit divided by its number of shares.",f,840):
    d.text((x,y),ln,font=f,fill=INK,anchor='lm'); y+=56
boxes=[('EPS = net profit ÷ shares','the profit that belongs to one share'),
       ('EPS rising over the years','the company earns more for each share'),
       ('P/E = share price ÷ EPS',"how many years of today's profit the price pays for")]
y=y+24
for t,s in boxes:
    fs=F('Regular',32); lines=wrap(s,fs,800); h=92+44*len(lines)
    d.rounded_rectangle((103,y,977,y+h),22,fill=BOX)
    d.text((133,y+48),t,font=F('SemiBold',36),fill=TEAL,anchor='lm')
    for i,ln in enumerate(lines): d.text((133,y+100+44*i),ln,font=fs,fill=INK,anchor='lm')
    y+=h+20
d.text((x,1256),'Compare a company with itself over time.',font=F('Medium',30),fill=SUB,anchor='lm')
out=D+'/1230-pin-alfacat-eps.png'; im.save(out); print(y, kit.qr_check(out))
