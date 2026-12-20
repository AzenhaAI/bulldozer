import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,os
sys.path.insert(0,os.path.join(_HERE,'../../kit')); import kit
from PIL import Image,ImageDraw
S=SMM_ROOT; D=S+'/program/m/d'; T=S+'/work/b1219/pgx'; os.makedirs(T,exist_ok=True)
W,H=1080,1350
BG=(14,26,20); CARD=(22,37,29); CARDB=(32,50,41); GREEN=(52,209,123); INK=(242,245,243); SUB=(159,184,170); GREY=(128,140,134); RED=(200,16,46); NOTE=(205,215,210)
F=kit.F; L=110; R=W-110
def wrap(d,text,font,maxw):
    words=text.split(' '); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def para(d,xy,text,font,fill,maxw,lh):
    x,y=xy
    for ln in wrap(d,text,font,maxw):
        d.text((x,y),ln,font=font,fill=fill); y+=lh
    return y
def star(d,cx,cy,r,fill):
    k=r*0.18
    d.polygon([(cx,cy-r),(cx+k,cy-k),(cx+r,cy),(cx+k,cy+k),(cx,cy+r),(cx-k,cy+k),(cx-r,cy),(cx-k,cy-k)],fill=fill)
def check(d,x,y,s,fill):
    d.line([(x,y+s*0.55),(x+s*0.38,y+s*0.9),(x+s,y+s*0.1)],fill=fill,width=max(3,int(s*0.16)),joint='curve')
def base(kicker,big=False):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    d.text((L,120),kicker,font=F('SemiBold',31),fill=GREEN,anchor='lm')
    if big:
        star(d,R-40,120,46,GREEN); star(d,R-120,215,20,INK); star(d,R-30,260,13,GREEN)
    else:
        star(d,R-40,120,26,GREEN)
    return im,d
def quote(d,y,pt,en):
    fpt=F('Regular',42); fen=F('Regular',36)
    lp=wrap(d,'“'+pt+'”',fpt,R-L-90); le=wrap(d,en,fen,R-L-90)
    h=50+len(lp)*54+18+len(le)*48+40
    d.rounded_rectangle((L,y,R,y+h),radius=22,fill=CARD,outline=CARDB,width=2)
    d.rectangle((L,y+12,L+8,y+h-12),fill=GREEN)
    yy=y+44
    for ln in lp: d.text((L+48,yy),ln,font=fpt,fill=INK); yy+=54
    yy+=18
    for ln in le: d.text((L+48,yy),ln,font=fen,fill=SUB); yy+=48
    return y+h
def word_slide(n,word,trans,pt,en,note=None,extra=None):
    def draw(d,y):
        fw=F('Bold',104)
        for ln in wrap(d,word,fw,R-L): d.text((L,y),ln,font=fw,fill=INK); y+=118
        y+=6
        d.text((L,y),trans,font=F('SemiBold',50),fill=GREEN); y+=92
        if extra: y=extra(d,y)
        y=quote(d,y,pt,en)
        if note: y=para(d,(L,y+40),note,F('Regular',36),NOTE,R-L,50)
        return y
    tmp=Image.new('RGB',(W,H)); h=draw(ImageDraw.Draw(tmp),0)
    im,d=base(f'CHRISTMAS WORDS · {n}/8')
    y0=max(250,int(215+(1300-215-h)/2)-30)
    draw(d,y0)
    return im
def strike_row(label_ok,label_bad):
    def f(d,y):
        fo=F('SemiBold',40); fb=F('Regular',40)
        check(d,L,y+4,34,GREEN); d.text((L+52,y),label_ok,font=fo,fill=GREEN)
        y2=y+64
        tw=d.textlength(label_bad,font=fb); d.text((L+52,y2),label_bad,font=fb,fill=GREY)
        # red X mark + strike line
        d.line((L+2,y2+6,L+32,y2+36),fill=RED,width=5); d.line((L+32,y2+6,L+2,y2+36),fill=RED,width=5)
        bb=d.textbbox((L+52,y2),label_bad,font=fb); ym=(bb[1]+bb[3])//2+2
        d.line((L+48,ym,L+56+tw,ym),fill=RED,width=5)
        return y2+86
    return f
