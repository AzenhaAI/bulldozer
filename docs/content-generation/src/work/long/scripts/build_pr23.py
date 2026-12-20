import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,subprocess,json
sys.path.insert(0,os.path.join(_HERE,'../../../kit')); import kit
sys.path.insert(0,_HERE); import srt
W=SMM_ROOT+'/work/long'; V=SMM_ROOT+'/vod'
src=f'{W}/dl/ativa_pr23_levada_da_azenha/ativa_pr23_levada_da_azenha_slow_walk_1920x1080.mp4'
CUT=282.9; CARD=8.0; T=CUT+CARD
# music keeps playing under the card and fades out over its last 2.5 s
subprocess.run(['python3',f'{_HERE}/audiofix.py',src,f'{W}/tmp/pr23_a.wav','--trunc',str(T),'--fadeout','2.5'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-i',f'{W}/tmp/pr23_a.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','flac','-t',str(T),f'{W}/tmp/pr23_src.mkv'],check=True)
print(kit.probe(f'{W}/tmp/pr23_src.mkv')['format'])
r=kit.add_endcard_video(f'{W}/tmp/pr23_src.mkv',f'{V}/1226-yt-pr23-levada-da-azenha-slow-walk_1920x1080.mp4','ativa','16x9',CARD,CUT,keep_audio=True)
print(json.dumps(r))
base=f'{W}/dl/ativa_pr23_levada_da_azenha/ativa_pr23_levada_da_azenha_slow_walk_1920x1080'
fix={'en':[('Every ship that watered at Funchal left','Every ship that watered at Madeira left'),
           ('which drew the line between the\ncaptaincies of Funchal and Machico.','which drew the line between\nthe island\'s two captaincies.')],
     'pt':[('Cada navio que fazia aguada no Funchal','Cada navio que fazia aguada na Madeira'),
           ('que traçava a linha divisória entre as\ncapitanias do Funchal e de Machico.','que traçava a linha divisória entre\nas duas capitanias da ilha.')],
     'de':[('in Funchal Wasser nahm','auf Madeira Wasser nahm'),
           ('der die Grenze zwischen den Kapitanien\nFunchal und Machico bildete.','der die Grenze zwischen den beiden\nKapitanien der Insel bildete.')],
     'ru':[('в Фуншале','на Мадейре'),
           ('который был границей между капитаниями\nФуншал и Машику.','который был границей между\nдвумя капитаниями острова.')]}
for lg,reps in fix.items():
    c=srt.read(f'{base}.{lg}.srt')
    for a,b in reps: srt.replace(c,a,b)
    c=srt.trim(c,282.85)
    srt.write(c,f'{V}/1226-yt-pr23-slow-walk.{lg}.srt'); print(lg,len(c),c[-1][:2])
