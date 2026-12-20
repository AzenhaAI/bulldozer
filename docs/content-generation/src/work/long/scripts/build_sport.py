import sys,subprocess,json
sys.path.insert(0,'/tmp/claude-0/s/610387975501/scratchpad/kit'); import kit
sys.path.insert(0,'/tmp/claude-0/s/610387975501/scratchpad/work/long/scripts'); import srt
W='/tmp/claude-0/s/610387975501/scratchpad/work/long'; V='/tmp/claude-0/s/610387975501/scratchpad/vod'
src=f'{W}/dl/video_madeira_docs/ativa_sport_and_outdoors_1920x1080.mp4'
subprocess.run(['python3',f'{W}/scripts/audiofix.py',src,f'{W}/tmp/sport_a.wav','--mute','101.06:102.20'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-i',f'{W}/tmp/sport_a.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','flac',f'{W}/tmp/sport_src.mkv'],check=True)
r=kit.add_endcard_video(f'{W}/tmp/sport_src.mkv',f'{V}/1222-ativa-sport-and-outdoors-endcard.mp4','ativa','16x9',10,148.1,keep_audio=True)
print(json.dumps(r))
c=srt.read(f'{W}/dl/video_madeira_docs/ativa_sport_and_outdoors_1920x1080.en.srt')
srt.replace(c,'Sail out of Funchal, or go to sea to watch\ndolphins and, in season, whales.','Or go to sea to watch dolphins\nand, in season, whales.')
for x in c:
    if x[2].startswith('Or go to sea'): x[0]=102.28
c=srt.trim(c,r['duration'])
srt.write(c,f'{V}/1222-ativa-sport-and-outdoors.en.srt'); print(len(c))
