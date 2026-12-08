"""Google Play "Foldable screenshots" for Smart Bird ID NA, EU and AU (3.17.0). Owner 2026-12-08: "make them now".

Play asks for 3-8 foldable screenshots: one unfolded 1:1, one unfolded 4:3, one outer screen in portrait 10:16; any more in
4:3, 3:4, 16:10, 10:16, 1:1, 16:9 or 9:16; PNG or JPEG, up to 8 MB, each side 960-3,840 px.
The unfolded ones are two of the Play shots side by side, one per half of the open screen (the same designs, birds and words,
drawn at the half's shape); the outer one is the Play tablet shot 01 at 10:16.

Usage: python3 tools/render_play_foldable.py na|eu|au [lang ...]   (inside the heavy-run lock, after render_play*.py)
Output: production/play-<ed>/upload/<lang>/foldable/
  01-unfolded-1x1-photo-id-sound-id.png        2400 x 2400  (two 1200 x 2400 halves)
  02-unfolded-4x3-bird-page-quiz.png           3200 x 2400  (two 1600 x 2400 halves)
  03-outer-10x16-photo-id.png                  1500 x 2400  (Play tablet 01, resized)
  04-unfolded-4x3-near-you-life-list.png       3200 x 2400
  05-unfolded-4x3-catalog-level.png            3200 x 2400
"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_play_regions as RP

LANGS = {'na': ['en-US', 'es-419', 'fr-CA'], 'eu': ['en-GB', 'fr-FR', 'es-ES'], 'au': ['en-AU']}
# The halves: Play phone's grid made 1:2 (240 px taller) and Play tablet's made 2:3 (160 px shorter); the frame bottom moves
# with the canvas, everything else is measured from the top or from the card.
HALF = {'play-fold-1x2': ('play-phone', dict(H=2160), 240, (1200, 2400)),
        'play-fold-2x3': ('play-tablet', dict(H=2400), -160, (1600, 2400))}
# render_shots shot number pairs (the Play order: 1 Photo ID, 2 Sound ID, 4 bird page, 7 quiz, 5 near you, 3 life list,
# 8 community catalog, 6 level)
# Store's check 2026-12-08: in the narrow 1:2 half, AU's fairywren put its song waves on the fold: a little smaller there
FOLD_FIX = {'au': {2: {'size': {'play-fold-1x2': .84}}}}
SPREADS = [('01-unfolded-1x1-photo-id-sound-id', 'play-fold-1x2', (1, 2)),
           ('02-unfolded-4x3-bird-page-quiz', 'play-fold-2x3', (4, 7)),
           ('04-unfolded-4x3-near-you-life-list', 'play-fold-2x3', (5, 3)),
           ('05-unfolded-4x3-catalog-level', 'play-fold-2x3', (8, 6))]


def main(ed, langs):
    R, PL = RP.prepare(ed)
    for key, (base, over, dfb, _) in HALF.items():
        c = dict(R.SIZES[base]); c.update(over); c['fb'] += dfb; R.SIZES[key] = c
        for sh in R.SHOTS.values():              # per-device settings: the Play device the half is made from
            for k in ('bscale', 'bl', 'size'):
                v = sh.get(k)
                if isinstance(v, dict) and key not in v and base in v:
                    v[key] = v[base]
    for n, o in FOLD_FIX.get(ed, {}).items():
        for k, v in o.items():
            cur = R.SHOTS[n].get(k, 1)
            R.SHOTS[n][k] = dict(cur, **v) if isinstance(cur, dict) else dict({d: cur for d in R.SIZES}, **v)
    for lang in langs or LANGS[ed]:
        R.LANG = PL.LANGS[lang]
        out = os.path.join(PL.OUT, 'upload', lang, 'foldable'); os.makedirs(out, exist_ok=True)
        for key in HALF:
            R.HS_SCALE.clear(); R.CARD_SCALE.clear(); R.CARD_FIT.clear()
            R.HS_SCALE[key] = min(R.measure(n, key) for n in PL.NAMES)
            fits = [R.CARD_FIT[(n, key)] for n in PL.NAMES if (n, key) in R.CARD_FIT]
            R.CARD_SCALE[key] = (min(1.0, *(f[0] for f in fits)), min(1.0, *(f[1] for f in fits)))
            hw, hh = HALF[key][3]
            for name, k2, pair in SPREADS:
                if k2 != key:
                    continue
                sheet = Image.new('RGB', (hw * 2, hh))
                for i, n in enumerate(pair):
                    tmp = os.path.join(out, f'_half-{n}.png'); R.render(n, key, tmp)
                    im = Image.open(tmp).convert('RGB'); os.remove(tmp)
                    assert im.size == (R.SIZES[key]['W'], R.SIZES[key]['H']), im.size
                    sheet.paste(im.resize((hw, hh), Image.LANCZOS), (i * hw, 0))
                sheet.save(os.path.join(out, name + '.png'), optimize=True)
            print(f'{lang:7} {key:14} headline {R.HS_SCALE[key]:.3f} card {R.CARD_SCALE[key][0]:.3f}/{R.CARD_SCALE[key][1]:.3f}')
        tab = Image.open(os.path.join(PL.OUT, 'upload', lang, 'tablet-1600x2560', '01-photo-id.png')).convert('RGB')
        tab.resize((1500, 2400), Image.LANCZOS).save(os.path.join(out, '03-outer-10x16-photo-id.png'), optimize=True)
        for f in sorted(os.listdir(out)):
            im = Image.open(os.path.join(out, f)); sz = os.path.getsize(os.path.join(out, f))
            assert im.mode == 'RGB' and 960 <= min(im.size) and max(im.size) <= 3840 and sz < 8e6, (f, im.size, sz)
    R.LANG = None


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
