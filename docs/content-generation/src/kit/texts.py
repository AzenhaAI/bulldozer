"""Platform texts from one post spec, plus alt text.
  python3 texts.py posts/<name>.json [--out FILE.md]      -> Markdown with one '### <label>' per text, then kit/check.py on it
  from texts import build, render, utm

Post spec (JSON):
  app        ativa | papagaio | bulldozer | alfacat
  campaign   utm_campaign
  path       optional page under azenha.ai/<app>/ (default: app home)
  title      short title (Shorts / Pinterest title; also the default hook)
  hook       first line (optional; default title)
  body       list of short lines (facts must come from sources: put the source in "sources"); for quizzes, never the answer
  question   optional engagement line ("Comment your guess!")
  hashtags   list without '#'; the first `HASHTAGS[platform]` are used
  platforms  list of keys of PLATFORMS (default: all except snapchat)
  credit     optional, e.g. "Shelter: @cro_santacruz" (mentions of other accounts)
  sources    list of source strings (printed for the owner, not in posts)
  alt        {"file.png": "alt text"}  -> '### Alt text · file.png'
  files      list of file names for the item header
The studio is credited exactly once per post, as "<App name>, by Azenha.AI"."""
import os, re, sys, json, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import kit

# per platform: text limit (chars), whether links are clickable in the post, hashtags used, label(s)
PLATFORMS = {
    'tiktok':      dict(limit=2200, links=False, tags=4, label='TikTok'),
    'shorts':      dict(limit=5000, links=True,  tags=3, label='YouTube Shorts', title_limit=100),
    'instagram':   dict(limit=2200, links=False, tags=5, label='Instagram'),
    'facebook':    dict(limit=5000, links=True,  tags=2, label='Facebook'),
    'reels_ig':    dict(limit=2200, links=False, tags=5, label='Instagram Reels'),
    'reels_fb':    dict(limit=5000, links=True,  tags=2, label='Facebook Reels'),
    'x':           dict(limit=280,  links=True,  tags=2, label='X'),
    'threads':     dict(limit=500,  links=True,  tags=1, label='Threads'),
    'linkedin':    dict(limit=3000, links=True,  tags=3, label='LinkedIn'),
    'pinterest':   dict(limit=500,  links=True,  tags=0, label='Pinterest', title_limit=100),
    'snapchat':    dict(limit=250,  links=False, tags=0, label='Snapchat'),
}
UTM_SOURCE = {'shorts': 'youtube', 'reels_ig': 'instagram', 'reels_fb': 'facebook'}
ALT_LIMIT = 1000   # X; Pinterest alt is 500
URL_RE = re.compile(r'https?://\S+')

def utm(app, platform, campaign, path=''):
    src = UTM_SOURCE.get(platform, platform)
    return f'https://azenha.ai/{app}/{path}?utm_source={src}&utm_medium=social&utm_campaign={campaign}'

def xlen(t):
    """Length as X counts it: every URL is 23 characters."""
    return len(URL_RE.sub('x' * 23, t))

def _tags(p, k):
    n = PLATFORMS[k]['tags']; return ' '.join('#' + h for h in p.get('hashtags', [])[:n])

def _credit(p):
    return f"{kit.APPS[p['app']][0]}, by Azenha.AI"

def _cta(p, k):
    pl = PLATFORMS[k]
    if k == 'snapchat': return ''
    if pl['links']: return f"{_credit(p)}: {utm(p['app'], k, p['campaign'], p.get('path', ''))}"
    return f"{_credit(p)}: link in bio"

def build(p):
    """Returns [(label, text)] for every platform in the spec, then alt texts."""
    hook = p.get('hook') or p['title']; body = p.get('body', []); q = p.get('question') or None; cr = p.get('credit') or None
    out = []
    for k in p.get('platforms') or [k for k in PLATFORMS if k != 'snapchat']:
        pl = PLATFORMS[k]; tags = _tags(p, k); cta = _cta(p, k)
        if k == 'x':
            # one short post: hook + first body line + link; drop lines until it fits
            lines = [hook] + body[:1] + ([cr] if cr else []) + [cta]
            while xlen('\n\n'.join(lines + ([tags] if tags else []))) > pl['limit'] and len(lines) > 2: lines.pop(-2)
            text = '\n\n'.join(lines + ([tags] if tags else []))
        elif k == 'threads':
            text = '\n\n'.join(x for x in [hook, ' '.join(body[:2]), q, cr, cta, tags] if x)
        elif k in ('tiktok', 'snapchat'):
            text = ' '.join(x for x in [hook, q, cr if k == 'tiktok' else '', tags] if x)
        elif k == 'pinterest':
            out.append((f'{pl["label"]} · title', p['title']))
            out.append((f'{pl["label"]} · description', ' '.join([hook] + body)))
            out.append((f'{pl["label"]} · link', utm(p['app'], k, p['campaign'], p.get('path', ''))))
            continue
        elif k == 'shorts':
            out.append((f'{pl["label"]} · title', p['title']))
            text = re.sub(r'\n{3,}', '\n\n', '\n'.join(x for x in [hook, *body, q, cr, '', cta, tags] if x is not None).strip())
            out.append((f'{pl["label"]} · description', text)); continue
        else:  # instagram, facebook, reels, linkedin
            text = '\n'.join(x for x in [hook, *body, q, cr, '', cta, '', tags] if x is not None).strip()
            text = re.sub(r'\n{3,}', '\n\n', text)
        out.append((pl['label'], text))
    for f, a in (p.get('alt') or {}).items(): out.append((f'Alt text · {f}', a))
    return out

def validate(p, texts):
    """Problems as strings: limits, studio credit, missing alt text for images."""
    errs = []
    keys = {PLATFORMS[k]['label']: k for k in PLATFORMS}
    for label, t in texts:
        base = label.split(' · ')[0]; k = keys.get(base)
        if label.startswith('Alt text'):
            if len(t) > ALT_LIMIT: errs.append(f'{label}: {len(t)} > {ALT_LIMIT}')
            continue
        if not k: continue
        lim = PLATFORMS[k].get('title_limit') if label.endswith('· title') else PLATFORMS[k]['limit']
        n = xlen(t) if k == 'x' else len(t)
        if n > lim: errs.append(f'{label}: {n} chars > {lim}')
        if not PLATFORMS[k]['links'] and URL_RE.search(t): errs.append(f'{label}: links are not clickable here')
    for f in p.get('files', []):
        if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')) and f not in (p.get('alt') or {}):
            errs.append(f'alt text missing for {f}')
    return errs

def render(p, texts):
    md = [f"## {p['title']} ({kit.APPS[p['app']][0]})", '']
    if p.get('files'): md += ['Files: ' + ', '.join(p['files']), '']
    if p.get('sources'): md += ['Sources (for the owner, not for posting): ' + '; '.join(p['sources']), '']
    for label, t in texts: md += [f'### {label}', t, '']
    return '\n'.join(md)

def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument('posts', nargs='+'); ap.add_argument('--out')
    a = ap.parse_args(argv); parts = []; bad = 0
    for f in a.posts:
        p = json.load(open(f)); t = build(p); e = validate(p, t)
        for x in e: print(f'FAIL  {os.path.basename(f)}: {x}')
        bad += len(e); parts.append(render(p, t))
    md = '# Texts — DRAFT (nothing published)\n\n' + '\n'.join(parts)
    out = a.out or os.path.splitext(a.posts[0])[0] + '.md'
    open(out, 'w', encoding='utf-8').write(md); print('written', out)
    import check
    rc = check.main([out])
    return 1 if bad or rc else 0

if __name__ == '__main__': sys.exit(main())
