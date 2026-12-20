import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys; sys.path.insert(0,os.path.join(_HERE,'../../kit')); import kit
from PIL import Image,ImageDraw
import math
W=SMM_ROOT+'/work/b1225'; D=SMM_ROOT+'/program/m/d/'
A=dict(bg='#1F4D32',ink='#F5F2EA',gold='#FFD229',sub='#B9CBB9')
P=dict(bg='#0E1A14',ink='#F2F5F3',gold='#34D17B',sub='#9FB8AA')
F=kit.F
def bh_of(w,h): return round(min(h*(0.17 if h>w else 0.21),w*0.25))
def band(w,h,app,plat,content,bg):
    Image.new('RGB',(w,h),bg).save(W+'/tmp/_b.png'); kit.apply_band(W+'/tmp/_b.png',W+'/tmp/_bo.png',app,plat)
    o=Image.open(W+'/tmp/_bo.png').convert('RGB'); o.paste(content,(0,0)); return o
def wrap(d,text,font,maxw):
    out=[];line=''
    for wd in text.split():
        t=(line+' '+wd).strip()
        if d.textlength(t,font=font)<=maxw: line=t
        else: out.append(line); line=wd
    out.append(line); return out
def para(d,x,y,text,font,fill,maxw,lh):
    for ln in wrap(d,text,font,maxw): d.text((x,y),ln,font=font,fill=fill); y+=lh
    return y
def star(d,cx,cy,r,fill,pts=8,inner=0.42):
    P_=[]
    for i in range(pts*2):
        a=math.pi*i/pts-math.pi/2; rr=r if i%2==0 else r*inner
        P_.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    d.polygon(P_,fill=fill)
out=[]
def save(im,name,q=None):
    p=D+name
    if name.endswith('.jpg'): im.save(p,quality=q or 90)
    else: im.save(p)
    out.append((name,kit.qr_check(p),im.size))

