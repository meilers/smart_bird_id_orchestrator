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
TINT = 'sepia(.18) saturate(1.1) hue-rotate(-8deg)'   # shot 1: warm (owner 2026-12-03: vary each shot)
IOS_FONT = '-apple-system, "SF Pro Display", "SF Pro Text", "Helvetica Neue", sans-serif'
ANDROID_FONT = 'Roboto, "Roboto Flex", "Helvetica Neue", Arial, sans-serif'

# One entry per required size. Units are pixels of that canvas.
SIZES = {
    # store, W, H, margin, headline px, headline top, bird width, bird top, bird left %, frame top, frame bottom,
    # card max width, card bottom, card scale (1 = iPhone 6.9" values), font, card text
    'appstore-iphone-6.9': dict(W=1320, H=2868, m=92, hs=120, ht=230, bw=1420, bt=520, bl=47, ft=600, fb=2086,
                                cw=None, cb=150, k=1.00, font=IOS_FONT),
    'appstore-ipad-13':    dict(W=2064, H=2752, m=160, hs=176, ht=200, bw=1330, bt=430, bl=52, ft=560, fb=1930,
                                cw=1300, cb=110, k=1.30, font=IOS_FONT),
    # iPhone Duo (Apple spec 2026-12-03): inner 2007x2853, outer 1398x2034, portrait. Derived from the iPad 13" grid.
    'appstore-duo-inner':  dict(W=2007, H=2853, m=150, hs=171, ht=210, bw=1460, bt=520, bl=52, ft=580, fb=2000,
                                cw=1260, cb=120, k=1.27, font=IOS_FONT),
    'appstore-duo-outer':  dict(W=1398, H=2034, m=104, hs=119, ht=146, bw=1080, bt=350, bl=52, ft=414, fb=1426,
                                cw=880, cb=80, k=0.88, font=IOS_FONT),
    'play-phone':          dict(W=1080, H=1920, m=76, hs=88, ht=140, bw=960, bt=320, bl=47, ft=380, fb=1360,
                                cw=None, cb=96, k=0.80, font=ANDROID_FONT),
    'play-tablet':         dict(W=1600, H=2560, m=124, hs=126, ht=190, bw=1260, bt=470, bl=50, ft=520, fb=1830,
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
.bg{{position:absolute;inset:0;background:url(../../photos/{bg}) center/cover;filter:{TINT}}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.62) 0%,rgba(0,0,0,.5) 12%,rgba(0,0,0,.18) 20%,rgba(0,0,0,0) 28%,rgba(0,0,0,0) 70%,rgba(0,0,0,.25) 100%)}}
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
<script>(function(){{var h=document.querySelector('h1'),t={W-2*m},w=h.scrollWidth,s=Math.min(1.25,t/w);
if(s>1)h.style.fontSize=({c['hs']}*s)+'px';}})();</script>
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
.t{{position:absolute;left:56px;top:228px;color:#fff;font:900 58px/1 {ANDROID_FONT};letter-spacing:-.01em}}
.s{{position:absolute;left:56px;top:302px;width:470px;color:#fff;font:700 36px/1.18 {ANDROID_FONT}}}
.s b{{color:{ACCENT}}}
.bird{{position:absolute;right:-10px;top:-20px;height:560px;filter:drop-shadow(0 12px 22px rgba(0,0,0,.25))}}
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
