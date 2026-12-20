import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
src,out,start,end,step=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5])
ts=[];t=start
while t<=end+1e-6: ts.append(round(t,2)); t+=step
ims=[]
for t in ts:
    p=f'{SMM_ROOT}/work/b1219/frames/_f.png'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',src,'-frames:v','1','-vf','scale=216:-1',p],check=True)
    im=Image.open(p).convert('RGB'); d=ImageDraw.Draw(im); d.rectangle((0,0,70,22),fill='black'); d.text((3,3),f'{t:.2f}',fill='yellow'); ims.append(im)
w,h=ims[0].size; cols=min(8,len(ims)); rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(cols*w,rows*h),'white')
for i,im in enumerate(ims): S.paste(im,((i%cols)*w,(i//cols)*h))
S.save(out)
