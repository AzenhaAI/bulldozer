import cv2,numpy as np,subprocess,sys
src,out=sys.argv[1],sys.argv[2]
ref=cv2.imread('fr/060.png'); tpl=ref[1222:1254,730:830]
W,H=1080,1920
dec=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-i',src,'-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','27','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',out],stdin=subprocess.PIPE)
i=0;n=0
while True:
    b=dec.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    im=np.frombuffer(b,np.uint8).reshape(H,W,3).copy()
    if 360<=i<=545:
        r=cv2.matchTemplate(im[900:1600,400:1100],tpl,cv2.TM_CCOEFF_NORMED); _,mx,_,loc=cv2.minMaxLoc(r)
        if mx>0.55:
            x,y=loc[0]+400,loc[1]+900
            x0,y0,x1,y1=x-8,y-4,x+108,y+36
            strip=np.concatenate([im[y0-14:y0-4,x0:x1].reshape(-1,3),im[y1+2:y1+8,x0:x1].reshape(-1,3)])
            col=np.median(strip,axis=0)
            im[y0:y1,x0:x1]=col.astype(np.uint8)
            n+=1
    enc.stdin.write(im.tobytes()); i+=1
enc.stdin.close(); enc.wait(); print('frames',i,'patched',n)
