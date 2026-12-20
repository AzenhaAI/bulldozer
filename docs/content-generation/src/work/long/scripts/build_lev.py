import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,subprocess,json
sys.path.insert(0,os.path.join(_HERE,'../../../kit')); import kit
W=SMM_ROOT+'/work/long'; V=SMM_ROOT+'/vod'
src=f'{W}/dl/video_madeira_docs/ativa_how_levadas_were_built_1920x1080.mp4'
subprocess.run(['python3',f'{_HERE}/audiofix.py',src,f'{W}/tmp/lev_a.wav','--mute','86.24:87.05'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-i',f'{W}/tmp/lev_a.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','flac',f'{W}/tmp/lev_src.mkv'],check=True)
r=kit.add_endcard_video(f'{W}/tmp/lev_src.mkv',f'{V}/1217-yt-how-levadas-were-built_1920x1080.mp4','ativa','16x9',10,159.2,keep_audio=True)
print(json.dumps(r))
