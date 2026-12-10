"""Bluesky charts for Azenha.AI / BullDozer. Data: src/data in the repo."""
import json, math, sys
from collections import defaultdict
from PIL import Image, ImageDraw, ImageFont

REPO = '/home/user/bulldozer'
OUT = REPO + '/docs/bluesky'
W, H = 1600, 1000          # 2x of an 800x500 layout
S = 2                      # scale
BG = '#F7F4EC'             # cream surface
INK = '#16382A'            # brand dark green, text
INK2 = '#5B6B62'           # secondary text
GRID = '#E3DED0'
CTX = '#A7B2AA'            # context marks (labelled → relief rule satisfied)
HI = '#B4532A'             # one highlight
GOLD = '#C9A227'
FD = '/usr/share/fonts/opentype/inter/'

def font(w, size):
    return ImageFont.truetype(FD + {'b': 'Inter-Bold.otf', 's': 'Inter-SemiBold.otf', 'r': 'Inter-Regular.otf', 'm': 'Inter-Medium.otf'}[w], size * S)

def load(path):
    return json.load(open(f'{REPO}/src/data/{path}.json'))

def canvas(title, sub, source):
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 6 * S], fill=GOLD)
    d.text((40 * S, 28 * S), title, font=font('b', 26), fill=INK)
    d.text((40 * S, 66 * S), sub, font=font('r', 15), fill=INK2)
    # footer
    d.line([(40 * S, H - 44 * S), (W - 40 * S, H - 44 * S)], fill=GRID, width=S)
    d.text((40 * S, H - 32 * S), 'Source: ' + source, font=font('r', 12), fill=INK2)
    brand = 'azenha.ai/bulldozer'
    bw = d.textlength(brand, font=font('s', 12))
    # wheel mark
    cx, cy, r = W - 40 * S - bw - 16 * S, H - 24 * S, 8 * S
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=2 * S // 1)
    for a in (90, 30, 150):
        t = math.radians(a)
        d.line([(cx + r * math.cos(t), cy - r * math.sin(t)), (cx - r * math.cos(t), cy + r * math.sin(t))], fill=INK, width=S)
    d.ellipse([cx - 2 * S, cy - 2 * S, cx + 2 * S, cy + 2 * S], fill=GOLD)
    d.text((W - 40 * S - bw, H - 32 * S), brand, font=font('s', 12), fill=INK)
    return im, d

