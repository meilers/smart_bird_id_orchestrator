"""Production App Store screenshots for Smart Bird ID NA (shots 1-10; PENDING ones skipped), two test treatments.

Usage: python3 tools/render_production.py
Output: production/appstore-na/
  upload/<locale>/<device>/01-photo-id.png ... 10-identify-widget.png
  _check/contact-sheet.png, overview-iphone-<locale>.png   (not for upload)
Devices (Apple spec read 2026-12-03): iPhone 6.3" 1206x2622 = REQUIRED (Dynamic Island, medium); iPhone 6.9" 1320x2868 =
optional (large); iPad 13" 2064x2752 = required. iPhone Duo inner 2007x2853 + outer 1398x2034 (badge "made for iPhone Duo").
Every file: exact size, RGB (no alpha), PNG.
History: the "Every bird. Free. / No ads." variant (shot 31) was dropped by the owner on 2026-12-03.
"""
import os, shutil
from PIL import Image
import render_shots as R
import shot_text

LANGS = ['en-US', 'es-MX', 'fr-CA', 'fr-FR', 'pt-BR', 'de', 'zh-Hans']   # pt-BR, de, zh-Hans: owner 2026-12-06
DEVICES = {'appstore-iphone-6.9': 'iphone-6.9in-1320x2868', 'appstore-ipad-13': 'ipad-13in-2064x2752',
           'appstore-duo-inner': 'iphone-duo-inner-2007x2853', 'appstore-duo-outer': 'iphone-duo-outer-1398x2034'}
SMALL = 'iphone-6.3in-1206x2622'
# shot number (render_shots.SHOTS) -> upload file; the upload order (owner, 2026-12-05): ID first, then free, the quiz, the backyard,
# then the reasons to stay (life list, Journey, stickers, community, level)
NAMES = {1: '01-photo-id', 2: '02-sound-id', 4: '03-bird-page', 7: '04-academy-quiz', 5: '05-backyard-near-you', 3: '06-life-list',
         10: '07-birding-journey', 9: '08-stickers', 8: '09-community-catalog', 6: '10-level'}
PENDING = set()   # photos not bought yet (placeholders never ship); remove a number when its photo is in photos/
NAMES = {n: v for n, v in NAMES.items() if n not in PENDING}
TREATMENTS = {'upload': False}   # one set (owner 2026-12-05: no test; shot 3's XP floats by the bird). Value = R.XP_FILLED (unused now)
OUT = os.path.join(R.ROOT, 'production', 'appstore-na')


def save(png, key, dev):
    im = Image.open(png).convert('RGB')                                  # App Store rejects images with alpha
    assert im.size == (R.SIZES[key]['W'], R.SIZES[key]['H']), (png, im.size)
    im.save(png, optimize=True)
    if key == 'appstore-iphone-6.9':                                     # Apple's REQUIRED iPhone size (Dynamic Island, medium)
        small = png.replace(dev, SMALL); os.makedirs(os.path.dirname(small), exist_ok=True)
        im.resize((1206, 2622), Image.LANCZOS).save(small, optimize=True)


def main(langs=None):
    """langs: render only these languages (the others' files stay); default every language."""
    langs = langs or LANGS
    # clear only what this script makes (and older layouts); README.md stays
    if langs == LANGS:
        for d in list(TREATMENTS) + LANGS + ['_check', '_renders', 'treatment-A-life-list', 'treatment-B-free', 'treatment-A-xp-tinted', 'treatment-B-xp-filled']:
            shutil.rmtree(os.path.join(OUT, d), ignore_errors=True)
    else:
        for t in TREATMENTS:
            for lang in langs:
                shutil.rmtree(os.path.join(OUT, t, lang), ignore_errors=True)
    report = []
    for lang in langs:
        R.LANG = lang
        for key, dev in DEVICES.items():
            R.HS_SCALE.clear(); R.CARD_SCALE.clear(); R.CARD_FIT.clear()
            R.HS_SCALE[key] = min(R.measure(n, key) for n in NAMES)      # one headline size across the language's shots
            fits = [R.CARD_FIT[(n, key)] for n in NAMES if (n, key) in R.CARD_FIT]   # one card-name and one tag size, too
            R.CARD_SCALE[key] = (min(1.0, *(f[0] for f in fits)), min(1.0, *(f[1] for f in fits)))
            print(f'{lang:6} {dev:28} card name {R.CARD_SCALE[key][0]:.3f}  tag {R.CARD_SCALE[key][1]:.3f}')
            for t, filled in TREATMENTS.items():
                R.XP_FILLED = filled
                for n in NAMES:
                    png = os.path.join(OUT, t, lang, dev, f'{NAMES[n]}.png')
                    first = os.path.join(OUT, list(TREATMENTS)[0], lang, dev, f'{NAMES[n]}.png')
                    if n != 3 and t != list(TREATMENTS)[0]:              # shots 1-2 are identical: copy, don't re-render
                        os.makedirs(os.path.dirname(png), exist_ok=True); shutil.copy(first, png)
                        if key == 'appstore-iphone-6.9':
                            s = png.replace(dev, SMALL); os.makedirs(os.path.dirname(s), exist_ok=True)
                            shutil.copy(first.replace(dev, SMALL), s)
                        continue
                    R.render(n, key, png)
                    save(png, key, dev)
            report.append(f'{lang:6} {dev:28} headline scale {R.HS_SCALE[key]:.3f}')
    R.XP_FILLED = False
    # contact sheets for checking: rows = languages; iPhone 6.3, iPad, Duo inner, Duo outer
    chk = os.path.join(OUT, '_check'); os.makedirs(chk, exist_ok=True)
    for t in TREATMENTS:
        rows = []
        for lang in [l for l in LANGS if os.path.isdir(os.path.join(OUT, t, l))]:
            tiles = []
            for dev in [SMALL, DEVICES['appstore-ipad-13'], DEVICES['appstore-duo-inner'], DEVICES['appstore-duo-outer']]:
                for n in NAMES:
                    im = Image.open(os.path.join(OUT, t, lang, dev, f'{NAMES[n]}.png'))
                    tiles.append(im.resize((round(im.width * 700 / im.height), 700)))
            row = Image.new('RGB', (sum(x.width for x in tiles) + 20 * len(tiles), 720), 'white'); x = 0
            for tl in tiles:
                row.paste(tl, (x, 10)); x += tl.width + 20
            rows.append(row)
        sheet = Image.new('RGB', (max(r.width for r in rows), 720 * len(rows)), 'white')
        for i, r in enumerate(rows):
            sheet.paste(r, (0, 720 * i))
        sheet.save(os.path.join(chk, 'contact-sheet.png'))
    for lang in langs:                                                   # one small iPhone row per language, for a quick look
        ims = [Image.open(os.path.join(OUT, list(TREATMENTS)[0], lang, SMALL, f'{NAMES[n]}.png')).resize((396, 860)) for n in NAMES]
        row = Image.new('RGB', (len(ims) * 412 + 16, 892), 'white')
        for i, im in enumerate(ims):
            row.paste(im, (16 + i * 412, 16))
        row.save(os.path.join(chk, f'overview-iphone-{lang}.png'))
    print('\n'.join(report))


if __name__ == '__main__':
    import sys
    main(sys.argv[1:] or None)
