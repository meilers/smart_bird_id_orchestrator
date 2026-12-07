"""App Store product-page header VIDEO (iOS 27+), NA. Owner's idea, 2026-12-05:
  the cardinal flies in -> a camera flash -> viewfinder -> "Northern Cardinal" + "Adult male";
  then the chickadee sings -> sound arcs pulse from its bill (owner: arcs, not the spectrogram) -> "Black-capped Chickadee" + "Fee-bee song". Loops.

Usage: python3 tools/render_header_video.py [lang ...]        (default en-US; run inside the heavy-run lock)
       python3 tools/render_header_video.py --still en-US       (one frame at t=STILL_T, for checking)
Output: production/appstore-na/header/header-video-<lang>.mp4 (+ header-poster-<lang>.png: the cardinal frame at 5 s, its card filled in)
Apple (Creative assets specifications, read 2026-12-05): 3840x1646, 30 fps, 5-30 s, .mov/.m4v/.mp4, plays muted, loops; key art
inside the safe area 1646x661 at x 1097, y 493.
Photos: the shot 1 cardinal and shot 2 chickadee cutouts. Arcs: shot 2's (accent blue, from the bill), pulsing twice, once for
"fee" and once for "bee" (the app's sample bkcchi_fee-bee_song.m4a is 1.27 s). Words: shot_text.TEXT (the app's strings).
"""
import os, sys, json, shutil, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from render_shot1 import CHROME, ROOT, IOS_FONT
import shot_text

W, H, FPS, T = 3840, 1646, 30, 12.0
SX, SY, SW, SH = 1097, 493, 1646, 661                    # Apple's safe area
OUT = os.path.join(ROOT, 'production', 'appstore-na', 'header')
PH = os.path.join(ROOT, 'photos')
BLUE_TAG, SONG_TAG = '#0A84FF', '#2E7D32'                # the cards' tag colours (render_shots.CARDS 1 and 2)
TINT = 'sepia(.18) saturate(1.1) hue-rotate(-8deg)'      # shot 1's warm tint
STILL_T = 4.0
# Scene B's singer per language (as the screenshots: es-MX sings with the owner's Northern Mockingbird, 2026-12-06).
# aspect = width/height of the cutout; bill = the open bill's tip (fractions of the cutout); h = height in safe-area heights;
# cy = the cutout's centre (fraction of the safe area's height, from its top); fade = where the bottom fades (fractions of h
# from the centre); warc = the arcs' angles (shot 2's 148-218, es-MX's 150-222).
SINGERS = {'default': dict(img='na-singer-black-capped-chickadee.webp', aspect=2042 / 2400, bill=(.073, .208), h=1.70, cy=.66,
                           fade=(.30, .50), warc=(148, 218), filt='hue-rotate(2deg) saturate(.98) brightness(1.10)'),
           'es-MX': dict(img='na-singer-northern-mockingbird.webp', aspect=3101 / 6000, bill=(.19, .027), h=2.90, cy=1.53,
                         fade=(-.21, -.05), warc=(150, 222), filt='saturate(1.02) brightness(1.04)')}
WORKERS = 6