def rbar(d, x0, y0, x1, y1, fill):
    """Horizontal bar: square at baseline (x0), 4px rounded data-end."""
    rr = min(4 * S, (y1 - y0) // 2)
    if x1 - x0 <= rr * 2:
        d.rectangle([x0, y0, x1, y1], fill=fill); return
    d.rounded_rectangle([x0, y0, x1, y1], radius=rr, fill=fill)
    d.rectangle([x0, y0, x0 + rr, y1], fill=fill)

def ranked_bars(fname, title, sub, source, rows, hi, vmax, note=None, gap_after=None):
    im, d = canvas(title, sub, source)
    top, bottom = 110 * S, H - 64 * S
    n = len(rows) + (1 if gap_after is not None else 0)
    step = (bottom - top) / n
    bh = step - 2 * S - 6 * S
    lx, x0, x1 = 40 * S, 250 * S, W - 110 * S
    # grid
    for v in range(0, vmax + 1, 20):
        gx = x0 + (x1 - x0) * v / vmax
        d.line([(gx, top - 6 * S), (gx, bottom)], fill=GRID, width=S)
        d.text((gx, bottom + 2 * S), str(v), font=font('r', 11), fill=INK2, anchor='ma')
    i = 0
    for k, (name, val, rank) in enumerate(rows):
        if gap_after is not None and k == gap_after:
            y = top + i * step + step / 2
            [d.ellipse([x0 - 60 * S + j * 12 * S, y - 2 * S, x0 - 56 * S + j * 12 * S, y + 2 * S], fill=INK2) for j in range(3)]
            i += 1
        y = top + i * step + 4 * S
        col = HI if name in hi else CTX
        w = font('b' if name in hi else 'm', 15)
        d.text((x0 - 12 * S, y + bh / 2), f'{rank}. {name}', font=w, fill=INK, anchor='rm')
        rbar(d, x0, y, x0 + (x1 - x0) * val / vmax, y + bh, col)
        d.text((x0 + (x1 - x0) * val / vmax + 8 * S, y + bh / 2), str(val), font=w, fill=INK, anchor='lm')
        i += 1
    if note:
        d.text((x1, top - 26 * S), note, font=font('r', 12), fill=INK2, anchor='ra')
    im.save(f'{OUT}/{fname}', optimize=True)

def ranking(path):
    rows = load(path)['data']
    s = sorted(rows, key=lambda r: -r['value'])
    return [(r['entity'], r['value'], i + 1) for i, r in enumerate(s)], len(s)

def labels_scatter(d, pts, sx, sy, labels, hi):
    """Plot context dots, then highlighted dots with a surface ring + labels."""
    R = 6 * S
    for name, x, y in pts:
        if name not in labels:
            X, Y = sx(x), sy(y)
            d.ellipse([X - R, Y - R, X + R, Y + R], fill=CTX, outline=BG, width=2 * S)
    for name, x, y in pts:
        if name in labels:
            X, Y = sx(x), sy(y)
            col = HI if name in hi else INK
            d.ellipse([X - R - S, Y - R - S, X + R + S, Y + R + S], fill=col, outline=BG, width=2 * S)
            dx, dy, anc = labels[name]
            d.text((X + dx * S, Y + dy * S), name, font=font('s' if name not in hi else 'b', 14), fill=INK, anchor=anc)

def axes(d, box, xr, yr, xt, yt, xlab, ylab, fmt=str):
    x0, y0, x1, y1 = box
    sx = lambda v: x0 + (x1 - x0) * (v - xr[0]) / (xr[1] - xr[0])
    sy = lambda v: y1 - (y1 - y0) * (v - yr[0]) / (yr[1] - yr[0])
    for v in xt:
        d.line([(sx(v), y0), (sx(v), y1)], fill=GRID, width=S)
        d.text((sx(v), y1 + 6 * S), fmt(v), font=font('r', 11), fill=INK2, anchor='ma')
    for v in yt:
        d.line([(x0, sy(v)), (x1, sy(v))], fill=GRID, width=S)
        d.text((x0 - 8 * S, sy(v)), fmt(v), font=font('r', 11), fill=INK2, anchor='rm')
    d.text(((x0 + x1) / 2, y1 + 24 * S), xlab, font=font('m', 13), fill=INK, anchor='ma')
    # y label horizontal, top-left of the plot (no rotated text)
    d.text((x0, y0 - 22 * S), ylab, font=font('m', 13), fill=INK, anchor='la')
    return sx, sy

# ---------------------------------------------------------------- 1. UAI
rk, n = ranking('surveys/hofstede-uncertainty-avoidance')
rows = rk[:10] + rk[-3:]
ranked_bars('p3-uncertainty-avoidance.png',
            'Portugal is the 2nd most uncertainty-averse culture',
            f'Hofstede uncertainty-avoidance index, {n} countries. Higher = stronger need for rules and predictability.',
            'Hofstede cultural dimensions (geerthofstede.com), 2010 edition',
            rows, {'Portugal'}, 120, gap_after=10)

# ---------------------------------------------------------------- 4. MAS
rk, n = ranking('surveys/hofstede-masculinity')
pt = [r for r in rk if r[0] == 'Portugal']
rows = rk[:6] + pt + rk[-5:]
ranked_bars('p4-masculinity.png',
            'On Hofstede’s “masculinity” scale, Sweden scores 5. Slovakia: 110',
            f'Hofstede masculinity index, {n} countries. High = competition, achievement; low = care, consensus.',
            'Hofstede cultural dimensions (geerthofstede.com), 2010 edition',
            rows, {'Sweden', 'Slovakia'}, 120, gap_after=6)

# ---------------------------------------------------------------- 2. Cultural map
sec = {r['iso']: r for r in load('surveys/wvs-secular')['data']}
emo = load('surveys/wvs-emancipative')['data']
pts = [(r['entity'], r['value'], sec[r['iso']]['value']) for r in emo if r.get('iso') in sec]
im, d = canvas('The world’s values on one map',
               f'Inglehart–Welzel cultural map, {len(pts)} countries. Each dot is a country’s average across WVS respondents.',
               'World Values Survey, Wave 7 (2017–2022); Welzel’s indices')
sx, sy = axes(d, (110 * S, 140 * S, W - 60 * S, H - 110 * S), (0.2, 0.7), (0.15, 0.6),
              [0.2, 0.3, 0.4, 0.5, 0.6, 0.7], [0.2, 0.3, 0.4, 0.5, 0.6],
              'Survival values  →  Self-expression values', '↑ Secular-rational values (down = traditional)',
              fmt=lambda v: f'{v:.1f}')
lab = {'Germany': (0, -12, 'md'), 'Egypt': (0, -12, 'md'), 'Czech Republic': (12, 0, 'lm'),
       'South Korea': (-12, 0, 'rm'), 'USA': (12, 0, 'lm'), 'Japan': (12, 4, 'lm'),
       'Russia': (12, 0, 'lm'), 'Brazil': (12, 0, 'lm'), 'Nigeria': (-12, 0, 'rm'),
       'China': (-12, 0, 'rm'), 'Iran': (12, 0, 'lm'), 'India': (12, 0, 'lm')}
names = {p[0] for p in pts}
lab = {k: v for k, v in lab.items() if k in names}
missing = [k for k in ['USA', 'Russia', 'Japan', 'China'] if k not in names]
print('cultural map: missing labels', missing, file=sys.stderr)
labels_scatter(d, pts, sx, sy, lab, {'Germany', 'Egypt'})
im.save(f'{OUT}/p1-cultural-map.png', optimize=True)

# ---------------------------------------------------------------- 3. PDI x IDV
pdi = {r['iso']: r for r in load('surveys/hofstede-power-distance')['data']}
idv = load('surveys/hofstede-individualism')['data']
pts = [(r['entity'], pdi[r['iso']]['value'], r['value']) for r in idv if r['iso'] in pdi]
xs = [p[1] for p in pts]; ys = [p[2] for p in pts]; k = len(pts)
mx, my = sum(xs) / k, sum(ys) / k
rr = sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / math.sqrt(sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys))
im, d = canvas('Where power is distant, people think “we”, not “I”',
               f'Hofstede power distance vs individualism, {k} countries. Correlation r = {rr:.2f}.',
               'Hofstede cultural dimensions (geerthofstede.com), 2010 edition')
