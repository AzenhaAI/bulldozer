"""Pre-delivery check: run it on every file before it goes to the owner.
  python3 check.py FILE... [--app ativa] [--platform instagram] [--unbranded] [--json]
  python3 check.py --code DIR           # scan code for tokens and absolute session paths

Images (.png .jpg .jpeg .webp):
  band QR decodes and equals https://azenha.ai/qr/<app>?s=<platform>; file size within the platform limit;
  alt text present (FILE.alt.txt next to it, or a section in a texts file passed alongside).
Videos (.mp4 .mov):
  last frame is the official end card of <app> (QR decodes + matches kit/endcards); size within limit; has audio.
Texts (.md .txt; one post per '## ' or '### ' section):
  no "Funchal"; "BullDozer Stats" spelled exactly; "Azenha.AI" at most once per post (URLs ignored);
  AlfaCat: no ETF / crypto / FX; no tokens.
--partner: partner video (kit/partner.py): the end card is the partner's, with a small series footer; only its QR is checked.
--unbranded: owner-approved post without band / end card: the band and end-card checks are skipped (reported as SKIP).
Exit code 1 if any FAIL. Limits are in LIMITS below: check them against the platforms' current rules now and then."""
import os, re, sys, json, argparse, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import kit

# MB. Video: the project's own ceiling for short videos (spec: "compressed to <=14 MB"); images: platform upload limits.
LIMITS = {
    'image': {'x': 5, 'linkedin': 5, 'instagram': 8, 'facebook': 8, 'threads': 8, 'pinterest': 20, 'youtube': 2, 'telegram': 10, 'default': 5},
    'video': {'default': 14},
}
IMG = ('.png', '.jpg', '.jpeg', '.webp'); VID = ('.mp4', '.mov', '.m4v'); TXT = ('.md', '.txt')
TOKEN = re.compile(r'(EAA[A-Za-z0-9]{30,}|IGQV[A-Za-z0-9_-]{30,}|sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{30,}|xox[abp]-[A-Za-z0-9-]{20,}|AKIA[0-9A-Z]{16})')
URL = re.compile(r'(https?://\S+|\b[a-z0-9.-]+\.(?:ai|pt|com|me)/\S*)', re.I)
ABS_PATH = re.compile('/tmp/' + 'claude-0/|/home/' + 'user/')
ALFACAT_BAN = re.compile(r'\b(ETFs?|crypto\w*|bitcoin|forex|FX)\b', re.I)

class Report:
    def __init__(s): s.rows = []
    def add(s, f, level, check, msg): s.rows.append(dict(file=f, level=level, check=check, msg=msg))
    def ok(s, f, c, m=''): s.add(f, 'PASS', c, m)
    def warn(s, f, c, m): s.add(f, 'WARN', c, m)
    def fail(s, f, c, m): s.add(f, 'FAIL', c, m)
    def skip(s, f, c, m): s.add(f, 'SKIP', c, m)
    @property
    def failed(s): return any(r['level'] == 'FAIL' for r in s.rows)

def mb(p): return os.path.getsize(p) / 1e6

def expect_qr(app, platform):
    return f'https://azenha.ai/qr/{app}' + (f'?s={platform}' if platform else '')

def check_size(r, f, kind, platform):
    lim = LIMITS[kind].get(platform or 'default', LIMITS[kind]['default'])
    (r.ok if mb(f) <= lim else r.fail)(f, 'size', f'{mb(f):.1f} MB (limit {lim} MB{" for " + platform if platform else ""})')

