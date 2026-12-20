import sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
src,start,end,step,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
tmp=out+'_frames'; os.makedirs(tmp,exist_ok=True)
ts=[];t=start
while t<=end+1e-6: ts.append(round(t,3)); t+=step
ims=[]
for t in ts:
    p=f'{tmp}/{t:.3f}.png'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',src,'-frames:v','1','-vf','scale=384:216',p],check=True)
    if os.path.exists(p): ims.append((t,Image.open(p).convert('RGB')))
cols=5; rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(cols*384,rows*(216+20)),'white'); d=ImageDraw.Draw(S)
f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',16)
for i,(t,im) in enumerate(ims):
    x=(i%cols)*384; y=(i//cols)*236; S.paste(im,(x,y+20)); d.text((x+4,y+2),f'{int(t//60)}:{t%60:06.3f}',fill='black',font=f)
S.save(out)
