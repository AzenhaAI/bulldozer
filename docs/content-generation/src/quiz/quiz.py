"""One quiz-video template: question, options, countdown, answer, official end card.
Usage:  SMM_ROOT=... python3 quiz.py quizzes/<name>.json [--out DIR]
JSON fields (paths are relative to $SMM_ROOT):
  app        ativa | papagaio | bulldozer | alfacat (colours + end card)
  out        output file name (written to $SMM_ROOT/<out_dir>, default program/m/d)
  bg         background photo (.jpg/.png); shown full-bleed, darkened under the text
  focus      optional [x, y] 0..1: crop centre of bg (default [0.5, 0.4])
  kicker     small line above the question
  question   list of lines
  options    2-4 strings
  answer     index of the right option
  reveal     list of lines shown with the answer
  source     small source line at the bottom (required: no unsourced facts)
  music      optional 'happy' | 'calm': original background track (kit/music.py); music_seed varies the melody
  timing     optional {"intro":1.2,"step":0.5,"think":3,"reveal":3.5}
Writes <out>, <out>.end.png (last frame) and <out>-cover.png (question frame)."""
import os, sys, json, subprocess, argparse
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../kit')); import kit

W, H, FPS = 1080, 1920, 30
F = lambda w, s: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf', int(s))
LET = 'ABCD'

def hexrgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def background(path, focus=(0.5, 0.4)):
    im = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    im = ImageOps.fit(im, (W, H), Image.LANCZOS, centering=tuple(focus))
    # darken top (question) and bottom (options) so text stays readable
    g = Image.new('L', (1, H))
    for y in range(H):
        t = y / H
        top = 0.80 - 0.55 * min(1, max(0, (t - 0.20) / 0.18))      # 0.80 at the question, fades to 0.25 by 38 %
        bot = min(0.90, max(0, (t - 0.45) * 2.0))                    # builds up under the options
        g.putpixel((0, y), int(255 * max(top, 0.25 + bot * 0.72)))
    shade = Image.new('RGB', (W, H), (0, 0, 0))
    return Image.composite(shade, im, g.resize((W, H)))

def render(q, bg, t, T):
    name, bgc, fg, ac, sub = kit.APPS[q['app']]
    fg, ac, sub, bgc = map(hexrgb, (fg, ac, sub, bgc))
    im = bg.copy(); d = ImageDraw.Draw(im)
    d.text((70, 120), q['kicker'], font=F('Bold', 36), fill=ac)
    for i, l in enumerate(q['question']):
        d.text((70, 175 + i * 96), l, font=F('ExtraBold', 84), fill=fg)
    n = len(q['options']); oh = 128; gap = 26; y0 = H - 140 - n * (oh + gap) - (190 if t >= T['rv'] else 0)
    for i, o in enumerate(q['options']):
        ts = T['intro'] + i * T['step']
        if t < ts: continue
        a = min(1, (t - ts) / 0.25); y = y0 + i * (oh + gap) + int((1 - a) * 40)
        right = i == q['answer']; shown = t >= T['rv']
        fill = (46, 160, 90) if (shown and right) else (40, 40, 40) if shown else bgc
        txt = fg if not shown or right else (150, 150, 150)
        d.rounded_rectangle((60, y, W - 60, y + oh), 34, fill=fill, outline=ac if not shown else None, width=3)
        d.text((110, y + oh / 2), LET[i], font=F('ExtraBold', 50), fill=ac if not shown else txt, anchor='lm')
        size = 46
        while d.textlength(o, font=F('Bold', size)) > W - 300 and size > 28: size -= 2
        d.text((180, y + oh / 2), o, font=F('Bold', size), fill=txt, anchor='lm')
        if shown and right: d.text((W - 110, y + oh / 2), '✓', font=F('ExtraBold', 60), fill=fg, anchor='mm')
    if T['th'] <= t < T['rv']:
        left = T['rv'] - t; c = int(left) + 1
        cx, cy, r = W / 2, y0 - 120, 70
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=bgc)
        d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * (left / T['think']), fill=ac, width=12)
        d.text((cx, cy), str(min(c, int(T['think']))), font=F('ExtraBold', 70), fill=fg, anchor='mm')
    if t >= T['rv']:
        yb = y0 + n * (oh + gap) + 10
        for i, l in enumerate(q['reveal']):
            d.text((W / 2, yb + 40 + i * 58), l, font=F('SemiBold', 42), fill=fg, anchor='mm')
    d.text((70, H - 70), q['source'], font=F('Regular', 26), fill=sub, anchor='lm')
    return im

def build(path, out_dir=None):
    q = json.load(open(path))
    assert q.get('source'), 'source line is required'
    for s in q['question'] + q['options'] + q['reveal'] + [q['kicker'], q['source']]:
        assert all(ord(c) < 0x2600 for c in s), f'Inter has no emoji: {s!r}'
    assert 2 <= len(q['options']) <= 4 and 0 <= q['answer'] < len(q['options'])
    tm = {'intro': 1.2, 'step': 0.5, 'think': 3, 'reveal': 3.5, **q.get('timing', {})}
    T = dict(tm); T['th'] = tm['intro'] + len(q['options']) * tm['step'] + 0.3; T['rv'] = T['th'] + tm['think']
    total = T['rv'] + tm['reveal']
    od = kit.root(out_dir or q.get('out_dir', 'program/m/d')); os.makedirs(od, exist_ok=True)
    out = os.path.join(od, q['out']); raw = out + '.raw.mp4'
    bg = background(kit.root(q['bg']), q.get('focus', (0.5, 0.4)))
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', raw], stdin=subprocess.PIPE)
    for f in range(int(total * FPS)): p.stdin.write(render(q, bg, f / FPS, T).tobytes())
    p.stdin.close(); p.wait()
    render(q, bg, T['th'] + 0.01, T).save(out.rsplit('.', 1)[0] + '-cover.png')
    r = kit.add_endcard_video(raw, out, q['app'], '9x16', 3); os.remove(raw)
    if q.get('music'):  # original synthesised track (kit/music.py), no third-party rights
        import music; tmp = out + '.nomusic.mp4'; os.replace(out, tmp)
        music.add_music(tmp, out, style=q['music'], seed=q.get('music_seed', 1)); os.remove(tmp)
        for f in (out + '.music.wav',):
            if os.path.exists(f): os.remove(f)
    r['size_mb'] = round(os.path.getsize(out) / 1e6, 2)
    return r

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('json', nargs='+'); ap.add_argument('--out')
    a = ap.parse_args()
    for j in a.json: print(j, build(j, a.out))
