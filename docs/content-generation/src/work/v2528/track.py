import cv2,glob,numpy as np
fs=sorted(glob.glob('fr/*.png'))
ref=cv2.imread('fr/060.png'); tpl=ref[1222:1254,730:830]
for f in fs:
    im=cv2.imread(f); r=cv2.matchTemplate(im[900:1600,400:1100],tpl,cv2.TM_CCOEFF_NORMED)
    _,mx,_,loc=cv2.minMaxLoc(r); print(f[-7:-4],round(mx,2),loc[0]+400,loc[1]+900)