def check_image(r, f, a):
    check_size(r, f, 'image', a.platform)
    if a.unbranded: r.skip(f, 'band', 'unbranded post (owner decision)')
    else:
        q = kit.qr_check(f)
        if not q: r.fail(f, 'band', 'no readable QR: the image must end with the app band')
        elif not q.startswith('https://azenha.ai/qr/'): r.fail(f, 'band', f'QR goes to {q}')
        elif a.app and a.platform and q != expect_qr(a.app, a.platform): r.fail(f, 'band', f'QR {q} != {expect_qr(a.app, a.platform)}')
        elif '?s=' not in q: r.fail(f, 'band', f'QR {q} has no ?s=<platform>')
        else: r.ok(f, 'band', q)
    alt = os.path.splitext(f)[0] + '.alt.txt'
    txt = open(alt).read().strip() if os.path.exists(alt) else ''
    if not txt and a.texts_alt.get(os.path.basename(f)): txt = a.texts_alt[os.path.basename(f)]
    if not txt: r.fail(f, 'alt text', f'missing: add {os.path.basename(alt)} or an "Alt text" section naming the file')
    elif len(txt) > 1000: r.fail(f, 'alt text', f'{len(txt)} chars (X allows 1000)')
    else: r.ok(f, 'alt text', f'{len(txt)} chars')

def endcard_match(frame, app):
    import cv2, numpy as np
    im = cv2.imread(frame, cv2.IMREAD_GRAYSCALE)
    best = 1e9
    for o in ('9x16', '16x9'):
        p = os.path.join(kit.KIT, 'endcards', f'{app}-endcard-{o}.png')
        if not os.path.exists(p): continue
        ref = cv2.imread(p, cv2.IMREAD_GRAYSCALE)
        if (ref.shape[0] > ref.shape[1]) != (im.shape[0] > im.shape[1]): continue
        a_, b_ = cv2.resize(im, (270, 480) if o == '9x16' else (480, 270)), cv2.resize(ref, (270, 480) if o == '9x16' else (480, 270))
        best = min(best, float(np.abs(a_.astype(int) - b_.astype(int)).mean()))
    return best