def page(lang):
    t = shot_text.TEXT[lang]
    k = .72                                                # card scale against the screenshots' card (96 px name at k=1)
    font = IOS_FONT.replace('"', "'")
    # --- scene A: cardinal left (facing right), card right ---
    cw_, ch_ = 1538, 1967                                  # the cutout's opaque box (alpha bbox 36,33 - 1574,2000)
    ah = SH * 1.60;   # owner 2026-12-05: bigger birds; wingtips may cross the safe area, the cards never do
    aw = ah * cw_ / ch_
    acx, acy = SX + SW * .25, SY + SH * .5
    # --- scene B: chickadee right (facing left, bill open), arcs from the bill, card left ---
    sg = SINGERS.get(lang, SINGERS['default'])
    bh = SH * sg['h']; bw = bh * sg['aspect']
    bcx, bcy = SX + SW * .79, SY + SH * sg['cy']
    billx, billy = bcx - bw / 2 + sg['bill'][0] * bw, bcy - bh / 2 + sg['bill'][1] * bh     # the bill tip (fractions of the cutout)
    r0 = bw * .10
    colx, colw = SX + SW * .0, SW * .52                   # B's left column
    css = f"""
html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden}} body{{position:relative;font-family:{font}}}
.L{{position:absolute;inset:0}}
#bgA{{background:radial-gradient(ellipse {W*.62:.0f}px {H*.95:.0f}px at {SX+SW/2:.0f}px {SY+SH/2:.0f}px,#3A78E8 0%,#0A1A55 100%)}}
#bgB{{background:radial-gradient(ellipse {W*.62:.0f}px {H*.95:.0f}px at {SX+SW/2:.0f}px {SY+SH/2:.0f}px,#FFF0C4 0%,#F0BE62 100%)}}
.spot{{background:radial-gradient(circle {ah*.6:.0f}px at {acx:.0f}px {acy:.0f}px,rgba(255,246,220,.28) 0%,rgba(255,246,220,0) 100%)}}
.bird{{position:absolute;will-change:transform}}
#card,#cardB{{position:absolute;background:#fff;border-radius:{60*k:.0f}px;padding:{56*k:.0f}px {60*k:.0f}px;box-shadow:0 {30*k:.0f}px {80*k:.0f}px rgba(0,0,0,.35)}}
.ct{{font:800 {96*k:.1f}px/1.05 {font};color:#000;letter-spacing:-.015em;white-space:nowrap}}
.tg{{display:inline-block;white-space:nowrap;margin-top:{22*k:.0f}px;font:700 {64*k:.1f}px/1 {font};border-radius:{60*k:.0f}px;padding:{18*k:.0f}px {34*k:.0f}px}}
.cn{{position:absolute;width:{90}px;height:{90}px;border:0 solid rgba(255,255,255,.95)}}
#flash{{background:#fff}}
"""
    fx, fy, fh = acx + aw * .06, acy + ah * .02, SH * .95            # the focus box: around the bird's body, inside the safe area
    fw = fh * 1.05
    ax0, ay0, ax1, ay1 = fx - fw / 2, fy - fh / 2, fx + fw / 2, fy + fh / 2
    corners = ''.join(f'<div class="cn" id="c{i}" style="{pos}:{x:.0f}px;top:{y:.0f}px;border-{bt}-width:12px;border-{lr}-width:12px;'
                      f'border-{bt}-{lr}-radius:28px"></div>'
                      for i, (pos, x, y, bt, lr) in enumerate((('left', ax0, ay0, 'top', 'left'), ('left', ax1 - 90, ay0, 'top', 'right'),
                                                               ('left', ax0, ay1 - 90, 'bottom', 'left'), ('left', ax1 - 90, ay1 - 90, 'bottom', 'right'))))
    card = lambda id_, name, tag, col, x, y, align: (
        f'<div id="{id_}" style="left:{x:.0f}px;top:{y:.0f}px"><div class="ct">{name}</div>'
        f'<div class="tg" id="{id_}t" style="color:{col};background:{col}22">{tag}</div></div>')
    card_hpx = (2 * 56 + 96 * 1.05 + 22 + 36 + 64) * k
    import math
    paths = []
    for i, r in enumerate((r0, r0 * 1.8, r0 * 2.6)):                 # shot 2's arcs: 148-218 degrees, opening to the left
        a1, a2 = (math.radians(d) for d in sg['warc'])
        x1, y1 = billx + r * math.cos(a1), billy - r * math.sin(a1); x2, y2 = billx + r * math.cos(a2), billy - r * math.sin(a2)
        paths.append(f'<path id="a{i}" style="transform-origin:{billx:.0f}px {billy:.0f}px;opacity:0" d="M{x1:.0f},{y1:.0f} A{r:.0f},{r:.0f} 0 0 0 {x2:.0f},{y2:.0f}" '
                     f'stroke="rgba(18,184,246,{1 - i * .12:.2f})" stroke-width="22" fill="none" stroke-linecap="round"/>')
    arcs = f'<svg style="position:absolute;left:0;top:0" width="{W}" height="{H}">{"".join(paths)}</svg>'
    body = (f'<div class="L" id="bgA"></div><div class="L" id="bgB"></div><div class="L spot" id="spot"></div>'
            f'<img class="bird" id="cardinal" src="file://{PH}/na-hero-northern-cardinal-large.webp" '
            f'style="left:{acx - aw/2 - 36*aw/cw_:.0f}px;top:{acy - ah/2 - 33*ah/ch_:.0f}px;width:{1603*aw/cw_:.0f}px;'
            f'filter:{TINT} saturate(1.08) contrast(1.04) drop-shadow(0 14px 16px rgba(0,0,0,.30)) drop-shadow(0 44px 72px rgba(0,0,0,.28))">'
            + corners
            + card('card', t['cardinal'], t['adult_male'], BLUE_TAG, SX + SW * .54, SY + SH / 2 - card_hpx / 2, 'l')
            + f'<div style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;-webkit-mask-image:linear-gradient(180deg,#000 {bcy + bh*sg['fade'][0]:.0f}px,transparent {bcy + bh*sg['fade'][1]:.0f}px)" id="chwrap">'
              f'<img class="bird" id="chick" src="file://{PH}/{sg['img']}" '
              f'style="left:{bcx - bw/2:.0f}px;top:{bcy - bh/2:.0f}px;width:{bw:.0f}px;'
              f'filter:{sg['filt']} drop-shadow(0 14px 16px rgba(0,0,0,.22)) drop-shadow(0 44px 72px rgba(0,0,0,.20))"></div>'
            + arcs
            + card('cardB', t.get('singer', t['chickadee']), t['song'], SONG_TAG, colx, SY + SH * .74 - card_hpx / 2, 'l')
            + '<div class="L" id="flash"></div>')
    js = """
const T=__T__, P=new URLSearchParams(location.hash.slice(1)), t=parseFloat(P.get('t')||'0');
const cl=(x)=>Math.max(0,Math.min(1,x)), seg=(a,b)=>cl((t-a)/(b-a));
const out=(x)=>1-Math.pow(1-x,3), io=(x)=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=(x)=>{const c=1.70158;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const S=(id,o)=>{const e=document.getElementById(id);for(const k in o)e.style[k]=o[k]};
// background: A blue -> B gold (5.2-6.0) -> blue (11.2-12)
const toB=io(seg(5.2,6.0)), toA=io(seg(11.2,12.0));
// a soft wipe, not a crossfade (blue and gold mix to grey): gold sweeps in from the right, then blue from the left
const WW=__W__, X=t<8?WW+400-(WW+800)*toB:-400+(WW+800)*toA, m=`linear-gradient(90deg,transparent ${(X-300).toFixed(0)}px,#000 ${(X+300).toFixed(0)}px)`;
S('bgB',{webkitMaskImage:m,maskImage:m});
// scene A: the cardinal glides in from the left and down, slows, settles (0-2.2)
const g=out(seg(0.0,2.2)), aOut=io(seg(5.0,5.7));
S('cardinal',{opacity:cl(t/0.5)*(1-aOut),transform:`translate(${(-900*(1-g)-140*aOut).toFixed(1)}px,${(160*Math.pow(1-g,2)).toFixed(1)}px) rotate(${(-8*(1-g)).toFixed(2)}deg) scale(${(0.82+0.18*g).toFixed(4)})`});
S('spot',{opacity:g*(1-aOut)});
// the flash (2.2-2.6), then the viewfinder snaps in (2.3-2.7)
const f1=seg(2.2,2.28), f2=seg(2.28,2.7); S('flash',{opacity:(f1<1?f1:1-out(f2))*0.85});
const vf=back(seg(2.3,2.7));
for(let i=0;i<4;i++){const dx=(i%2?1:-1)*60*(1-vf), dy=(i<2?-1:1)*60*(1-vf);
  S('c'+i,{opacity:cl(seg(2.3,2.45))*(1-aOut),transform:`translate(${dx.toFixed(1)}px,${dy.toFixed(1)}px)`})}
// the card rises (2.7-3.2), its pill pops (3.0-3.4)
const cu=out(seg(2.7,3.2)); S('card',{opacity:cu*(1-aOut),transform:`translateY(${(70*(1-cu)-0*aOut).toFixed(1)}px)`});
const pp=back(seg(3.0,3.4)); S('cardt',{opacity:cl(seg(3.0,3.15)),transform:`scale(${(0.6+0.4*pp).toFixed(4)})`,transformOrigin:'left center'});
// scene B: the chickadee arrives (5.9-6.7)
const bi=out(seg(5.9,6.7)), bOut=io(seg(11.0,11.7));
S('chwrap',{opacity:bi*(1-bOut)});
S('chick',{transform:`translate(${(120*(1-bi)+120*bOut).toFixed(1)}px,0) scale(${(0.94+0.06*bi).toFixed(4)})`});
// the spectrogram panel (6.6-7.0); the song draws in real time: 1.25 s (7.1-8.35)
// the arcs: a ripple for "fee" (7.0) and one for "bee" (7.65), inner arc first; then they stay, as on screenshot 2 (from 8.3)
const bump=(x)=>x<0?0:x<.09?x/.09:Math.max(0,1-(x-.09)/.38);
for(let i=0;i<3;i++){const p=Math.max(bump(t-7.0-i*.08),bump(t-7.65-i*.08)), st=out(seg(8.3+i*.08,8.6+i*.08))*(1-i*.12);
  const g=Math.max(p,st)*(1-bOut); S('a'+i,{opacity:g.toFixed(3),transform:`scale(${(p>st?0.9+0.1*p:1).toFixed(4)})`})}
// the card (8.6-9.1), its pill (8.9-9.3)
const cb=out(seg(8.6,9.1)); S('cardB',{opacity:cb*(1-bOut),transform:`translateY(${(70*(1-cb)).toFixed(1)}px)`});
const pb=back(seg(8.9,9.3)); S('cardBt',{opacity:cl(seg(8.9,9.05)),transform:`scale(${(0.6+0.4*pb).toFixed(4)})`,transformOrigin:'left center'});
""".replace('__T__', str(T)).replace('__W__', str(W))
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{body}'
            f'<script>{js}</script></body></html>')


