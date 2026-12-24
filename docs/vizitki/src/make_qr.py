"""QR codes for the extra formats: python3 make_qr.py  -> qr/<app>_<name>.svg
border=0, level M, same as the first set. s= tags the source in the store reports."""
import qrcode, qrcode.image.svg, os
H = os.path.dirname(os.path.abspath(__file__))
TAGS = {'wide': 'card_wide', 'story': 'card_story', 'square': 'card_square', 'footer': 'card_footer',
        'print': 'print', 'flyer': 'flyer', 'fan': 'flyer_fan', 'social': 'card_social'}
# v2: the printed hand-outs; one tag per channel, to compare them in the store reports
for ch in ('print', 'hotel', 'cafe', 'event'): TAGS['v2' if ch == 'print' else 'v2_' + ch] = 'card_' + ch
TAGS['v2_pt'] = 'card_pt'   # the Portuguese hand-out
TAGS['v2_ru'] = 'card_ru'   # the Russian hand-out
for app in ('ativa', 'papagaio', 'bulldozer', 'alfacat', 'azenha'):
    tags = TAGS if app != 'azenha' else {k: v for k, v in TAGS.items() if k.startswith('v2')}   # azenha: the studio card, -> /apps
    if app == 'ativa': tags = {**tags, 'poster': 'card_poster'}
    for name, tag in tags.items():
        q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0, box_size=10)
        q.add_data(f'https://azenha.ai/qr/{app}?s={tag}'); q.make(fit=True)
        q.make_image(image_factory=qrcode.image.svg.SvgPathImage).save(os.path.join(H, 'qr', f'{app}_{name}.svg'))
        print(app, name, 'version', q.version)
