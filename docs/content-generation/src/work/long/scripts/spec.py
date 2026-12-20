# spectrogram image with time grid: spec.py src start dur out
import sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
src,start,dur,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
sr=16000
p=subprocess.run(['ffmpeg','-v','error','-ss',str(start),'-t',str(dur),'-i',src,'-vn','-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True)
x=np.frombuffer(p.stdout,np.int16).astype(float)/32768
win=400; hop=80  # 25ms, 5ms
n=(len(x)-win)//hop
w=np.hanning(win)
S=np.array([np.abs(np.fft.rfft(x[i*hop:i*hop+win]*w)) for i in range(n)]).T  # freq x time
S=20*np.log10(S+1e-6); S=S[:160]  # up to 6.4k? 201 bins->8k; 160 bins->6.4kHz
S=np.clip((S-S.max()+70)/70,0,1)
img=(255*(1-S[::-1])).astype(np.uint8)
im=Image.fromarray(img).resize((n*2,320),Image.NEAREST).convert('RGB')
# rms
rms=np.array([np.sqrt(np.mean(x[i*hop:i*hop+win]**2)) for i in range(n)])
rdb=20*np.log10(rms+1e-6)
H=420; canvas=Image.new('RGB',(n*2,H+40),'white'); canvas.paste(im,(0,0)); d=ImageDraw.Draw(canvas)
f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',12)
for i in range(1,n):
    y1=320+100-int(np.clip((rdb[i-1]+70)/70,0,1)*100); y2=320+100-int(np.clip((rdb[i]+70)/70,0,1)*100)
    d.line(((i-1)*2,y1,i*2,y2),fill='red')
t0=np.ceil(start*10)/10
t=t0
while t<start+dur:
    px=int((t-start)/ (hop/sr))*2
    big=abs(t*2-round(t*2))<1e-6
    d.line((px,0,px,H),fill=(0,120,255) if big else (190,190,255))
    if big or True: d.text((px+1,H+2 if big else H+18),f'{t:.1f}',fill='black',font=f)
    t=round(t+0.1,3)
canvas.save(out)
