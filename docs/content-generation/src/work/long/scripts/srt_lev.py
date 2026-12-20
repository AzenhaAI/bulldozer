import sys; sys.path.insert(0,'/tmp/claude-0/s/610387975501/scratchpad/work/long/scripts'); import srt
W='/tmp/claude-0/s/610387975501/scratchpad/work/long'; V='/tmp/claude-0/s/610387975501/scratchpad/vod'
c=srt.read(f'{W}/dl/video_madeira_docs/ativa_how_levadas_were_built_1920x1080.en.srt')
srt.replace(c,'shows a walled water lane above Funchal.','shows a walled water lane.')
for x in c:
    if x[2].endswith('shows a walled water lane.'): x[1]=86.24
c=srt.trim(c,169.2)
srt.write(c,f'{V}/1217-yt-how-levadas-were-built.en.srt')
print(len(c),c[-1])
