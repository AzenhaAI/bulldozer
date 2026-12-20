import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,subprocess,json
sys.path.insert(0,os.path.join(_HERE,'../../../kit')); import kit
sys.path.insert(0,_HERE); import srt
W=SMM_ROOT+'/work/long'; V=SMM_ROOT+'/vod'
D=f'{W}/dl/video_cultural_map'
src=f'{D}/bulldozer_cultural_map_1920x1080.mp4'
CUT=510.0; CARD=10.0; T=CUT+CARD
r=kit.add_endcard_video(src,f'{V}/1229-yt-cultural-map-endcard.mp4','bulldozer','16x9',CARD,CUT,keep_audio=False)
print(json.dumps(r))
for lg in ['pt','de','ru']:
    tmpw=f'{W}/tmp/cm_{lg}.wav'
    subprocess.run(['python3',f'{_HERE}/audiofix.py',f'{D}/bulldozer_cultural_map_1920x1080.{lg}.m4a',tmpw,'--trunc',str(CUT),'--fadeout','1.0','--pad',str(T)],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',tmpw,'-c:a','aac','-b:a','128k','-movflags','+faststart',f'{V}/1229-yt-cultural-map.{lg}.m4a'],check=True)
    print(lg, kit.probe(f'{V}/1229-yt-cultural-map.{lg}.m4a')['format'])
for lg in ['en','pt','de','ru']:
    c=srt.read(f'{D}/bulldozer_cultural_map_1920x1080.{lg}.srt')
    n0=len(c); c=srt.trim(c,CUT)
    srt.write(c,f'{V}/1229-yt-cultural-map.{lg}.srt'); print(lg,n0,'->',len(c),c[-1])
