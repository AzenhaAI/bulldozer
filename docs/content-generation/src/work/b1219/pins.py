import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys; sys.path.insert(0,os.path.join(_HERE,'../../kit')); import kit
from PIL import Image,ImageDraw
import numpy as np
S=SMM_ROOT; D=S+'/program/m/d'
def fixpin(src,out,app,extra=None):
    name,bg,fg,ac,sub=kit.APPS[app]
    im=Image.open(src).convert('RGB'); d=ImageDraw.Draw(im)
    pbg=im.getpixel((20,20))
    d.rectangle((105,38,320,105),fill=pbg)          # extra studio logo
    a=np.array(im).astype(int); fbg=a[1340,600]
    reg=a[1365:1430,180:780]; m=np.abs(reg-fbg).sum(2)>60; xs=np.where(m)[1]; nx=xs.max()+180
    f=kit.F('Medium',26); d.text((nx+17,1387),'by Azenha.AI',font=f,fill=sub,anchor='la')
    d.rectangle((792,1342,1047,1597),fill='white')
    q=kit.qr(f'https://azenha.ai/qr/{app}?s=pinterest',244); im.paste(q,(798,1348))
    if extra: extra(im,ImageDraw.Draw(im))
    im.save(out); print(out, kit.qr_check(out))
def pr8(im,d):
    # DISTANCE card (white, y 981-1123): official 4 km instead of the OSM 3 km
    d.rectangle((136,1036,520,1120),fill=(255,255,255))
    d.text((146,1080),'4 km',font=kit.F('Black',48),fill=(31,77,50),anchor='ls')
    d.text((146,1113),'one way · official (map 3.0 km)',font=kit.F('Regular',19),fill=(94,108,97),anchor='ls')
fixpin(S+'/src/pinkit/pins/levada-05-pr8.png',D+'/1220-pin-pr8-sao-lourenco.png','ativa',pr8)
fixpin(S+'/src/pinkit/pins/alfacat-06-dividend-yield.png',D+'/1221-pin-alfacat-dividend-yield.png','alfacat')
