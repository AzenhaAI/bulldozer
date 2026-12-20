import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,subprocess,json
sys.path.insert(0,os.path.join(_HERE,'../../../kit')); import kit
W=SMM_ROOT+'/work/long'; V=SMM_ROOT+'/vod'
src=f'{W}/dl/ativa_levada_walk/ativa_madeira_levada_slow_walk_music_only_1920x1080.mp4'
CUT=248.4; CARD=10.0; T=CUT+CARD
subprocess.run(['python3',f'{_HERE}/audiofix.py',src,f'{W}/tmp/music_a.wav','--trunc',str(T),'--fadeout','3.0'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-i',f'{W}/tmp/music_a.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','flac','-t',str(T),f'{W}/tmp/music_src.mkv'],check=True)
r=kit.add_endcard_video(f'{W}/tmp/music_src.mkv',f'{V}/0102-yt-levada-slow-walk-music_1920x1080.mp4','ativa','16x9',CARD,CUT,keep_audio=True)
print(json.dumps(r))
