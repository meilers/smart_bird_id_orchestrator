"""Preview sheets of all 10 shots, one language and one size per sheet (not for upload).

Usage (from store-listings/): python3 tools/render_preview_sheets.py en-US appstore-iphone-6.9 [out_dir]
Default out_dir: mockups/set-1-10/. Single shots are written to <out_dir>/_shots/ and the sheet to
<out_dir>/sheet-<lang>-<size>.png. One headline size per language and size (the smallest any shot needs), as in production.
Placeholders ("PHOTO TO BUY") show where photos aren't bought yet; render_production.py skips those shots.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
import render_shots as R

SHOTS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


def main(lang, key, out):
    R.LANG = lang
    for n in SHOTS:
        os.makedirs(os.path.join(R.ROOT, 'mockups', f'shot{n}'), exist_ok=True)
    scales = {n: R.measure(n, key) for n in SHOTS}
    print(lang, key, {n: round(v, 3) for n, v in scales.items()})
    R.HS_SCALE.clear(); R.HS_SCALE[key] = min(scales.values())
    tiles = []
    for n in SHOTS:
        p = R.render(n, key, os.path.join(out, '_shots', f'{lang}-{key}-{n:02d}.png'))
        im = Image.open(p); tiles.append(im.resize((round(im.width * 900 / im.height), 900)))
    sheet = Image.new('RGB', (sum(t.width for t in tiles) + 20 * (len(tiles) + 1), 940), 'white'); x = 20
    for t in tiles:
        sheet.paste(t, (x, 20)); x += t.width + 20
    sheet.save(os.path.join(out, f'sheet-{lang}-{key}.png'))


if __name__ == '__main__':
    a = sys.argv[1:]
    main(a[0], a[1], a[2] if len(a) > 2 else os.path.join(R.ROOT, 'mockups', 'set-1-10'))
