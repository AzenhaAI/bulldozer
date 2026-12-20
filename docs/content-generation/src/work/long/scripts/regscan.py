# mean of region per frame: regscan.py src start dur x0 y0 x1 y1
import sys,subprocess,numpy as np
src,start,dur=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); x0,y0,x1,y1=map(int,sys.argv[4:8])
w,h=x1-x0,y1-y0
p=subprocess.run(['ffmpeg','-v','error','-ss',str(start),'-i',src,'-t',str(dur),'-vf',f'crop={w}:{h}:{x0}:{y0}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True)
a=np.frombuffer(p.stdout,np.uint8).reshape(-1,h,w,3).astype(float)
prev=None
for i,f in enumerate(a):
    d=abs(f-prev).mean() if prev is not None else 0
    print(f'{start+i/30:8.3f} mean={f.mean():6.2f} max={f.max():5.0f} d={d:6.2f}')
    prev=f
