import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys; sys.path.insert(0,_HERE); import srt
W=SMM_ROOT+'/work/long'; V=SMM_ROOT+'/vod'
c=srt.read(f'{W}/dl/video_madeira_docs/azenha_water_mills_of_madeira_1920x1080.en.srt')
srt.replace(c,'Cane was still being milled in the middle\nof Funchal within living memory,','Cane was still being milled\nwithin living memory,')
c=[x for x in c if 'from Funchal' not in x[2]]          # spoken studio line muted at 176.1
c=srt.trim(c,176.1)
srt.write(c,f'{V}/1218-yt-water-mills.en.srt')
print(len(c),c[-1])
