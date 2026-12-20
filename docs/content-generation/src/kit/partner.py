"""Partner end card: the partner (shelter, club, event) is the focus; our app is a small "part of the series" footer.
Owner decision 20.12.2026: for partner videos this replaces the full official end card.
  partner_card(out, app, photo, title, socials, platform, note=None) -> 1080x1920 PNG
  append_card(video, card, out, secs=3.5)                            -> video + card (0.3 s fade-in), audio padded
The footer keeps the app icon, "Part of the <App> series · by Azenha.AI", azenha.ai/<app> and a small QR
azenha.ai/qr/<app>?s=<platform>, so kit/check.py can still read it."""
import os, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageOps
import kit

W, H = 1080, 1920

def partner_card(out, app, photo, title, socials, platform, note=None):
    name, bg, fg, ac, sub = kit.APPS[app]
    im = ImageOps.fit(ImageOps.exif_transpose(Image.open(photo)).convert('RGB'), (W, H), Image.LANCZOS, centering=(0.5, 0.45))
    im = im.filter(ImageFilter.GaussianBlur(18))
    im = Image.blend(im, Image.new('RGB', (W, H), (12, 14, 12)), 0.55)
    d = ImageDraw.Draw(im)
    y = 330 + max(0, 3 - len(socials)) * 230   # keep the block around the optical centre
    for l in title:
        d.text((W / 2, y), l, font=kit.F('ExtraBold', 92), fill='white', anchor='mm'); y += 108
    y += 40
    if note: d.text((W / 2, y), note, font=kit.F('SemiBold', 40), fill=(230, 230, 230), anchor='mm'); y += 90
    for net, handle in socials:   # big, high-contrast handle cards
        d.rounded_rectangle((110, y, W - 110, y + 170), 44, fill='white')
        d.text((W / 2, y + 52), net, font=kit.F('SemiBold', 34), fill=(90, 90, 90), anchor='mm')
        d.text((W / 2, y + 112), handle, font=kit.F('ExtraBold', 62), fill=(20, 20, 20), anchor='mm')
        y += 200
    # small series footer
    fh = 190; fy = H - fh
    d.rectangle((0, fy, W, H), fill=bg)
    isz = 92; ic = kit.icon(app, isz); im.paste(ic, (50, fy + (fh - isz) // 2), ic)
    tx = 50 + isz + 26
    d.text((tx, fy + 70), f'Part of the {name} series', font=kit.F('Bold', 36), fill=fg, anchor='lm')
    d.text((tx, fy + 120), f'azenha.ai/{app} · by Azenha.AI', font=kit.F('Medium', 30), fill=ac, anchor='lm')
    qs = 150; q = Image.new('RGB', (qs, qs), 'white'); q.paste(kit.qr(f'https://azenha.ai/qr/{app}?s={platform}', qs - 12), (6, 6))
    im.paste(q, (W - 50 - qs, fy + (fh - qs) // 2))
    im.save(out); return out

def append_card(video, card, out, secs=3.5):
    pr = kit.probe(video); dur = float(pr['format']['duration'])
    has_a = any(s['codec_type'] == 'audio' for s in pr['streams'])
    fc = (f"[0:v]scale={W}:{H},setsar=1,fps=30,format=yuv420p[v0];[1:v]scale={W}:{H},setsar=1,fps=30,format=yuv420p,"
          f"trim=0:{secs},setpts=PTS-STARTPTS,fade=in:st=0:d=0.3[v1];[v0][v1]concat=n=2:v=1:a=0[v]")
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', video, '-loop', '1', '-t', str(secs), '-i', card]
    if has_a:
        fc += f";[0:a]apad=whole_dur={dur + secs}[a]"; maps = ['-map', '[v]', '-map', '[a]']
    else:
        cmd += ['-f', 'lavfi', '-t', str(dur + secs), '-i', 'anullsrc=r=48000:cl=stereo']; maps = ['-map', '[v]', '-map', '2:a']
    subprocess.run(cmd + ['-filter_complex', fc] + maps + ['-c:v', 'libx264', '-preset', 'slow', '-crf', '23', '-maxrate', '4.5M',
                   '-bufsize', '9M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out], check=True)
    return out
