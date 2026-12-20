import sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
src,start,end,step,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
tw=int(sys.argv[6]) if len(sys.argv)>6 else 640; th=tw*9//16; cols=int(sys.argv[7]) if len(sys.argv)>7 else 3
tmp=out+'_frames'; os.makedirs(tmp,exist_ok=True)
ts=[];t=start
while t<=end+1e-6: ts.append(round(t,3)); t+=step
ims=[]
for t in ts:
    p=f'{tmp}/{t:.3f}.png'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',src,'-frames:v','1','-vf',f'scale={tw}:{th}',p],check=True)
    if os.path.exists(p): ims.append((t,Image.open(p).convert('RGB')))
rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(cols*tw,rows*(th+22)),'white'); d=ImageDraw.Draw(S)
f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',18)
for i,(t,im) in enumerate(ims):
    x=(i%cols)*tw; y=(i//cols)*(th+22); S.paste(im,(x,y+22)); d.text((x+4,y+2),f'{int(t//60)}:{t%60:06.3f}',fill='black',font=f)
S.save(out,quality=85)
