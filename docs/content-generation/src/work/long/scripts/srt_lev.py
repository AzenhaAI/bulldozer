import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys; sys.path.insert(0,_HERE); import srt
W=SMM_ROOT+'/work/long'; V=SMM_ROOT+'/vod'
c=srt.read(f'{W}/dl/video_madeira_docs/ativa_how_levadas_were_built_1920x1080.en.srt')
srt.replace(c,'shows a walled water lane above Funchal.','shows a walled water lane.')
for x in c:
    if x[2].endswith('shows a walled water lane.'): x[1]=86.24
c=srt.trim(c,169.2)
srt.write(c,f'{V}/1217-yt-how-levadas-were-built.en.srt')
print(len(c),c[-1])
