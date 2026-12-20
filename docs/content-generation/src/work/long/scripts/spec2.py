# finer spectrogram 0-4kHz: spec2.py src start dur out
import sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
src,start,dur,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
sr=16000
p=subprocess.run(['ffmpeg','-v','error','-ss',str(start),'-t',str(dur),'-i',src,'-vn','-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True)
x=np.frombuffer(p.stdout,np.int16).astype(float)/32768
win=512; hop=32  # 2ms hop
n=(len(x)-win)//hop; w=np.hanning(win)
S=np.array([np.abs(np.fft.rfft(x[i*hop:i*hop+win]*w)) for i in range(n)]).T
S=20*np.log10(S+1e-6); S=S[:129]  # 0-4kHz
S=np.clip((S-S.max()+60)/60,0,1)
img=(255*(1-S[::-1])).astype(np.uint8)
im=Image.fromarray(img).resize((n*3,387),Image.BILINEAR).convert('RGB')
c=Image.new('RGB',(n*3,420),'white'); c.paste(im,(0,0)); d=ImageDraw.Draw(c)
f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',11)
t=np.ceil(start*100)/100
while t<start+dur-0.03:
    px=int((t-start+win/2/sr)/(hop/sr))*3
    big=abs(t*20-round(t*20))<1e-6
    d.line((px,0,px,387),fill=(0,120,255) if big else (210,210,255))
    if big: d.text((px+1,392),f'{t:.2f}',fill='black',font=f)
    t=round(t+0.01,3)
c.save(out)
