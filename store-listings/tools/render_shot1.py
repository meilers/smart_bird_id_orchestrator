"""Renders screenshot 1 (Photo ID) at every store size from one template.
Usage: python3 tools/render_shot1.py  ->  mockups/shot1/<edition>-<size>.png
Grid values per size: screenshots-plan.md §2. Headline line 2 = logo sky blue #12B8F6 (owner 2026-12-02).
"""
import os, subprocess
from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'mockups', 'shot1')
PH = os.path.join(ROOT, 'photos')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
os.makedirs(OUT, exist_ok=True)

ACCENT = '#12B8F6'
IOS_FONT = '-apple-system, "SF Pro Display", "SF Pro Text", "Helvetica Neue", sans-serif'
ANDROID_FONT = 'Roboto, "Roboto Flex", "Helvetica Neue", Arial, sans-serif'

# One entry per required size. Units are pixels of that canvas.
SIZES = {
    # store, W, H, margin, headline px, headline top, bird width, bird top, bird left %, frame top, frame bottom,
    # card max width, card bottom, card scale (1 = iPhone 6.9" values), font, card text
    'appstore-iphone-6.9': dict(W=1320, H=2868, m=92, hs=120, ht=230, bw=1420, bt=520, bl=47, ft=600, fb=2086,
                                cw=None, cb=150, k=1.00, font=IOS_FONT),
    'appstore-ipad-13':    dict(W=2064, H=2752, m=160, hs=176, ht=200, bw=1500, bt=470, bl=52, ft=560, fb=1990,
                                cw=1300, cb=190, k=1.30, font=IOS_FONT),
    'play-phone':          dict(W=1080, H=1920, m=76, hs=98, ht=140, bw=1030, bt=330, bl=47, ft=380, fb=1360,
                                cw=None, cb=96, k=0.80, font=ANDROID_FONT),
    'play-tablet':         dict(W=1600, H=2560, m=124, hs=140, ht=190, bw=1260, bt=470, bl=50, ft=520, fb=1830,
                                cw=1050, cb=170, k=1.06, font=ANDROID_FONT),
}

BIRD = 'na-hero-northern-cardinal-large.webp'
BG = 'na-bg-woodland.png'
NAME, FORM, BUTTON = 'Northern Cardinal', 'Adult male', 'Add to My Bird Journal'
LINE1, LINE2 = 'Species. Sex. Age.', 'Instantly.'


def background(key, W, H):
    path = os.path.join(PH, f'na-bg-woodland-{key}.jpg')
    if not os.path.exists(path):
        im = Image.open(os.path.join(PH, BG)).convert('RGB')
        ImageOps.fit(im, (W, H), method=Image.LANCZOS, centering=(0.5, 0.5)).save(path, quality=92)
    return os.path.basename(path)


def html(key, c):
    W, H, m, k = c['W'], c['H'], c['m'], c['k']
    bg = background(key, W, H)
    card_w = f"width: {c['cw']}px;" if c['cw'] else f"right: {m}px;"
    corner = round(96 * min(k, 1.15)); stroke = round(12 * min(k, 1.15)); rad = round(28 * min(k, 1.15))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden}}
