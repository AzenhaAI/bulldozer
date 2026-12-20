import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,subprocess,os; sys.path.insert(0,os.path.join(_HERE,'../../kit')); import kit
from PIL import Image,ImageDraw
W=SMM_ROOT+'/work/b1222'; X=W+'/pgx'; D=SMM_ROOT+'/program/m/d/'
BG,INK,GRN,SUB='#0E1A14','#F2F5F3','#34D17B','#9FB8AA'
def star(d,cx,cy,r,col):
    d.polygon([(cx,cy-r),(cx+r*.18,cy-r*.18),(cx+r,cy),(cx+r*.18,cy+r*.18),(cx,cy+r),(cx-r*.18,cy+r*.18),(cx-r,cy),(cx-r*.18,cy-r*.18)],fill=col)
def base():
    im=Image.new('RGB',(1080,1920),BG); d=ImageDraw.Draw(im)
    star(d,900,300,70,GRN); star(d,820,420,26,INK); star(d,960,470,18,GRN)
    d.text((100,250),'EUROPEAN PORTUGUESE · NATAL',font=kit.F('SemiBold',36),fill=GRN)
    d.text((100,1700),'PapaGaio',font=kit.F('Bold',36),fill=INK); d.text((980,1700),'azenha.ai/papagaio',font=kit.F('Medium',32),fill=SUB,anchor='ra')
    d.line((100,1670,980,1670),fill='#24382D',width=2)
    return im,d
def wrap(d,text,font,maxw):
    out=[];line=''
    for wd in text.split():
        t=(line+' '+wd).strip()
        if d.textlength(t,font=font)<=maxw: line=t
        else: out.append(line); line=wd
    out.append(line); return out
im,d=base()
y=620
for ln in ['Christmas Eve','in Portugal','in 5 words']:
    d.text((96,y),ln,font=kit.F('ExtraBold',118),fill=INK); y+=140
d.text((100,y+60),'24 de dezembro: a noite da consoada.',font=kit.F('Regular',48),fill=SUB)
im.save(X+'/00.png'); im.save(D+'1224-xmas-eve-words-cover.png')
words=[('a consoada','Christmas Eve dinner','The family dinner on the night of 24 December.'),
       ('o bacalhau','salt cod','Na consoada há bacalhau com couves: salt cod with cabbage.'),
       ('o Pai Natal','Father Christmas','Portugal says Pai Natal. Papai Noel is Brazil.'),
       ('a Missa do Galo','Midnight Mass','Literally “the Rooster’s Mass”, after the dinner.'),
       ('Feliz Natal!','Merry Christmas!','Or “Boas Festas!”: happy holidays, for Christmas and New Year together.')]
for i,(pt,en,note) in enumerate(words,1):
    im,d=base()
    d.text((100,560),f'{i} / 5',font=kit.F('Bold',48),fill=SUB)
    f=kit.F('ExtraBold',150 if len(pt)<13 else 108)
    y=660
    for ln in wrap(d,pt,f,880): d.text((94,y),ln,font=f,fill=GRN); y+=f.size+20
    y+=30; d.text((100,y),en,font=kit.F('Bold',80),fill=INK); y+=150
    for ln in wrap(d,note,kit.F('Regular',46),880): d.text((100,y),ln,font=kit.F('Regular',46),fill=SUB); y+=64
    im.save(X+f'/{i:02d}.png')
# video
durs=[2.0]+[2.4]*5
inputs=[];fc=[]
for k,du in enumerate(durs):
    inputs+=['-loop','1','-t',str(du),'-i',X+f'/{k:02d}.png']
    fc.append(f'[{k}:v]fps=30,format=yuv420p,setsar=1,fade=in:st=0:d=0.25[v{k}]')
fc.append(''.join(f'[v{k}]' for k in range(len(durs)))+f'concat=n={len(durs)}:v=1:a=0[v]')
subprocess.run(['ffmpeg','-v','error','-y']+inputs+['-filter_complex',';'.join(fc),'-map','[v]','-c:v','libx264','-crf','20','-pix_fmt','yuv420p',X+'/body.mp4'],check=True)
r=kit.add_endcard_video(X+'/body.mp4',D+'1224-xmas-eve-words-short.mp4','papagaio','9x16',3,None)
print(r, os.path.getsize(r['out']))
