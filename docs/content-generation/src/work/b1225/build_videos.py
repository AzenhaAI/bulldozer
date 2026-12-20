import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,os,json,shutil,subprocess,math,random
sys.path.insert(0,os.path.join(_HERE,'../../kit')); import kit
from PIL import Image,ImageDraw
S=SMM_ROOT; W=S+'/work/b1225'; D=S+'/program/m/d'
BG,INK,GOLD,SUB='#1F4D32','#F5F2EA','#FFD229','#B9CBB9'
only=sys.argv[1:]
def want(k): return not only or k in only
def rep(out):
    sz=os.path.getsize(out); p=kit.probe(out)
    print(json.dumps({'out':os.path.basename(out),'dur':round(float(p['format']['duration']),2),'MB':round(sz/1e6,2),'qr':kit.qr_check(out+'.end.png')}),flush=True)

# Boas Festas 5 s animation
if want('bf'):
    fd=W+'/tmp/bf'; os.makedirs(fd,exist_ok=True)
    random.seed(3); dots=[(random.randint(0,1080),random.randint(-1920,1920),random.choice([3,4,5,6,8]),random.random()) for _ in range(140)]
    def star(d,cx,cy,r,fill,pts=8,inner=0.42,rot=0):
        P=[(cx+(r if i%2==0 else r*inner)*math.cos(math.pi*i/pts-math.pi/2+rot),cy+(r if i%2==0 else r*inner)*math.sin(math.pi*i/pts-math.pi/2+rot)) for i in range(pts*2)]
        d.polygon(P,fill=fill)
    def mix(c1,c2,a):
        c1=tuple(int(c1[i:i+2],16) for i in (1,3,5)); c2=tuple(int(c2[i:i+2],16) for i in (1,3,5)); return tuple(round(c1[k]+(c2[k]-c1[k])*a) for k in range(3))
    ease=lambda x:1-(1-max(0,min(1,x)))**3
    N=150
    for f in range(N):
        t=f/30; im=Image.new('RGB',(1080,1920),BG); d=ImageDraw.Draw(im)
        for x,y,r,ph in dots:
            yy=(y+t*90)%3840-1920
            if 0<=yy<=1920:
                a=0.35+0.35*math.sin(t*3+ph*6)
                d.ellipse((x-r,yy-r,x+r,yy+r),fill=mix(BG,'#FFD229' if ph>0.7 else '#6f9c7c',a))
        s=ease(t/0.9); star(d,540,620,130*s+1,GOLD,rot=t*0.3)
        a1=ease((t-0.6)/0.8); d.text((540,960+40*(1-a1)),'Boas Festas',font=kit.F('Black',150),fill=mix(BG,INK,a1),anchor='mm')
        a2=ease((t-1.4)/0.8)
        d.text((540,1130),'Merry Christmas',font=kit.F('Regular',60),fill=mix(BG,SUB,a2),anchor='mm')
        d.text((540,1210),'and a happy 2027',font=kit.F('Regular',60),fill=mix(BG,SUB,a2),anchor='mm')
        im.save(f'{fd}/{f:04d}.png')
        if f==N-1: im.save(D+'/1225-boas-festas-cover.png')
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',f'{fd}/%04d.png','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',W+'/tmp/bf.mp4'],check=True)
    kit.add_endcard_video(W+'/tmp/bf.mp4',D+'/1225-boas-festas-short.mp4','ativa','9x16',3); rep(D+'/1225-boas-festas-short.mp4')

dl=W+'/dl'
if want('tf'):
    kit.add_endcard_video(dl+'/quest_tf_vertical_wheels_en_1080x1920.mp4',D+'/1226-mills-true-false-short.mp4','ativa','9x16',3,7.55); rep(D+'/1226-mills-true-false-short.mp4')
    subprocess.run(['ffmpeg','-v','error','-y','-ss','3.0','-i',dl+'/quest_tf_vertical_wheels_en_1080x1920.mp4','-frames:v','1','-q:v','2',D+'/1226-mills-true-false-cover.jpg'],check=True)
if want('mm'):
    kit.add_endcard_video(dl+'/fact_how_madeira_mills_worked_en_1080x1920.mp4',D+'/1228-mills-micro-short.mp4','ativa','9x16',3,7.55); rep(D+'/1228-mills-micro-short.mp4')
if want('r01'):
    kit.add_endcard_video(S+'/src/socialkit/reels/r01-miut.mp4',D+'/1226-r01-miut-reel.mp4','ativa','9x16',3); rep(D+'/1226-r01-miut-reel.mp4')
    shutil.copy(S+'/src/socialkit/reels/r01-miut-cover.png',D+'/1226-r01-miut-cover.png')
if want('why'):
    src=dl+'/azenha_studio_why_the_name_en_1080x1920.mp4'
    # video 0-23.0 s (studio card starts at 23.03) + 0.8 s freeze of the last frame; audio 0-23.25 then silence (voice "from Funchal" starts 23.37)
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex',
        '[0:v]trim=0:23.0,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=0.8[v];[0:a]atrim=0:23.25,asetpts=PTS-STARTPTS,apad=whole_dur=23.8[a]',
        '-map','[v]','-map','[a]','-c:v','libx264','-crf','16','-c:a','flac',W+'/tmp/why_src.mkv'],check=True)
    kit.add_endcard_video(W+'/tmp/why_src.mkv',D+'/1227-why-azenha-short.mp4','ativa','9x16',3,23.8); rep(D+'/1227-why-azenha-short.mp4')
    shutil.copy(dl+'/cover_studio_en.jpg',D+'/1227-why-azenha-cover.jpg')