sx, sy = axes(d, (110 * S, 140 * S, W - 60 * S, H - 110 * S), (0, 110), (0, 100),
              range(0, 111, 20), range(0, 101, 20),
              'Power distance  →  (acceptance of unequal power)', '↑ Individualism')
lab = {'United States': (12, 0, 'lm'), 'Austria': (0, -12, 'md'), 'Denmark': (12, 0, 'lm'),
       'Guatemala': (-12, 0, 'rm'), 'Malaysia': (-12, 0, 'rm'), 'Portugal': (12, 0, 'lm'),
       'Slovakia': (-12, 0, 'rm'), 'Israel': (12, 6, 'lt'), 'China': (12, 0, 'lm'), 'Japan': (12, 0, 'lm')}
labels_scatter(d, pts, sx, sy, {a: b for a, b in lab.items() if a in {p[0] for p in pts}}, {'Portugal'})
im.save(f'{OUT}/p2-power-distance-individualism.png', optimize=True)

# ---------------------------------------------------------------- WHR
whr = load('surveys/whr-happiness')['data']
by = defaultdict(list)
for r in whr: by[r['period']].append(r)
per = sorted(by)
ed = lambda p: str(int(p) + 1)  # period = last survey year; edition = +1

# 5. Finland vs runner-up
fin, run = [], []
for p in per:
    s = sorted(by[p], key=lambda r: -r['value'])
    assert s[0]['entity'] == 'Finland'
    fin.append(s[0]['value']); run.append((s[1]['entity'], s[1]['value']))
im, d = canvas(f'Finland: #1 in all {len(per)} editions in our data',
               'World Happiness Report, life evaluation (0–10). Finland vs whoever came 2nd that year.',
               f'World Happiness Report {ed(per[0])}–{ed(per[-1])} editions (Gallup World Poll, 3-yr averages)')
sx, sy = axes(d, (110 * S, 150 * S, W - 200 * S, H - 110 * S), (0, len(per) - 1), (7.4, 7.9),
              [], [7.4, 7.5, 7.6, 7.7, 7.8, 7.9], 'World Happiness Report edition', '↑ Life evaluation, 0–10',
              fmt=lambda v: f'{v:.1f}')
