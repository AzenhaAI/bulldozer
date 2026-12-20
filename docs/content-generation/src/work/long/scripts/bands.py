import sys,subprocess,numpy as np
src,start,dur=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
sr=48000
p=subprocess.run(['ffmpeg','-v','error','-ss',str(start),'-t',str(dur),'-i',src,'-vn','-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True)
x=np.frombuffer(p.stdout,np.int16).astype(float)/32768
win=960; hop=480 # 20ms/10ms
fr=np.fft.rfftfreq(win,1/sr); w=np.hanning(win)
for i in range((len(x)-win)//hop):
    s=np.abs(np.fft.rfft(x[i*hop:i*hop+win]*w))**2
    tot=s.sum()+1e-12
    lo=s[(fr>80)&(fr<1000)].sum(); hi=s[(fr>3500)&(fr<10000)].sum()
    db=10*np.log10(tot+1e-12)
    t=start+i*hop/sr
    bar='#'*int(max(0,db+60)/2)
    print(f'{t:7.2f} {db:6.1f} lo={10*np.log10(lo+1e-12):6.1f} hi={10*np.log10(hi+1e-12):6.1f} hf%={100*hi/tot:5.1f} {bar}')
