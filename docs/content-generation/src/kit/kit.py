"""Azenha SMM kit: app band with QR for images, official end cards for videos.
Safe to import (no side effects).
  apply_band(src,out,app,platform)  -> image with bottom band: icon, name, by Azenha.AI, azenha.ai/<app>, App Store + Google Play badges, QR azenha.ai/qr/<app>?s=<platform>
  qr_check(path)                    -> decoded QR string ('' if unreadable)
  probe(path)                       -> ffprobe dict
  add_endcard_video(src,out,app,orient='9x16'|'16x9',secs=3,cut_at=None,keep_audio=False)
apps: ativa, papagaio, bulldozer, alfacat"""
import sys,os,subprocess,json as _json
from PIL import Image,ImageDraw,ImageFont
import qrcode
KIT=os.path.dirname(os.path.abspath(__file__))   # kit assets in the repo: icons/, endcards/, badges/
ROOT=os.environ.get('SMM_ROOT','')                 # working folder for media and outputs (program/, vod/, work/)
def root(*parts):
    """Path under $SMM_ROOT; exits with a clear message if it is not set."""
    if not ROOT: sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
    return os.path.join(ROOT,*parts)
def _asset(*parts):
    """Kit asset: the repo's kit/ folder first, then $SMM_ROOT/kit/."""
    for base in (KIT, os.path.join(ROOT,'kit') if ROOT else None):
        if base and os.path.exists(os.path.join(base,*parts)): return os.path.join(base,*parts)
    sys.exit(f"kit asset missing: {'/'.join(parts)} (put it in {KIT}/{'/'.join(parts)})")
I='/usr/share/fonts/opentype/inter/'; F=lambda w,s:ImageFont.truetype(I+f'Inter-{w}.otf',max(8,int(s)))
APPS={'ativa':('Madeira Ativa','#16382A','#f5f2ea','#ffd229','#b9cbb9'),'papagaio':('PapaGaio','#0e1a14','#f2f5f3','#34d17b','#9fb8aa'),
      'bulldozer':('BullDozer Stats','#17191f','#ffffff','#ffb000','#9aa0ab'),'alfacat':('AlfaCat','#0b1f1d','#eef7f5','#2dd4bf','#8fb5ae')}
_B={}
def _badge(n):
    if n not in _B: b=Image.open(_asset('badges',f'{n}.png')).convert('RGBA'); _B[n]=b.crop(b.getbbox())
    return _B[n]
def badges(h):
    ap,gp=_badge('apple'),_badge('google')
    a=ap.resize((round(ap.width*h/ap.height),h),Image.LANCZOS); g=gp.resize((round(gp.width*h/gp.height),h),Image.LANCZOS)
    gap=max(8,h//3); o=Image.new('RGBA',(a.width+gap+g.width,h),(0,0,0,0)); o.paste(a,(0,0),a); o.paste(g,(a.width+gap,0),g); return o
def qr(url,box):
    q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,border=1,box_size=10); q.add_data(url); q.make(fit=True)
    return q.make_image(fill_color='black',back_color='white').convert('RGB').resize((box,box),Image.NEAREST)