for i, p in enumerate(per):
    d.text((sx(i), H - 104 * S), ed(p), font=font('r', 11), fill=INK2, anchor='ma')
def line(vals, col, lbl):
    P = [(sx(i), sy(v)) for i, v in enumerate(vals)]
    d.line(P, fill=col, width=2 * S, joint='curve')
    for X, Y in P:
        d.ellipse([X - 5 * S, Y - 5 * S, X + 5 * S, Y + 5 * S], fill=col, outline=BG, width=2 * S)
    d.text((P[-1][0] + 14 * S, P[-1][1]), lbl, font=font('s', 14), fill=INK, anchor='lm')
line(fin, HI, 'Finland')
line([v for _, v in run], CTX, '2nd place')
for i, (nm, v) in enumerate(run):
    d.text((sx(i), sy(v) + 12 * S), nm, font=font('r', 11), fill=INK2, anchor='ma')
im.save(f'{OUT}/p5-finland-happiness.png', optimize=True)

# 6. Portugal: score vs rank, two panels (no dual axis)
sc, rk_, nn = [], [], []
for p in per:
    s = sorted(by[p], key=lambda r: -r['value'])
    i = [j for j, r in enumerate(s) if r['entity'] == 'Portugal'][0]
    sc.append(s[i]['value']); rk_.append(i + 1); nn.append(len(s))
im, d = canvas(f'Portugal’s happiness held flat. Its rank fell {rk_[-1]-min(rk_)} places',
               'World Happiness Report. Left: Portugal’s own score. Right: its rank among all countries ranked.',
               f'World Happiness Report {ed(per[0])}–{ed(per[-1])} editions (Gallup World Poll, 3-yr averages)')
mid = W // 2
for (box, vals, yr, yt, ylab, fmt, inv, lf) in [
        ((110 * S, 150 * S, mid - 60 * S, H - 110 * S), sc, (5.5, 6.2), [5.5, 5.7, 5.9, 6.1], '↑ Score, 0–10', lambda v: f'{v:.1f}', False, lambda v, j: f'{v:.2f}'),
        ((mid + 90 * S, 150 * S, W - 60 * S, H - 110 * S), rk_, (75, 50), [75, 70, 65, 60, 55, 50], '↑ Rank (higher on chart = better)', lambda v: f'#{v}', True, lambda v, j: f'#{v} of {nn[j]}')]:
    sx, sy = axes(d, box, (0, len(per) - 1), yr, [], yt, '', ylab, fmt=fmt)
    for i, p in enumerate(per):
        if i % 2 == 0 or i == len(per) - 1:
            d.text((sx(i), H - 104 * S), ed(p), font=font('r', 11), fill=INK2, anchor='ma')
    P = [(sx(i), sy(v)) for i, v in enumerate(vals)]
    d.line(P, fill=HI, width=2 * S, joint='curve')
    for X, Y in P:
        d.ellipse([X - 5 * S, Y - 5 * S, X + 5 * S, Y + 5 * S], fill=HI, outline=BG, width=2 * S)
    best = vals.index(min(vals)) if inv else None
    marks = [0, len(vals) - 1] + ([best] if inv else [])
    for j in marks:
        anc = 'la' if j == 0 else ('ra' if j == len(vals) - 1 else 'md')
        dy = 14 * S if j != best else -12 * S
        d.text((P[j][0] + (10 * S if j == 0 else 0), P[j][1] + dy), lf(vals[j], j), font=font('b', 14), fill=INK, anchor=anc)
im.save(f'{OUT}/p6-portugal-happiness.png', optimize=True)
print('scores', sc, 'ranks', rk_, 'n', nn)

# ---------------------------------------------------------------- brand strip
# Company name, app, store badges and QR under every chart (profile/strip-1600.png,
# built by profile/make_brand.cjs).
import glob, os
strip = Image.open(f'{OUT}/profile/strip-1600.png').convert('RGB')
for f in sorted(glob.glob(f'{OUT}/p[1-6]-*.png')):
    c = Image.open(f).convert('RGB')
    out = Image.new('RGB', (W, c.height + strip.height), BG)
    out.paste(c, (0, 0)); out.paste(strip, (0, c.height))
    out.save(f, optimize=True)