def madeira_row(text):
    def f(d,y):
        fo=F('SemiBold',38)
        d.rounded_rectangle((L,y,L+d.textlength(text,font=fo)+56,y+64),radius=32,fill=CARD,outline=CARDB,width=2)
        d.text((L+28,y+32),text,font=fo,fill=GREEN,anchor='lm')
        return y+100
    return f
slides=[]
# 1 cover
im,d=base('EUROPEAN PORTUGUESE · NATAL',big=True)
y=330
y=300
for ln in ['Christmas words','they use in','Portugal']: d.text((L,y),ln,font=F('Bold',100),fill=INK); y+=114
y+=70
y=para(d,(L,y),'8 words for the festas, the way Portugal says them, not Brazil.',F('Regular',40),SUB,R-L,54)
y+=40; x=L; fc=F('SemiBold',40)
for chip in ['Feliz Natal','a consoada','o bolo-rei']:
    tw=d.textlength(chip,font=fc)
    if x+tw+48>R: x=L; y+=92
    d.rounded_rectangle((x,y,x+tw+48,y+74),radius=37,fill=CARD,outline=CARDB,width=2); d.text((x+24,y+37),chip,font=fc,fill=GREEN,anchor='lm'); x+=tw+48+20
y+=150; d.text((L,y),'Swipe →',font=F('SemiBold',40),fill=INK)
slides.append(im)
slides.append(word_slide(1,'Feliz Natal!','Merry Christmas!','Feliz Natal para ti e para a tua família!','Merry Christmas to you and your family!','The greeting you hear all December.'))
slides.append(word_slide(2,'o Pai Natal','Father Christmas, Santa','O Pai Natal traz as prendas na noite de Natal.','Father Christmas brings the presents on Christmas Eve.',None,strike_row('Portugal: o Pai Natal','Brazil: Papai Noel')))
slides.append(word_slide(3,'a prenda','the present, the gift','Já embrulhaste as prendas?','Have you wrapped the presents yet?','Presente works too, but prenda is the everyday word in Portugal.'))
slides.append(word_slide(4,'a consoada','Christmas Eve dinner','Na consoada há bacalhau com couves.','At the consoada there is salt cod with cabbage.','The family dinner on the night of 24 December.'))
slides.append(word_slide(5,'o bolo-rei','the king cake','Há sempre bolo-rei na mesa de Natal.','There is always bolo-rei on the Christmas table.','A ring cake with candied fruit, eaten until Dia de Reis on 6 January.'))
slides.append(word_slide(6,'o presépio','the nativity scene','Na Madeira, o presépio chama-se lapinha.','On Madeira, the nativity scene is called a lapinha.','The lapinha is a stepped altar with flowers and fruit.',madeira_row('On Madeira: a lapinha')))
slides.append(word_slide(7,'a Missa do Galo','Midnight Mass','Depois da consoada, vamos à Missa do Galo.','After the Christmas Eve dinner, we go to Midnight Mass.','Literally “the Rooster’s Mass”, on the night of 24 December.'))
slides.append(word_slide(8,'Boas Festas!','Happy holidays!','Boas Festas a todos!','Happy holidays, everyone!','One greeting for Christmas and New Year together.'))
# 10 CTA
im,d=base('PAPAGAIO · EUROPEAN PORTUGUESE',big=True)
y=330
y=300
for ln in ['Say them the','Portugal way']: d.text((L,y),ln,font=F('Bold',100),fill=INK); y+=114
y+=70
y=para(d,(L,y),'PapaGaio is a free dictionary and AI coach for European Portuguese. Brazilian words are flagged for you.',F('Regular',40),SUB,R-L,54)
y+=24
y=para(d,(L,y),'Free on the web, in Telegram and in the apps.',F('Regular',40),SUB,R-L,54)
y+=50
y=quote(d,y,'Boas Festas!','Which word was new to you? Tell us in the comments.')
slides.append(im)
assert len(slides)==10
for i,im in enumerate(slides,1):
    src=f'{T}/src-{i:02d}.png'; im.save(src)
    for tag,suf in (('instagram','ig'),('facebook','fb')):
        out=f'{D}/1221-pg-xmas-{i:02d}-{suf}.png'; kit.apply_band(src,out,'papagaio',tag)
        q=kit.qr_check(out); ok=q==f'https://azenha.ai/qr/papagaio?s={tag}'
        print(os.path.basename(out), q, 'OK' if ok else 'BAD')
