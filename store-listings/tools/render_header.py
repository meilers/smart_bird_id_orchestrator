"""App Store product-page header (iOS 27+), NA: the cardinal in flight on the icon's royal blue, no text.

Usage: python3 tools/render_header.py
Output: production/appstore-na/header/header-3840x1646.png (upload) and _check/header-safe-area.png (not for upload)
Apple's spec (Creative assets specifications, read 2026-12-05): 21:9, 3840x1646, PNG, no alpha; key art inside the central
safe area 1646x661 at x 1097, y 493 (outside it may be cropped on some devices). No text, so one file serves every language.
"""
import os, subprocess, tempfile
from PIL import Image, ImageDraw
from render_shot1 import CHROME, ROOT

W, H = 3840, 1646
SAFE = (1097, 493, 1097 + 1646, 493 + 661)
OUT = os.path.join(ROOT, 'production', 'appstore-na', 'header')
BIG = 1.45   # bird height / safe-area height (was .96: the whole bird inside, too small on the wide header)
TINT = 'sepia(.18) saturate(1.1) hue-rotate(-8deg)'          # shot 1's warm tint, so the bird matches the screenshots


def main():
    os.makedirs(os.path.join(OUT, '_check'), exist_ok=True)
    tmp = tempfile.mkdtemp()
    bird = Image.open(os.path.join(ROOT, 'photos', 'na-hero-northern-cardinal-large.webp')).convert('RGBA')
    bird = bird.crop(bird.getchannel('A').getbbox())          # trim the clear edges so the box is the bird
    bp = os.path.join(tmp, 'bird.png'); bird.save(bp)
    sx0, sy0, sx1, sy1 = SAFE
    bh = (sy1 - sy0) * BIG                                      # body inside the safe area; the wingtips may cross it (owner, 2026-12-05)
    bw = bh * bird.width / bird.height
    cx, cy = (sx0 + sx1) / 2, (sy0 + sy1) / 2
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden}} body{{position:relative}}
.bg{{position:absolute;inset:0;background:radial-gradient(ellipse {W*.62:.0f}px {H*.95:.0f}px at {cx:.0f}px {cy:.0f}px,#3A78E8 0%,#0A1A55 100%)}}
.spot{{position:absolute;inset:0;background:radial-gradient(circle {bh*.75:.0f}px at {cx:.0f}px {cy:.0f}px,
  rgba(255,246,220,.30) 0%,rgba(255,246,220,.12) 55%,rgba(255,246,220,0) 100%)}}
.bird{{position:absolute;left:{cx - bw/2:.1f}px;top:{cy - bh/2:.1f}px;width:{bw:.1f}px;height:{bh:.1f}px;
  filter:{TINT} saturate(1.08) contrast(1.04) drop-shadow(0 12px 14px rgba(0,0,0,.30)) drop-shadow(0 40px 70px rgba(0,0,0,.28))}}
</style></head><body><div class="bg"></div><div class="spot"></div><img class="bird" src="file://{bp}"></body></html>"""
    hp = os.path.join(tmp, 'header.html'); open(hp, 'w').write(html)
    png = os.path.join(OUT, 'header-3840x1646.png')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                    '--allow-file-access-from-files', f'--window-size={W},{H}', f'--screenshot={png}', 'file://' + hp],
                   check=True, capture_output=True, timeout=120)
    im = Image.open(png).convert('RGB')                         # no alpha (Apple's rule)
    assert im.size == (W, H), im.size
    im.save(png, optimize=True)
    chk = im.copy(); d = ImageDraw.Draw(chk)
    d.rectangle(SAFE, outline=(255, 214, 0), width=6)           # the safe area, for checking only
    chk.resize((W // 2, H // 2), Image.LANCZOS).save(os.path.join(OUT, '_check', 'header-safe-area.png'))
    print(png, im.size, im.mode)


if __name__ == '__main__':
    main()
