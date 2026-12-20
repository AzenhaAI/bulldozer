import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,subprocess,json
from PIL import Image,ImageDraw
src,out,step=sys.argv[1],sys.argv[2],float(sys.argv[3])
d=float(json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','json',src],capture_output=True,text=True).stdout)['format']['duration'])
ts=[];t=0.3
while t<d: ts.append(t); t+=step
ts.append(d-0.1)
w,h=216,384; cols=8; rows=(len(ts)+cols-1)//cols
S=Image.new('RGB',(cols*w,rows*(h+20)),'white'); D=ImageDraw.Draw(S)
for i,t in enumerate(ts):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',src,'-frames:v','1','-vf',f'scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}',SMM_ROOT+'/work/b1229/fr/_f.png'])
    S.paste(Image.open(SMM_ROOT+'/work/b1229/fr/_f.png'),((i%cols)*w,(i//cols)*(h+20)))
    D.text(((i%cols)*w+4,(i//cols)*(h+20)+h+3),f'{t:.1f}s',fill='black')
S.save(out); print(d,len(ts))
