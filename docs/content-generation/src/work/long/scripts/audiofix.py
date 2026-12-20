"""audiofix.py SRC OUT.wav [--mute a:b ...] [--trunc T] [--fadeout D] [--fade 0.015]
Decodes SRC audio (48 kHz stereo float), applies mutes with short raised-cosine fades,
optionally truncates to T s with a fade-out over the last D s. Writes 32-bit float WAV."""
import sys,subprocess,numpy as np,argparse,wave
ap=argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out')
ap.add_argument('--mute',action='append',default=[]); ap.add_argument('--trunc',type=float); ap.add_argument('--fadeout',type=float,default=0)
ap.add_argument('--fade',type=float,default=0.015); ap.add_argument('--pad',type=float,help='pad with silence to this length')
a=ap.parse_args(); sr=48000
p=subprocess.run(['ffmpeg','-v','error','-i',a.src,'-vn','-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True)
x=np.frombuffer(p.stdout,np.float32).reshape(-1,2).copy()
g=np.ones(len(x),np.float32); f=int(a.fade*sr)
def ramp(n): return (0.5-0.5*np.cos(np.linspace(0,np.pi,n))).astype(np.float32)
for m in a.mute:
    v=[float(q) for q in m.split(':')]; s,e=v[0],v[1]; i0,i1=int(s*sr),int(e*sr); f=int((v[2] if len(v)>2 else a.fade)*sr)
    g[max(0,i0-f):i0]*=ramp(min(f,i0))[::-1][:len(g[max(0,i0-f):i0])]
    g[i0:i1]=0
    g[i1:i1+f]*=ramp(f)[:len(g[i1:i1+f])]
x*=g[:,None]
if a.trunc:
    n=int(round(a.trunc*sr)); x=x[:n]
    if a.fadeout>0:
        k=int(a.fadeout*sr); x[-k:]*=ramp(k)[::-1][:,None]
if a.pad:
    n=int(round(a.pad*sr))
    if len(x)<n: x=np.vstack([x,np.zeros((n-len(x),2),np.float32)])
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','2','-i','-','-c:a','pcm_f32le',a.out],input=x.astype(np.float32).tobytes(),check=True)
print('wrote',a.out,len(x)/sr)
