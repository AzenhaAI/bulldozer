# print per-frame mean abs diff in a window to locate cuts
import sys,subprocess,numpy as np
src,start,dur=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
W,H=192,108
p=subprocess.run(['ffmpeg','-v','error','-ss',str(start),'-i',src,'-t',str(dur),'-vf',f'scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True)
a=np.frombuffer(p.stdout,np.uint8).reshape(-1,H,W).astype(float)
prev=None
for i,f in enumerate(a):
    t=start+i/30
    m=f.mean()
    dd=abs(f-prev).mean() if prev is not None else 0
    print(f'{t:8.3f} mean={m:6.2f} diff={dd:6.2f}')
    prev=f
