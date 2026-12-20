import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,subprocess
S=SMM_ROOT; sys.path.insert(0,os.path.join(_HERE,'../kit')); import kit
from PIL import Image,ImageDraw,ImageFont
F=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',int(s))
a=Image.open(S+'/program/m/ig/12-quiz-1.png').convert('RGB'); b=Image.open(S+'/program/m/sm/12-quiz-2.png').convert('RGB')
BG=a.getpixel((5,5)); GR=(52,209,123)
b=b.crop((0,0,1080,1120))
W,H,fps=1080,1920,30; T1=7.0; T2=4.5
def fr(t):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    if t<T1:
        q=a.copy(); dq=ImageDraw.Draw(q); dq.rectangle((40,870,1040,945),fill=BG)
        n=5-int(t/(T1/5)); dq.text((84,882),f'Answers in {max(1,n)}…  Comment yours 👇'.replace(' 👇',''),font=F('SemiBold',40),fill=GR)
        im.paste(q,(0,285))
    else:
        im.paste(b,(0,330))
        d.text((W/2,1560),'How many did you get?',font=F('Bold',52),fill=(242,245,243),anchor='mm')
    return im
for f in range(int((T1+T2)*fps)): fr(f/fps).save(f'{S}/q12/fr/{f:04d}.png')
subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(fps),'-i',f'{S}/q12/fr/%04d.png','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',f'{S}/q12/raw.mp4'],check=True)
print(kit.add_endcard_video(f'{S}/q12/raw.mp4',f'{S}/q12/portugal_or_brazil_quiz_1080x1920.mp4','papagaio','9x16',3))
fr(1).save(f'{S}/q12/cover.png')
