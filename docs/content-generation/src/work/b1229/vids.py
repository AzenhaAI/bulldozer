import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,json; sys.path.insert(0,os.path.join(_HERE,'../../kit')); import kit
D=SMM_ROOT+'/program/m/d'; L=SMM_ROOT+'/work/b1229/dl/'
print(kit.add_endcard_video(L+'bulldozer_guess_country_prt_1080x1920.mp4',D+'/1229-guess-portugal-short.mp4','bulldozer','9x16',3,16.5))
print(kit.add_endcard_video(L+'levada_history_en_1080x1920.mp4',D+'/1230-levada-history-short.mp4','ativa','9x16',3,33.1,keep_audio=True))
print(kit.add_endcard_video(L+'fact_what_is_a_levada_en_1080x1920.mp4',D+'/1231-what-is-a-levada-short.mp4','ativa','9x16',3,7.7))
