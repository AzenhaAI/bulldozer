import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,glob,os,subprocess
sys.path.insert(0,os.path.join(_HERE,'../../kit')); import kit
D=SMM_ROOT+'/program/m/d/'
W=SMM_ROOT+'/work/verify0103/'
for f in sorted(glob.glob(D+'010[3-7]-*')):
    b=os.path.basename(f)
    if f.endswith('.mp4'):
        out=W+b+'.last.png'
        subprocess.run(['ffmpeg','-y','-loglevel','error','-sseof','-0.5','-i',f,'-frames:v','1','-update','1',out])
        try: r=kit.qr_check(out)
        except Exception as e: r=repr(e)
        print(b, kit.probe(f), r)
    else:
        try: r=kit.qr_check(f)
        except Exception as e: r=repr(e)
        from PIL import Image
        print(b, Image.open(f).size, r)
