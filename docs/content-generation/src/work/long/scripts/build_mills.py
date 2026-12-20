"""Mills documentary: remove burned-in 'Funchal' (photo caption + 2 map labels), mute the two spoken
Funchal phrases, cut the old studio card at 166.5 s and append the Madeira Ativa 16:9 end card.
Per-frame correction is linear: F' = F + a(t) * (clean - original), with a(t) measured on the
original text itself in every frame (handles the scene cross-fades exactly)."""
import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys, subprocess, json, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,os.path.join(_HERE,'../../../kit')); import kit
W = SMM_ROOT+'/work/long'; V = SMM_ROOT+'/vod'
SRC = f'{W}/dl/video_madeira_docs/azenha_water_mills_of_madeira_1920x1080.mp4'
I = '/usr/share/fonts/opentype/inter/'
FPS = 30; WW, HH = 1920, 1080
T_END = 178.0          # intermediate length (old card starts 166.5 -> 11.5 s Ativa card)
CUT = 166.5

def grab(t):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', SRC, '-frames:v', '1',
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.uint8).reshape(HH, WW, 3).astype(np.float32)

# ---------- caption: "Torreão sugar factory, Funchal, ..." -> "..., Madeira, ..." ----------
CX0, CY0, CX1, CY1 = 57, 1012, 1110, 1056
fnt = ImageFont.truetype(I + 'Inter-Medium.otf', 28.0)
def alpha(txt):
    c = Image.new('L', (WW, HH), 0); ImageDraw.Draw(c).text((70, 1016), txt, font=fnt, fill=255)
    return np.array(c, np.float32)[CY0:CY1, CX0:CX1] / 255
A_OLD = alpha('Torreão sugar factory, Funchal, c. 1960 · ABM · Public domain')
A_NEW = alpha('Torreão sugar factory, Madeira, c. 1960 · ABM · Public domain')
A_ACK = alpha('Plate from A History of Madeira, R. Ackermann, 1821 · Public domain')   # previous scene's caption
f35 = grab(35.0)[CY0:CY1, CX0:CX1]
inside = np.zeros_like(A_OLD, bool); inside[4:40, 4:845] = True
a_ = A_OLD[inside]; PILL, COL = [], []
for ch in range(3):
    sol = np.linalg.lstsq(np.stack([1 - a_, a_], 1), f35[..., ch][inside], rcond=None)[0]; PILL.append(sol[0]); COL.append(sol[1])
