import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,os,json,shutil
sys.path.insert(0,os.path.join(_HERE,'../../kit')); import kit
S=SMM_ROOT; V=S+'/work/b1219/vid'; D=S+'/program/m/d'
jobs=[
 (V+'/pr23_what_is_this_stone_en_1080x1920.mp4', D+'/1219-pr23-stone-quiz.mp4', dict(secs=3,cut_at=21.0)),
 (S+'/src/socialkit/reels/r05-words.mp4', D+'/1219-r05-words-reel.mp4', dict(secs=3,cut_at=None)),
 (V+'/ativa_guess_PR9_1080x1920.mp4', D+'/1220-guess-pr9.mp4', dict(secs=3,cut_at=11.5)),
 (V+'/quiz_trail_highest_en_1080x1920.mp4', D+'/1220-backup-quiz-trail-highest.mp4', dict(secs=3,cut_at=10.5)),
 (V+'/pr23_levada_da_azenha_story_en_1080x1920.mp4', D+'/1221-pr23-story.mp4', dict(secs=3,cut_at=46.8,keep_audio=True)),
]
only=sys.argv[1:]
for src,out,kw in jobs:
    if only and not any(o in out for o in only): continue
    r=kit.add_endcard_video(src,out,'ativa','9x16',**kw)
    sz=os.path.getsize(out)
    print(json.dumps({'out':os.path.basename(out),'dur':r['duration'],'qr':r['qr'],'MB':round(sz/1e6,2)}),flush=True)