def icon(app,sz):
    im=Image.open(_asset('icons',f'{app}.png')).convert('RGBA').resize((sz,sz),Image.LANCZOS)
    m=Image.new('L',(sz,sz),0); ImageDraw.Draw(m).rounded_rectangle((0,0,sz-1,sz-1),round(sz*.22),fill=255)
    o=Image.new('RGBA',(sz,sz),(0,0,0,0)); o.paste(im,(0,0),m)
    if app=='ativa':  # same green as its own ground: an outline keeps it a tile
        ImageDraw.Draw(o).rounded_rectangle((1,1,sz-2,sz-2),round(sz*.22),outline=(234,227,210,150),width=max(2,sz//55))
    return o
def apply(src,out,app,tag,credit=True):
    name,bg,fg,ac,sub=APPS[app]
    im=Image.open(src).convert('RGB'); W,H=im.size
    bh=round(min(H*(0.17 if H>W else 0.21),W*0.25)); k=(H-bh)/H
    c=im.resize((round(W*k),H-bh),Image.LANCZOS)
    o=Image.new('RGB',(W,H),im.getpixel((3,3))); o.paste(c,((W-c.width)//2,0))
    d=ImageDraw.Draw(o); d.rectangle((0,H-bh,W,H),fill=bg)
    m=round(W*0.045); y0=H-bh
    isz=round(bh*0.46); ic=icon(app,isz); o.paste(ic,(m,y0+round(bh*0.13)),ic)
    tx=m+isz+round(bh*0.12)
    fs=bh*0.17; d.text((tx,y0+bh*0.24),name,font=F('ExtraBold',fs),fill=fg,anchor='lm')
    d.text((tx,y0+bh*0.45),f'azenha.ai/{app}',font=F('Bold',fs*0.72),fill=ac,anchor='lm')
    qs_=max(round(bh*0.84),124); limit=W-m-qs_-d.textlength('to install',font=F('SemiBold',bh*0.10))-bh*0.16
    if credit:
        cf=F('Medium',fs*0.56); cw=d.textlength('by Azenha.AI',font=cf)
        nw=d.textlength(name,font=F('ExtraBold',fs)); uw=d.textlength(f'azenha.ai/{app}',font=F('Bold',fs*0.72))
        if tx+nw+bh*0.07+cw<=limit: d.text((tx+nw+bh*0.07,y0+bh*0.255),'by Azenha.AI',font=cf,fill=sub,anchor='lm')
        elif tx+uw+bh*0.07+cw<=limit: d.text((tx+uw+bh*0.07,y0+bh*0.455),'by Azenha.AI',font=cf,fill=sub,anchor='lm')
        else:
            bw_=badges(round(bh*0.24)).width; d.text((m+bw_+bh*0.07,y0+round(bh*0.68)+bh*0.12),'by Azenha.AI',font=cf,fill=sub,anchor='lm')
    b=badges(round(bh*0.24)); o.paste(b,(m,y0+round(bh*0.68)),b)
    qs=max(round(bh*0.84),124); t=Image.new('RGB',(qs,qs),'white'); t.paste(qr(f'https://azenha.ai/qr/{app}?s={tag}',qs-12),(6,6))
    qx=W-m-qs; o.paste(t,(qx,y0+(bh-qs)//2))
    d.text((qx-round(bh*0.08),y0+bh/2),'Scan\nto install',font=F('SemiBold',bh*0.10),fill=sub,anchor='rm',align='right')
    o.save(out)
def apply_band(src,out,app,platform,credit=True):
    """Shrinks the image and adds the app band at the bottom (QR azenha.ai/qr/<app>?s=<platform>)."""
    apply(src,out,app,platform,credit); return out
def qr_check(path):
    """Decode the QR in an image (or a frame PNG). Returns the decoded string ('' if unreadable)."""
    import cv2
    im=cv2.imread(path)
    if im is None: return ''
    det=cv2.QRCodeDetector()
    for sc in (1,2,0.5):
        x=im if sc==1 else cv2.resize(im,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC)
        s=det.detectAndDecode(x)[0]
        if s: return s
    return ''
def probe(path):
    r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration,size:stream=index,codec_type,codec_name,width,height,r_frame_rate','-of','json',path],capture_output=True,text=True)
    return _json.loads(r.stdout or '{}')
def add_endcard_video(src,out,app,orient='9x16',secs=3,cut_at=None,keep_audio=False):
    """Trim src at cut_at (s), append the official end card (kit/endcards/<app>-endcard-<orient>.png) for `secs` s with a 0.3 s fade-in.
    keep_audio=False: audio trimmed at cut_at, faded out over 1 s, padded with silence under the card.
    keep_audio=True: the source audio runs on untouched (use when narration continues over the old card; card length = rest of the source).
    Encodes libx264 crf 21, writes the last frame to out+'.end.png'. Returns {'out','duration','qr'}."""
    W,H=(1080,1920) if orient=='9x16' else (1920,1080)
    card=_asset('endcards',f'{app}-endcard-{orient}.png')
    pr=probe(src); dur=float(pr['format']['duration'])
    has_a=any(s['codec_type']=='audio' for s in pr.get('streams',[]))
    cut=float(cut_at) if cut_at is not None else dur
    if keep_audio: secs=max(secs,round(dur-cut,3))
    fr=next((s['r_frame_rate'] for s in pr['streams'] if s['codec_type']=='video'),'30/1'); fps=30 if fr in ('0/0',) else fr
    vf=(f"[0:v]trim=0:{cut},setpts=PTS-STARTPTS,scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,fps={fps},format=yuv420p,setsar=1[v0];"
        f"[1:v]scale={W}:{H},fps={fps},format=yuv420p,setsar=1,trim=0:{secs},setpts=PTS-STARTPTS,fade=in:st=0:d=0.3[v1];[v0][v1]concat=n=2:v=1:a=0[v]")
    total=cut+secs
    cmd=['ffmpeg','-v','error','-y','-i',src,'-loop','1','-t',str(secs),'-i',card]
    if has_a and keep_audio:
        fc=vf; maps=['-map','[v]','-map','0:a?']; ac=['-c:a','aac','-b:a','160k']
    elif has_a:
        fc=vf+f";[0:a]atrim=0:{cut},asetpts=PTS-STARTPTS,afade=out:st={max(0,cut-1)}:d=1,apad=whole_dur={total}[a]"; maps=['-map','[v]','-map','[a]']; ac=['-c:a','aac','-b:a','160k']
    else:
        cmd+=['-f','lavfi','-t',str(total),'-i','anullsrc=r=48000:cl=stereo']
        fc=vf; maps=['-map','[v]','-map','2:a']; ac=['-c:a','aac','-b:a','128k']
    cmd+=['-filter_complex',fc]+maps+['-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p']+ac+['-shortest' if not keep_audio else '-movflags','+faststart' if keep_audio else '-movflags']
    if not keep_audio: cmd+=['+faststart']
    cmd+=[out]
    subprocess.run(cmd,check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-sseof','-0.5','-i',out,'-frames:v','1',out+'.end.png'],check=True)
    return {'out':out,'duration':float(probe(out)['format']['duration']),'qr':qr_check(out+'.end.png')}