def shot(html, t, png, prof):
    """Headless Chrome sometimes exits non-zero at shutdown after writing the file (exit 21 seen 2026-12-06): judge the
    PNG, not the exit code, and retry up to 3 times (as render_shots.chrome does)."""
    from PIL import Image
    for _ in range(3):
        if os.path.exists(png): os.remove(png)
        r = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                            f'--user-data-dir={prof}', '--allow-file-access-from-files', f'--window-size={W},{H}',
                            f'--screenshot={png}', f'file://{html}#t={t:.4f}'], capture_output=True, timeout=180)
        try:
            with Image.open(png) as im:
                im.load()
                if im.size == (W, H): return
        except Exception:
            pass
    raise RuntimeError(f'Chrome failed 3 times at t={t:.4f} (exit {r.returncode}): {r.stderr[-300:]}')


def main(args):
    still = '--still' in args
    langs = [a for a in args if not a.startswith('--')] or ['en-US']
    work = os.path.join(OUT, '_work'); os.makedirs(work, exist_ok=True)
    for lang in langs:
        html = os.path.join(work, f'header-video-{lang}.html'); open(html, 'w').write(page(lang))
        profs = [tempfile.mkdtemp() for _ in range(WORKERS)]
        if still:
            for tt in (STILL_T, 7.1, 7.75, 10.0):
                p = os.path.join(OUT, '_check', f'video-{lang}-t{tt:05.2f}.png'); os.makedirs(os.path.dirname(p), exist_ok=True)
                shot(html, tt, p, profs[0]); print(p)
            continue
        fr = os.path.join(work, f'frames-{lang}'); shutil.rmtree(fr, ignore_errors=True); os.makedirs(fr)
        n = int(T * FPS)
        with ThreadPoolExecutor(WORKERS) as ex:
            list(ex.map(lambda i: shot(html, i / FPS, os.path.join(fr, f'f{i:04d}.png'), profs[i % WORKERS]), range(n)))
        mp4 = os.path.join(OUT, f'header-video-{lang}.mp4')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', os.path.join(fr, 'f%04d.png'), '-an',
                        '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
                        '-r', str(FPS), '-movflags', '+faststart', mp4], check=True)
        Image.open(os.path.join(fr, 'f0150.png')).convert('RGB').save(os.path.join(OUT, f'header-poster-{lang}.png'), optimize=True)
        print(mp4, n, 'frames')
        for p in profs:
            shutil.rmtree(p, ignore_errors=True)


if __name__ == '__main__':
    main(sys.argv[1:])
