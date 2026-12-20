import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import numpy as np,cv2,subprocess
from PIL import Image,ImageDraw,ImageFont
I='/usr/share/fonts/opentype/inter/'
SRC=SMM_ROOT+'/work/long/dl/video_madeira_docs/azenha_water_mills_of_madeira_1920x1080.mp4'
T=SMM_ROOT+'/work/long/tmp/'
def grab(t):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',SRC,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True)
    return np.frombuffer(p.stdout,np.uint8).reshape(1080,1920,3).astype(np.float32)
X0,Y0,X1,Y1=1030,935,1200,1010
for name,ts in [('m1',[114,118,122,126]),('m2',[144,148,152,155])]:
    M=np.median(np.stack([grab(t)[Y0:Y1,X0:X1] for t in ts]),0)
    f=ImageFont.truetype(I+'Inter-SemiBold.otf',28.2)
    c=Image.new('L',(X1-X0,Y1-Y0),0); ImageDraw.Draw(c).text((1048-X0,961-Y0),'Funchal',font=f,fill=255)
    a=np.array(c,np.float32)/255
    mask=(a>0.08).astype(np.uint8)
    mask=cv2.dilate(mask,np.ones((3,3),np.uint8),1)
    # dot
    L=M.mean(2); bg=np.median(L)
    dy,dx=np.where(L[8:30,130:155]>bg+40); 
    cy,cx=dy.mean()+8,dx.mean()+130; print(name,'dot centre',cx+X0,cy+Y0, len(dy))
    cv2.circle(mask,(int(round(cx)),int(round(cy))),9,1,-1)
    P=cv2.inpaint(np.clip(M,0,255).astype(np.uint8),mask*255,4,cv2.INPAINT_TELEA)
    np.save(T+f'{name}_M.npy',M); np.save(T+f'{name}_P.npy',P.astype(np.float32)); np.save(T+f'{name}_mask.npy',mask)
    big=np.vstack([np.clip(M,0,255).astype(np.uint8),P])
    Image.fromarray(big).resize(((X1-X0)*4,(Y1-Y0)*8),Image.NEAREST).save(T+f'{name}_fix.png')
