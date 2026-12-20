import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys; sys.path.insert(0,os.path.join(_HERE,'../../kit')); import kit
from PIL import Image,ImageDraw
import numpy as np
S=SMM_ROOT; D=S+'/program/m/d'; P=S+'/src/pinkit/pins/'
def fixpin(src,out,app):
    name,bg,fg,ac,sub=kit.APPS[app]
    im=Image.open(src).convert('RGB'); d=ImageDraw.Draw(im)
    pbg=im.getpixel((20,20)); d.rectangle((105,38,320,105),fill=pbg)
    a=np.array(im).astype(int); fbg=a[1340,600]
    reg=a[1365:1430,180:780]; m=np.abs(reg-fbg).sum(2)>60; ys,xs=np.where(m); nx=xs.max()+180
    if app=='bulldozer':
        # name colour = brightest pixel in name region
        sub_=reg[m]; col=tuple(int(c) for c in sub_[sub_.sum(1).argmax()])
        cap=ys.max()-ys.min()+1  # cap height of "BullDozer" (B..r baseline, no descender)
        f=kit.F('Bold',cap/0.727)
        base=ys.max()+1365
        d.text((nx+14,base),'Stats',font=f,fill=col,anchor='ls')
        d.text((485,1552),'by Azenha.AI',font=kit.F('Medium',26),fill=sub,anchor='lm')
    else:
        d.text((nx+17,1387),'by Azenha.AI',font=kit.F('Medium',26),fill=sub,anchor='la')
    d.rectangle((792,1342,1047,1597),fill='white')
    q=kit.qr(f'https://azenha.ai/qr/{app}?s=pinterest',244); im.paste(q,(798,1348))
    im.save(out); print(out, kit.qr_check(out))
for src,out,app in [('alfacat-03-rsi.png','1222-pin-rsi.png','alfacat'),('bulldozer-03-value-extremes.png','1222-pin-wvs-extremes.png','bulldozer'),
    ('bulldozer-06-portugal-twins.png','1223-pin-portugal-twins.png','bulldozer'),('alfacat-05-drawdown.png','1223-pin-drawdown.png','alfacat'),('alfacat-07-market-cap.png','1224-pin-market-cap.png','alfacat')]:
    fixpin(P+src,D+'/'+out,app)