body{{position:relative;font-family:{c['font']}}}
.bg{{position:absolute;inset:0;background:url(../../photos/{bg}) center/cover}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.28) 0%,rgba(0,0,0,0) 22%,rgba(0,0,0,0) 70%,rgba(0,0,0,.25) 100%)}}
h1{{position:absolute;left:{m}px;top:{c['ht']}px;margin:0;white-space:nowrap;font-family:{IOS_FONT if 'appstore' in key else c['font']};
   font-weight:900;font-size:{c['hs']}px;line-height:.98;letter-spacing:-.017em;word-spacing:.18em;text-transform:uppercase;
   color:#fff;text-shadow:0 4px 24px rgba(0,0,0,.25)}}
h1 span{{display:block;color:{ACCENT}}}
.bird{{position:absolute;left:{c['bl']}%;top:{c['bt']}px;width:{c['bw']}px;transform:translateX(-50%);filter:drop-shadow(0 18px 30px rgba(0,0,0,.22))}}
.c{{position:absolute;width:{corner}px;height:{corner}px;border:0 solid rgba(255,255,255,.92)}}
.tl{{left:{m}px;top:{c['ft']}px;border-top-width:{stroke}px;border-left-width:{stroke}px;border-top-left-radius:{rad}px}}
.tr{{right:{m}px;top:{c['ft']}px;border-top-width:{stroke}px;border-right-width:{stroke}px;border-top-right-radius:{rad}px}}
.bl{{left:{m}px;top:{c['fb']-corner}px;border-bottom-width:{stroke}px;border-left-width:{stroke}px;border-bottom-left-radius:{rad}px}}
.br{{right:{m}px;top:{c['fb']-corner}px;border-bottom-width:{stroke}px;border-right-width:{stroke}px;border-bottom-right-radius:{rad}px}}
.card{{position:absolute;left:{m}px;{card_w}bottom:{c['cb']}px;background:#fff;border-radius:{60*k}px;
      padding:{64*k}px {68*k}px {60*k}px;box-shadow:0 {30*k}px {80*k}px rgba(0,0,0,.35)}}
.name{{font-size:{96*k}px;font-weight:700;color:#000;letter-spacing:-.01em;line-height:1.08}}
.form{{font-size:{51*k}px;font-weight:600;color:#000;margin-top:{14*k}px}}
.btn{{margin-top:{44*k}px;height:{144*k}px;border-radius:{72*k}px;background:#0A84FF;color:#fff;font-size:{51*k}px;font-weight:600;
     display:flex;align-items:center;justify-content:center}}
</style></head><body>
<div class="bg"></div><div class="shade"></div>
<h1>{LINE1}<span>{LINE2}</span></h1>
<div class="c tl"></div><div class="c tr"></div><div class="c bl"></div><div class="c br"></div>
<img class="bird" src="../../photos/{BIRD}" alt="">
<div class="card"><div class="name">{NAME}</div><div class="form">{FORM}</div><div class="btn">{BUTTON}</div></div>
</body></html>"""


def render(key, c):
    page = os.path.join(OUT, f'na-{key}.html'); png = os.path.join(OUT, f'na-{key}.png')
    open(page, 'w').write(html(key, c))
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                    f"--window-size={c['W']},{c['H']}", f'--screenshot={png}', f'file://{page}'],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    im = Image.open(png)
    assert im.size == (c['W'], c['H']), (key, im.size)
    return png


def feature_graphic():
    """Play feature graphic 1024x500: icon + name + line on the left, the bird on the right. No screenshot, no badge."""
    W, H = 1024, 500
    bg = background('feature', W, H)
    icon = os.path.relpath(os.path.expanduser('~/Developer/Sobremesa/SmartBirdID/smart_bird_id_ios/_orchestrator/brand/smartbirdid.png'), OUT)
    page = os.path.join(OUT, 'na-play-feature-graphic.html'); png = os.path.join(OUT, 'na-play-feature-graphic.png')
    open(page, 'w').write(f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden}} body{{position:relative;font-family:{ANDROID_FONT}}}
.bg{{position:absolute;inset:0;background:url(../../photos/{bg}) center 45%/cover}}
.shade{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.35) 0%,rgba(0,0,0,.1) 55%,rgba(0,0,0,0) 100%)}}
.icon{{position:absolute;left:56px;top:96px;width:112px;height:112px;border-radius:26px;box-shadow:0 8px 24px rgba(0,0,0,.3)}}
.t{{position:absolute;left:56px;top:236px;color:#fff;font:900 50px/1 {IOS_FONT};letter-spacing:-.01em}}
.s{{position:absolute;left:56px;top:300px;width:440px;color:#fff;font:700 30px/1.2 {ANDROID_FONT}}}
.s b{{color:{ACCENT}}}
.bird{{position:absolute;right:-40px;top:-70px;height:640px;filter:drop-shadow(0 12px 22px rgba(0,0,0,.25))}}
</style></head><body><div class="bg"></div><div class="shade"></div>
<img class="icon" src="{icon}"><div class="t">Smart Bird ID</div>
<div class="s">Identify birds by photo and song. <b>Instantly.</b></div>
<img class="bird" src="../../photos/{BIRD}"></body></html>""")
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                    f'--window-size={W},{H}', f'--screenshot={png}', f'file://{page}'],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    return png


if __name__ == '__main__':
    for key, c in SIZES.items():
        print(render(key, c))
    print(feature_graphic())