PILL = np.array(PILL, np.float32); COL = np.array(COL, np.float32)
print('caption pill', PILL.round(1), 'text', COL.round(1))
D_CAP = (A_NEW - A_OLD)[..., None] * (COL - PILL)
ack_d = cv2.dilate((A_ACK > 0.02).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
CAP_CORE = (A_OLD > 0.9) & ~ack_d
CAP_RING = (A_OLD < 0.01) & ~ack_d & inside & (cv2.dilate((A_OLD > 0.02).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0)
CAP_CONTRAST = float((COL - PILL).mean())
print('caption core px', CAP_CORE.sum(), 'ring px', CAP_RING.sum())

# ---------- map label "Funchal" + its dot ----------
MX0, MY0, MX1, MY1 = 1030, 935, 1200, 1010
def map_patch(ts):
    M = np.median(np.stack([grab(t)[MY0:MY1, MX0:MX1] for t in ts]), 0)
    L = M.mean(2)
    coast = L >= 212
    tb = np.zeros_like(L, bool); tb[966 - MY0:990 - MY0, 1046 - MX0:1158 - MX0] = True   # text box
    yy, xx = np.mgrid[0:L.shape[0], 0:L.shape[1]]
    dot = (xx - (1171 - MX0)) ** 2 + (yy - (954 - MY0)) ** 2 <= 10 ** 2
    mask = (tb | dot) & ~coast & (L > 39.5)            # label over land (land ~36)
    for x in range(1046 - MX0, 1158 - MX0):            # label over sea (sea ~14), below the coastline
        col = np.where(coast[:, x])[0]
        if len(col):
            mask[:, x] |= (yy[:, x] > col.min()) & tb[:, x] & (L[:, x] > 22) & ~coast[:, x]
    core = mask & (L > 150)
    ring = (cv2.dilate(mask.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0) & ~mask & ~coast & (L > 30) & (L < 42)
    # decoded RGB carries 4:2:0 chroma smear 1-2 px around the glyphs: refill that ring too
    mask = cv2.dilate(mask.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & ~coast
    P = M.copy(); known = ~mask & ~coast; todo = mask.copy()
    for _ in range(200):          # 4-neighbour diffusion that never crosses the coastline
        if not todo.any(): break
        acc = np.zeros_like(P); cnt = np.zeros(L.shape, np.float32)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            kn = np.roll(known, (dy, dx), (0, 1)); pv = np.roll(P, (dy, dx), (0, 1))
            acc += pv * kn[..., None]; cnt += kn
        upd = todo & (cnt > 0)
        P[upd] = acc[upd] / cnt[upd][:, None]
        known |= upd; todo &= ~upd
    contrast = float(L[core].mean() - L[ring].mean())
    return M, P, core, ring, contrast, mask
MAPS = {'m1': map_patch([114, 118, 122, 126]), 'm2': map_patch([144, 148, 152, 155])}
for n, (M, P, core, ring, con, _m) in MAPS.items():
    print(n, 'core', core.sum(), 'ring', ring.sum(), 'contrast', round(con, 1))
    Image.fromarray(np.vstack([M, P]).clip(0, 255).astype(np.uint8)).resize((170 * 4, 150 * 4), Image.NEAREST).save(f'{W}/tmp/{n}_patch.png')

WINDOWS = [(int(26.0 * FPS), int(44.6 * FPS), 'cap'), (int(111.8 * FPS), int(130.0 * FPS), 'm1'), (int(141.4 * FPS), int(157.6 * FPS), 'm2')]

# ---------- audio ----------
subprocess.run(['python3', f'{_HERE}/audiofix.py', SRC, f'{W}/tmp/mills_a.wav',
                '--mute', '38.465:39.445:0.015', '--mute', '176.10:190:0.40', '--trunc', str(T_END)], check=True)

# ---------- frame pipeline ----------
nfr = int(round(T_END * FPS))
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', SRC, '-frames:v', str(nfr), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                       stdout=subprocess.PIPE, bufsize=10 ** 8)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{WW}x{HH}', '-r', str(FPS), '-i', '-',
                        '-i', f'{W}/tmp/mills_a.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'fast', '-crf', '12',
                        '-pix_fmt', 'yuv420p', '-c:a', 'flac', '-t', str(T_END), f'{W}/tmp/mills_src.mkv'], stdin=subprocess.PIPE)
fs = WW * HH * 3; log = {}
for i in range(nfr):
    buf = dec.stdout.read(fs)
    if len(buf) < fs: print('short read at', i); break
    hit = [w for w in WINDOWS if w[0] <= i <= w[1]]
    if hit:
        kind = hit[0][2]
        F = np.frombuffer(buf, np.uint8).reshape(HH, WW, 3).astype(np.float32)
        if kind == 'cap':
            R = F[CY0:CY1, CX0:CX1]; Lr = R.mean(2)
            av = (Lr[CAP_CORE].mean() - Lr[CAP_RING].mean()) / CAP_CONTRAST
        else:
            M, P, core, ring, con, MK = MAPS[kind]
            R = F[MY0:MY1, MX0:MX1]; Lr = R.mean(2)
            av = (Lr[core].mean() - Lr[ring].mean()) / con
        av = float(min(1.0, max(0.0, av)))
        if av > 0.97: av = 1.0
        log[i] = round(av, 3)
        if av > 0.01:
            if kind == 'cap': R += av * D_CAP
            elif av >= 1.0: R[MK] = P[MK]          # fully visible: clean patch, no per-frame edge noise
            else: R += av * (P - M)
            buf = F.clip(0, 255).round().astype(np.uint8).tobytes()
    enc.stdin.write(buf)
enc.stdin.close(); enc.wait(); dec.wait()
json.dump(log, open(f'{W}/tmp/mills_alpha_log.json', 'w'))
r = kit.add_endcard_video(f'{W}/tmp/mills_src.mkv', f'{V}/1218-yt-water-mills_1920x1080.mp4', 'ativa', '16x9', 10, CUT, keep_audio=True)
print(json.dumps(r))
