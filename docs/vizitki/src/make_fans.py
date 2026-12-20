"""Three phones fanned out, transparent ground: python3 make_fans.py -> fans/<app>.png
Light theme throughout (owner, 20.12.2026). Madeira Ativa: its App Store screenshots (framed
posters, so the screen is cut out of the frame). PapaGaio, BullDozer Stats, AlfaCat: the store
shows only dark screens, so shots/ holds the light theme of the web apps at azenha.ai/<app>,
taken at 393 x 852 with a drawn status bar on top."""
import os
from PIL import Image, ImageDraw, ImageFilter
H = os.path.dirname(os.path.abspath(__file__))
SHOTS = {'ativa': ['1-events', '2-home', '3-busroute'], 'papagaio': ['1-dictionary', '2-coach', '3-verbs'],
         'bulldozer': ['1-polls', '2-home', '3-stats'], 'alfacat': ['1-markets', '2-ask', '3-ticker']}
PW = 440

def phone(im, pw):
    im = im.convert('RGB'); ph = round(pw * im.height / im.width); im = im.resize((pw, ph), Image.LANCZOS)
    bz = round(pw * 0.03); r = round(pw * 0.13)
    m = Image.new('L', (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, pw - 1, ph - 1), r, fill=255)
    W, Hh = pw + 2 * bz, ph + 2 * bz
    o = Image.new('RGBA', (W, Hh), (0, 0, 0, 0))
    ImageDraw.Draw(o).rounded_rectangle((0, 0, W - 1, Hh - 1), r + bz, fill=(17, 20, 22, 255))
    o.paste(im, (bz, bz), m)
    return o

def shadow(c, blur=20, alpha=95):
    s = Image.new('RGBA', (c.width + 88, c.height + 88), (0, 0, 0, 0))
    s.paste((0, 0, 0, alpha), (44, 44), c.split()[3])
    return s.filter(ImageFilter.GaussianBlur(blur))

os.makedirs(os.path.join(H, 'fans'), exist_ok=True)
for app, names in SHOTS.items():
    frames = [Image.open(os.path.join(H, 'shots', f'{app}-{n}.png')) for n in names]
    if app == 'ativa': frames = [f.crop((81, 235, 562, 1277)) for f in frames]
    cards = [phone(f, int(PW * (1.16 if i == 1 else 1.0))) for i, f in enumerate(frames)]
    specs = [(17, -int(PW * 0.98), int(PW * 0.20)), (0, 0, -int(PW * 0.10)), (-17, int(PW * 0.98), int(PW * 0.20))]
    W, Hh = int(PW * 4.4), int(PW * 3.3); cx, cy = W // 2, Hh // 2
    canvas = Image.new('RGBA', (W, Hh), (0, 0, 0, 0))
    for i in (0, 2, 1):
        ang, dx, dy = specs[i]
        c = cards[i].rotate(ang, expand=True, resample=Image.BICUBIC)
        x = cx + dx - c.width // 2; y = cy + dy - c.height // 2
        canvas.alpha_composite(shadow(c), (x - 44, y - 44 + 14)); canvas.alpha_composite(c, (x, y))
    canvas = canvas.crop(canvas.getbbox()); canvas.save(os.path.join(H, 'fans', app + '.png'))
    print(app, canvas.size)