def check_video(r, f, a):
    check_size(r, f, 'video', a.platform)
    pr = kit.probe(f)
    if not any(s['codec_type'] == 'audio' for s in pr.get('streams', [])): r.warn(f, 'audio', 'no audio track')
    else:
        out = subprocess.run(['ffmpeg', '-i', f, '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr
        m = re.search(r'max_volume: (-?[\d.]+) dB', out)
        if m and float(m.group(1)) < -60: r.warn(f, 'audio', 'silent: add music in the app or with kit/music.py')
        else: r.ok(f, 'audio', f'max {m.group(1) if m else "?"} dB')
    if a.unbranded: r.skip(f, 'end card', 'unbranded post (owner decision)'); return
    fr = f + '.check.png'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-0.4', '-i', f, '-frames:v', '1', fr], check=True)
    q = kit.qr_check(fr)
    app = a.app or (re.match(r'https://azenha\.ai/qr/(\w+)', q).group(1) if q.startswith('https://azenha.ai/qr/') else None)
    if not q: r.fail(f, 'end card', 'last frame has no readable QR')
    elif app and not q.startswith(expect_qr(app, None)): r.fail(f, 'end card', f'QR {q} is not {app}')
    elif a.partner:
        if '?s=' not in q: r.fail(f, 'end card', f'partner card, series footer QR {q} has no ?s=<platform>')
        elif a.platform and app and q != expect_qr(app, a.platform): r.fail(f, 'end card', f'partner card QR {q}, expected {expect_qr(app, a.platform)}')
        else: r.ok(f, 'end card', f'partner card, series footer QR {q}')
    else:
        d = endcard_match(fr, app) if app else 1e9
        (r.ok if d < 12 else r.fail)(f, 'end card', f'{q}; differs from official {app} card by {d:.1f}/255')
    os.remove(fr)

def sections(text):
    parts = re.split(r'^#{2,3}\s+', text, flags=re.M)
    head = parts[0]; out = []
    for p in parts[1:]:
        title, _, body = p.partition('\n'); out.append((title.strip(), body))
    return head, out

def check_text(r, f, a):
    t = open(f, encoding='utf-8').read()
    for m in TOKEN.finditer(t): r.fail(f, 'token', f'looks like a secret: {m.group(0)[:6]}…')
    head, secs = sections(t)
    if not secs: secs = [('(whole file)', t)]
    n_bad = 0
    for title, body in secs:
        where = f'{os.path.basename(f)} § {title}'
        if re.search(r'\bfunchal\b', body, re.I): r.fail(f, 'Funchal', f'{where}: mentions Funchal'); n_bad += 1
        for m in re.finditer(r'bull\s*-?\s*dozer\s*stats?', body, re.I):
            if m.group(0) != 'BullDozer Stats': r.fail(f, 'BullDozer Stats', f'{where}: "{m.group(0)}"'); n_bad += 1
        studio = len(re.findall(r'azenha\.ai', URL.sub(' ', body), re.I))
        is_alt = 'alt text' in title.lower()
        if studio > 1: r.fail(f, 'studio once', f'{where}: "Azenha.AI" {studio}×'); n_bad += 1
        elif studio == 1 and not is_alt and not re.search(r'by Azenha\.AI', URL.sub(' ', body)): r.warn(f, 'studio once', f'{where}: write it as "by Azenha.AI"')
        if (a.app == 'alfacat' or re.search(r'alfacat', title + body, re.I)) and ALFACAT_BAN.search(body):
            r.fail(f, 'AlfaCat scope', f'{where}: "{ALFACAT_BAN.search(body).group(0)}" (stocks and portfolio only)'); n_bad += 1
    if not n_bad: r.ok(f, 'text rules', f'{len(secs)} sections')

def alt_from_texts(files):
    """Map image file name -> alt text from '## ... Alt text ...' sections that name the image in the file list above them."""
    m = {}
    for f in files:
        if not f.endswith(TXT): continue
        t = open(f, encoding='utf-8').read(); _, secs = sections(t)
        names = re.findall(r'[\w.-]+\.(?:png|jpe?g|webp)', t)
        for title, body in secs:
            if 'alt text' in title.lower():
                block = t[:t.find(body)]; prev = re.findall(r'[\w.-]+\.(?:png|jpe?g|webp)', block)
                for n in (prev[-2:] if prev else names): m.setdefault(n, body.strip())
    return m

def check_code(r, d):
    for dp, _, fs in os.walk(d):
        for fn in fs:
            if not fn.endswith(('.py', '.sh', '.js', '.json', '.md', '.txt')): continue
            p = os.path.join(dp, fn); t = open(p, encoding='utf-8', errors='ignore').read()
            for m in TOKEN.finditer(t): r.fail(p, 'token', f'looks like a secret: {m.group(0)[:6]}…')
            if ABS_PATH.search(t): r.fail(p, 'abs path', 'absolute session path: use SMM_ROOT')
    if not r.failed: r.ok(d, 'code', 'no tokens, no absolute session paths')

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('files', nargs='*'); ap.add_argument('--app', choices=list(kit.APPS)); ap.add_argument('--platform')
    ap.add_argument('--unbranded', action='store_true'); ap.add_argument('--partner', action='store_true'); ap.add_argument('--json', action='store_true'); ap.add_argument('--code')
    a = ap.parse_args(argv); r = Report()
    if a.code: check_code(r, a.code)
    a.texts_alt = alt_from_texts(a.files)
    for f in a.files:
        if not os.path.exists(f): r.fail(f, 'exists', 'file not found'); continue
        ext = os.path.splitext(f)[1].lower()
        if f.endswith('.alt.txt'): continue
        (check_image if ext in IMG else check_video if ext in VID else check_text if ext in TXT else
         (lambda r, f, a: r.warn(f, 'type', 'not checked')))(r, f, a)
    if a.json: print(json.dumps(r.rows, ensure_ascii=False, indent=1))
    else:
        for x in r.rows: print(f"{x['level']:4}  {os.path.basename(x['file']):38} {x['check']:15} {x['msg']}")
        print('RESULT:', 'FAIL' if r.failed else 'OK')
    return 1 if r.failed else 0

if __name__ == '__main__': sys.exit(main())