# ---------- Boas Festas (festive, Ativa band) ----------
def greeting(w,h,plat,wide=False):
    th=h-bh_of(w,h); im=Image.new('RGB',(w,th),A['bg']); d=ImageDraw.Draw(im)
    import random; random.seed(7)
    for _ in range(70 if not wide else 90):
        x=random.randint(0,w); y=random.randint(0,th); r=random.choice([2,3,3,4,5])
        d.ellipse((x-r,y-r,x+r,y+r),fill=random.choice(['#3d6b4d','#4a7a58','#8a7a2a','#2f5e40']))
    if wide:
        star(d,w//2,th*0.24,58,A['gold'])
        f=F('Black',150); d.text((w//2,th*0.55),'Boas Festas',font=f,fill=A['ink'],anchor='mm')
        d.text((w//2,th*0.80),'Merry Christmas and a happy 2027',font=F('Regular',46),fill=A['sub'],anchor='mm')
    else:
        star(d,w//2,th*0.27,95,A['gold'])
        d.text((w//2,th*0.52),'Boas Festas',font=F('Black',146),fill=A['ink'],anchor='mm')
        d.text((w//2,th*0.66),'Merry Christmas',font=F('Regular',54),fill=A['sub'],anchor='mm')
        d.text((w//2,th*0.66+70),'and a happy 2027',font=F('Regular',54),fill=A['sub'],anchor='mm')
    return band(w,h,'ativa',plat,im,A['bg'])
save(greeting(1080,1350,'instagram'),'1225-boas-festas-ig.png')
save(greeting(1600,900,'x',wide=True),'1225-boas-festas-x.png')

# ---------- PapaGaio Christmas words pin ----------
def pg_pin():
    w,h=1000,1500; th=h-bh_of(w,h); im=Image.new('RGB',(w,th),P['bg']); d=ImageDraw.Draw(im); m=70
    d.text((m,62),'EUROPEAN PORTUGUESE · NATAL',font=F('Bold',28),fill=P['gold'])
    y=110
    for ln in ['Christmas words','in Portugal']:
        d.text((m-3,y),ln,font=F('Black',76),fill=P['ink']); y+=86
    y=para(d,m,y+12,'the way Portugal says them, not Brazil',F('Medium',34),P['sub'],w-2*m,44)
    rows=[('Feliz Natal!','Merry Christmas!',None),('o Pai Natal','Father Christmas','Brazil: Papai Noel'),('a prenda','the present',None),
          ('a consoada','Christmas Eve family dinner',None),('o bolo-rei','king cake, the ring cake of Christmas',None),('o presépio','the nativity scene',None),('Boas Festas!',"Season's greetings!",None)]
    y+=34; rh=(th-y-70)//len(rows)
    for pt,en,br in rows:
        d.rounded_rectangle((m-20,y,w-m+20,y+rh-14),18,fill='#16271E')
        d.text((m+6,y+(rh-14)/2-17),pt,font=F('ExtraBold',44),fill=P['ink'],anchor='lm')
        d.text((m+6,y+(rh-14)/2+25),en,font=F('Regular',28),fill=P['sub'],anchor='lm')
        if br: d.text((w-m,y+(rh-14)/2),br,font=F('SemiBold',24),fill=P['gold'],anchor='rm')
        y+=rh
    d.text((m,th-40),'Free European Portuguese dictionary and AI coach: PapaGaio.',font=F('Regular',26),fill=P['sub'],anchor='lm')
    return band(w,h,'papagaio','pinterest',im,P['bg'])
save(pg_pin(),'1225-pin-pg-xmas-words.png')

# ---------- MIUT milestones pin ----------
def miut_pin():
    w,h=1000,1500; th=h-bh_of(w,h); im=Image.new('RGB',(w,th),A['bg']); d=ImageDraw.Draw(im); m=70
    d.text((m,62),'MADEIRA ISLAND ULTRA TRAIL · 17 EDITIONS',font=F('Bold',27),fill=A['gold'])
    y=108
    for ln in ['1,000 → 2,000','→ 3,000 runners']:
        d.text((m-3,y),ln,font=F('Black',84),fill=A['ink']); y+=96
    y=para(d,m,y+8,'How MIUT grew, edition by edition (registered runners, all races)',F('Regular',32),A['sub'],w-2*m,42)
    ev=[('2008','141','The first edition'),('2015','1,321','Past 1,000 runners'),('2016','2,026','Past 2,000'),('2022','3,161','Past 3,000'),('2024','3,415','The record so far'),('2026','3,282','The latest edition')]
    y+=40; x0=m+150; step=(th-y-110)//len(ev)
    d.line((x0,y+20,x0,y+step*(len(ev)-1)+20),fill=A['sub'],width=4)
    for i,(yr,n,lab) in enumerate(ev):
        cy=y+i*step+20; big=i in (1,2,3)
        d.text((m,cy),yr,font=F('Bold',38),fill=A['sub'],anchor='lm')
        r=16 if big else 11; d.ellipse((x0-r,cy-r,x0+r,cy+r),fill=A['gold'] if big or i==4 else A['ink'])
        d.text((x0+45,cy-20),n,font=F('Black',56),fill=A['gold'] if big else A['ink'],anchor='lm')
        d.text((x0+45,cy+28),lab,font=F('Regular',28),fill=A['ink'],anchor='lm')
    d.text((m,th-72),'No race in 2010 and 2020.',font=F('Regular',26),fill=A['sub'])
    d.text((m,th-38),'Source: official race results, via Madeira Ativa',font=F('Regular',24),fill=A['sub'])
    return band(w,h,'ativa','pinterest',im,A['bg'])
save(miut_pin(),'1226-pin-miut-milestones.png')

# ---------- Rodízio pin ----------
def rod_pin():
    w,h=1000,1500; th=h-bh_of(w,h); im=Image.new('RGB',(w,th),A['bg']); d=ImageDraw.Draw(im); m=70
    d.text((m,62),"MADEIRA'S WATER MILLS",font=F('Bold',28),fill=A['gold'])
    y=106
    for ln in ['The wheel','lies flat']:
        d.text((m-3,y),ln,font=F('Black',92),fill=A['ink']); y+=102
    y=para(d,m,y+6,'Madeira\'s mills turned on a horizontal wheel: the rodízio.',F('Medium',36),A['sub'],w-2*m,46)
    # diagram
    cx=w//2; top=y+40
    d.rectangle((cx-210,top,cx+210,top+70),fill='#8C7B63'); d.text((cx,top+35),'millstones',font=F('SemiBold',28),fill=A['ink'],anchor='mm')
    d.rectangle((cx-10,top+70,cx+10,top+250),fill=A['ink'])
    d.text((cx+30,top+150),'vertical shaft',font=F('Regular',26),fill=A['sub'],anchor='lm')
    wy=top+270; d.ellipse((cx-190,wy-34,cx+190,wy+34),outline=A['gold'],width=8)
    for k in range(12):
        a=math.pi*2*k/12; d.line((cx,wy,cx+180*math.cos(a),wy+30*math.sin(a)),fill=A['gold'],width=5)
    d.text((cx,wy+64),'the rodízio, under the mill house',font=F('SemiBold',28),fill=A['gold'],anchor='mm')
    d.line((m-10,wy-150,cx-150,wy-14),fill='#7FB3D5',width=14)
    d.text((m-10,wy-190),'jet of water',font=F('Regular',26),fill='#A9CCE3')
    y=wy+120
    for t in ['A jet of water from a steep chute struck the curved blades and spun the wheel.',
              'The water fell between 4 and 35 metres before it reached the wheel.',
              'A 2021 study calls these free-jet wheels precursors of the Pelton turbine.',
              'One still works: the São Jorge mill at Achadinha, Santana, over 300 years old.']:
        d.ellipse((m,y+12,m+12,y+24),fill=A['gold']); y=para(d,m+30,y,t,F('Regular',29),A['ink'],w-2*m-30,38)+12
    d.text((m,th-38),'Sources: Arquivo Histórico da Madeira (2021), Elucidário Madeirense',font=F('Regular',22),fill=A['sub'])
    print('rod last y',y,th)
    return band(w,h,'ativa','pinterest',im,A['bg'])
save(rod_pin(),'1227-pin-water-mills-rodizio.png')

# ---------- New Year pin ----------
def ny_pin():
    w,h=1000,1500; th=h-bh_of(w,h); im=Image.new('RGB',(w,th),A['bg']); d=ImageDraw.Draw(im); m=70
    d.text((m,62),'31 DECEMBER – 10 JANUARY',font=F('Bold',28),fill=A['gold'])
    y=106
    for ln in ['New Year','on Madeira']:
        d.text((m-3,y),ln,font=F('Black',96),fill=A['ink']); y+=106
    y=para(d,m,y+6,'What to know before the night',F('Medium',36),A['sub'],w-2*m,46)+30
    items=[('31 Dec · midnight','8 minutes of fireworks','Over the bay and over Porto Santo. Free.'),
           ('31 Dec','Ships in the bay',"New Year's Eve is a cruise day. Check the port list on the day in Madeira Ativa."),
           ('1 Jan · 10:00','Madeira Plunge','A New Year\'s Day charity sea dip at the Lido. Free.'),
           ('1 Jan','Public holiday','Many shops close. Plan meals and buses ahead.'),
           ('Until 10 Jan','Christmas goes on','Lights, markets and nativity scenes stay up until 10 January.')]
    for k,tt,body in items:
        d.text((m,y),k.upper(),font=F('Bold',24),fill=A['gold']); y+=34
        d.text((m,y),tt,font=F('ExtraBold',44),fill=A['ink']); y+=56
        y=para(d,m,y,body,F('Regular',29),A['sub'],w-2*m,38)+26
    d.text((m,th-38),'Programme: Events Madeira, checked 16 Dec 2026',font=F('Regular',22),fill=A['sub'])
    print('ny last y',y,th)
    return band(w,h,'ativa','pinterest',im,A['bg'])
save(ny_pin(),'1228-pin-new-year-eve.png')

# ---------- São Silvestre race set ----------
def race(w,h,plat,story=False):
    th=h-bh_of(w,h); im=Image.new('RGB',(w,th),A['bg']); d=ImageDraw.Draw(im); m=round(w*0.08)
    y=round(th*(0.13 if story else 0.075))
    d.text((m,y),'TONIGHT · MONDAY 28 DECEMBER',font=F('Bold',36),fill=A['gold']); y+=66
    for ln in ['São Silvestre','tonight']:
        d.text((m-5,y),ln,font=F('Black',128),fill=A['ink']); y+=138
    y+=26
    y=para(d,m,y,'The 67th Volta à Cidade, Madeira\'s São Silvestre race: 5.85 km through the streets of the city.',F('Regular',44),A['ink'],w-2*m,60)+34
    for k,v in [('18:15–18:45',"Kids' races"),('20:00','Main race')]:
        d.text((m,y),k,font=F('ExtraBold',64),fill=A['gold']); d.text((m+430,y+34),v,font=F('Medium',44),fill=A['ink'],anchor='lm'); y+=86
    y+=24
    d.text((m,y),'Run it or cheer from the pavement.',font=F('SemiBold',44),fill=A['gold']); y+=80
    if story: y+=60
    d.text((m,y),'Times: AARAM race rules. Races and results in Madeira Ativa.',font=F('Regular',28),fill=A['sub'])
    print(plat,w,h,'last y',y,'of',th)
    return band(w,h,'ativa',plat,im,A['bg'])
save(race(1080,1350,'instagram'),'1228-race-ig.png')
save(race(1080,1350,'facebook'),'1228-race-fb.png')
save(race(1080,1350,'threads'),'1228-race-th.png')
save(race(1080,1920,'instagram',story=True),'1228-race-story.png')

# ---------- New Year show X ----------
def nyx():
    w,h=1600,900; th=h-bh_of(w,h); im=Image.new('RGB',(w,th),A['bg']); d=ImageDraw.Draw(im); m=90
    d.text((m,80),'THURSDAY 31 DECEMBER · MIDNIGHT',font=F('Bold',34),fill=A['gold'])
    d.text((m-4,132),'8 minutes of fireworks',font=F('Black',112),fill=A['ink'])
    d.text((m-4,262),'at midnight',font=F('Black',112),fill=A['gold'])
    d.text((m,425),'Over the bay and over Porto Santo, to welcome 2027.',font=F('Regular',44),fill=A['ink'])
    d.text((m,490),'Free. Every New Year event on the island in Madeira Ativa.',font=F('Regular',36),fill=A['sub'])
    d.text((m,620),'Programme: Events Madeira, checked 16 Dec 2026',font=F('Regular',28),fill=A['sub'])
    return band(w,h,'ativa','x',im,A['bg'])
save(nyx(),'1228-x-new-year-show.png')

# ---------- YT thumbnail (existing kit thumbnail + Ativa band) ----------
kit.apply_band(W+'/dl/thumb_pr23_slow_walk_1280x720.jpg',W+'/tmp/thumb.png','ativa','youtube')
save(Image.open(W+'/tmp/thumb.png').convert('RGB'),'1226-yt-pr23-thumb.jpg')
for o in out: print(o)
