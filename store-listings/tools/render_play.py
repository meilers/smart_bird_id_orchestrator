"""Google Play screenshots and feature graphic for Smart Bird ID (NA), Android 3.17.0. Owner 2026-12-06: "build Play NA".

Usage: python3 tools/render_play.py [lang ...]     (run inside the heavy-run lock; default every language)
Output: production/play-na/
  upload/<lang>/phone-1080x1920/01-photo-id.png ... 08-level.png
  upload/<lang>/tablet-1600x2560/01-photo-id.png ... 08-level.png   (Play's 7-inch and 10-inch tablet slots take the same set)
  upload/<lang>/feature-graphic-1024x500.png
  _check/overview-<lang>.png                                         (not for upload)
Play allows 8 screenshots per device type, so 2 of the App Store's 10 stay out: the Birding Journey (its panel copies the
iOS screen) and the stickers. Every file: exact size, RGB (no alpha), PNG.
Same designs and birds as the App Store set (render_shots.py); Play differences: Android's quiz words (QUIZ_CHIP_PLAY) and
the Android font stack (Roboto when installed, else Helvetica Neue). Play's es-419 listing uses the es-MX set (Mexico's birds:
mockingbird, Vermilion Flycatcher). Feature graphic: the header video's cardinal frame (header-poster-<lang>.png), cropped.
"""
import os, shutil, sys
from PIL import Image
import render_shots as R

LANGS = {'en-US': 'en-US', 'es-419': 'es-MX', 'fr-CA': 'fr-CA'}   # Play listing -> shot language
DEVICES = {'play-phone': 'phone-1080x1920', 'play-tablet': 'tablet-1600x2560'}
# render_shots shot number -> upload file, in the App Store order minus Journey (10) and stickers (9)
NAMES = {1: '01-photo-id', 2: '02-sound-id', 4: '03-bird-page', 7: '04-academy-quiz', 5: '05-backyard-near-you',
         3: '06-life-list', 8: '07-community-catalog', 6: '08-level'}
OUT = os.path.join(R.ROOT, 'production', 'play-na')
HEADER = os.path.join(R.ROOT, 'production', 'appstore-na', 'header')
POSTER = {'en-US': 'en-US', 'es-419': 'es-MX', 'fr-CA': 'fr-CA'}


def feature_graphic(lang, png):
    im = Image.open(os.path.join(HEADER, f'header-poster-{POSTER[lang]}.png')).convert('RGB')
    assert im.size == (3840, 1646), im.size
    # zoom on the cardinal and its card (x 1136-2544, y 368-1297 in the poster), 2.048:1, with room around them
    x0, y0, w, h = 560, 207, 2560, 1250
    im.crop((x0, y0, x0 + w, y0 + h)).resize((1024, 500), Image.LANCZOS).save(png, optimize=True)


def main(langs):
    for lang in langs:
        shutil.rmtree(os.path.join(OUT, 'upload', lang), ignore_errors=True)
        R.LANG = LANGS[lang]
        for key, dev in DEVICES.items():
            R.HS_SCALE.clear(); R.CARD_SCALE.clear(); R.CARD_FIT.clear()
            R.HS_SCALE[key] = min(R.measure(n, key) for n in NAMES)
            fits = [R.CARD_FIT[(n, key)] for n in NAMES if (n, key) in R.CARD_FIT]
            R.CARD_SCALE[key] = (min(1.0, *(f[0] for f in fits)), min(1.0, *(f[1] for f in fits)))
            for n, name in NAMES.items():
                png = os.path.join(OUT, 'upload', lang, dev, f'{name}.png')
                R.render(n, key, png)
                im = Image.open(png).convert('RGB')
                assert im.size == (R.SIZES[key]['W'], R.SIZES[key]['H']), (png, im.size)
                im.save(png, optimize=True)
            print(f'{lang:7} {dev:18} headline {R.HS_SCALE[key]:.3f} card {R.CARD_SCALE[key][0]:.3f}/{R.CARD_SCALE[key][1]:.3f}')
        feature_graphic(lang, os.path.join(OUT, 'upload', lang, 'feature-graphic-1024x500.png'))
        chk = os.path.join(OUT, '_check'); os.makedirs(chk, exist_ok=True)
        tiles = []
        for dev in DEVICES.values():
            for name in NAMES.values():
                t = Image.open(os.path.join(OUT, 'upload', lang, dev, f'{name}.png'))
                tiles.append(t.resize((round(t.width * 800 / t.height), 800)))
        fg = Image.open(os.path.join(OUT, 'upload', lang, 'feature-graphic-1024x500.png'))
        sheet = Image.new('RGB', (sum(t.width + 16 for t in tiles[:8]) + 16, 800 * 2 + 500 + 64), 'white')
        x = 16
        for i, t in enumerate(tiles):
            if i == 8:
                x = 16
            sheet.paste(t, (x, 16 + (816 if i >= 8 else 0))); x += t.width + 16
        sheet.paste(fg, (16, 1648))
        sheet.save(os.path.join(chk, f'overview-{lang}.png'))
    R.LANG = None


if __name__ == '__main__':
    main(sys.argv[1:] or list(LANGS))
