"""App Store product-page header VIDEO (iOS 27+), AU. The EU video's design (render_header_video_eu.py), with the AU birds:
  the Australian Magpie flies in -> a camera flash -> viewfinder -> its card ("Australian Magpie" + "Adult male");
  then the Superb Fairywren sings -> sound arcs pulse from its bill -> its card ("Superb Fairywren" + "Song"). Loops, 12 s.
Owner 2026-12-08: "Yes, do the video". Both cutouts face left (the owner's photos, not mirrored): birds right, cards left.
Words: the AU screenshots' (render_au.py: the app's en-AU names and words).

Usage: python3 tools/render_header_video_au.py            (run inside the heavy-run lock)
       python3 tools/render_header_video_au.py --still    (4 frames for checking)
Output: production/appstore-au/header/header-video-en-AU.mp4 (+ header-poster-en-AU.png: the magpie frame at 5 s)
"""
import os, sys, math, shutil, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
import render_au as E                     # patches shot_text with the AU (en-AU) words
import shot_text
import render_header_video as N
from render_header_video import W, H, FPS, T, SX, SY, SW, SH, BLUE_TAG, SONG_TAG, TINT, WORKERS, shot
from render_shot1 import ROOT, IOS_FONT

OUT = os.path.join(ROOT, 'production', 'appstore-au', 'header')
PH = os.path.join(ROOT, 'photos')
STILL_T = 4.0
ROBIN = dict(img='au-hero-australian-magpie.webp', aspect=4000 / 2504, body=(.44, .42), h=1.0, fw=1.5)   # body: the bird's middle (the viewfinder's centre); fw: a wider frame (a long bird)
BLACKBIRD = dict(img='au-singer-superb-fairywren.webp', aspect=3162 / 4000, bill=(.03, .17), h=1.30, cy=.74,
                 warc=(140, 208), filt='saturate(1.02) brightness(1.04)')


def page(lang):
    t = shot_text.TEXT[lang]
    k = .72
    font = IOS_FONT.replace('"', "'")
    # --- scene A: robin right (facing left), card left ---
    ah = SH * ROBIN['h']; aw = ah * ROBIN['aspect']
    acx, acy = SX + SW * .76, SY + SH * .50
    # --- scene B: blackbird right (facing left, bill open), arcs from the bill, card left ---
    sg = BLACKBIRD
    bh = SH * sg['h']; bw = bh * sg['aspect']
    bcx, bcy = SX + SW * .74, SY + SH * sg['cy']
    billx, billy = bcx - bw / 2 + sg['bill'][0] * bw, bcy - bh / 2 + sg['bill'][1] * bh
    r0 = bw * .10
    colx = SX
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
.cn{{position:absolute;width:90px;height:90px;border:0 solid rgba(255,255,255,.95)}}
#flash{{background:#fff}}
"""
    fx = acx - aw / 2 + ROBIN['body'][0] * aw; fy = acy - ah / 2 + ROBIN['body'][1] * ah
    fh = SH * .95; fw = fh * ROBIN.get('fw', 1.05)
    ax0, ay0, ax1, ay1 = fx - fw / 2, fy - fh / 2, fx + fw / 2, fy + fh / 2
    corners = ''.join(f'<div class="cn" id="c{i}" style="left:{x:.0f}px;top:{y:.0f}px;border-{bt}-width:12px;border-{lr}-width:12px;'
                      f'border-{bt}-{lr}-radius:28px"></div>'
                      for i, (x, y, bt, lr) in enumerate(((ax0, ay0, 'top', 'left'), (ax1 - 90, ay0, 'top', 'right'),
                                                          (ax0, ay1 - 90, 'bottom', 'left'), (ax1 - 90, ay1 - 90, 'bottom', 'right'))))
    card = lambda id_, name, tag, col, x, y: (
        f'<div id="{id_}" style="left:{x:.0f}px;top:{y:.0f}px"><div class="ct">{name}</div>'
        f'<div class="tg" id="{id_}t" style="color:{col};background:{col}22">{tag}</div></div>')
    card_hpx = (2 * 56 + 96 * 1.05 + 22 + 36 + 64) * k
    paths = []
    for i, r in enumerate((r0, r0 * 1.8, r0 * 2.6)):
        a1, a2 = (math.radians(d) for d in sg['warc'])
        x1, y1 = billx + r * math.cos(a1), billy - r * math.sin(a1); x2, y2 = billx + r * math.cos(a2), billy - r * math.sin(a2)
        paths.append(f'<path id="a{i}" style="transform-origin:{billx:.0f}px {billy:.0f}px;opacity:0" d="M{x1:.0f},{y1:.0f} A{r:.0f},{r:.0f} 0 0 0 {x2:.0f},{y2:.0f}" '
                     f'stroke="rgba(18,184,246,{1 - i * .12:.2f})" stroke-width="22" fill="none" stroke-linecap="round"/>')
    arcs = f'<svg style="position:absolute;left:0;top:0" width="{W}" height="{H}">{"".join(paths)}</svg>'
    body = (f'<div class="L" id="bgA"></div><div class="L" id="bgB"></div><div class="L spot" id="spot"></div>'
            f'<img class="bird" id="cardinal" src="file://{PH}/{ROBIN["img"]}" '
            f'style="left:{acx - aw/2:.0f}px;top:{acy - ah/2:.0f}px;width:{aw:.0f}px;'
            f'filter:{TINT} saturate(1.04) contrast(1.03) drop-shadow(0 14px 16px rgba(0,0,0,.30)) drop-shadow(0 44px 72px rgba(0,0,0,.28))">'
            + corners
            + card('card', t['cardinal'], t['adult_male'], BLUE_TAG, colx, SY + SH / 2 - card_hpx / 2)
            + f'<div style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;-webkit-mask-image:linear-gradient(90deg,transparent {bcx - bw/2:.0f}px,#000 {bcx - bw/2 + bw*.22:.0f}px,#000 {bcx + bw/2 - bw*.12:.0f}px,transparent {bcx + bw/2:.0f}px)" id="chwrap">'
              f'<img class="bird" id="chick" src="file://{PH}/{sg["img"]}" '
              f'style="left:{bcx - bw/2:.0f}px;top:{bcy - bh/2:.0f}px;width:{bw:.0f}px;'
              f'-webkit-mask-image:linear-gradient(180deg,#000 76%,transparent 94%);filter:{sg["filt"]} drop-shadow(0 14px 16px rgba(0,0,0,.22)) drop-shadow(0 44px 72px rgba(0,0,0,.20))"></div>'
            + arcs
            + card('cardB', t['chickadee'], t['song'], SONG_TAG, colx, SY + SH * .62 - card_hpx / 2)
            + '<div class="L" id="flash"></div>')
    # The NA timeline (render_header_video.py), with the robin gliding in from the right (mirrored path).
    js = N.page('en-US').split('<script>', 1)[1].rsplit('</script>', 1)[0]
    js = js.replace('translate(${(-900*(1-g)-140*aOut).toFixed(1)}px', 'translate(${(900*(1-g)+140*aOut).toFixed(1)}px')
    js = js.replace('rotate(${(-8*(1-g)).toFixed(2)}deg)', 'rotate(${(8*(1-g)).toFixed(2)}deg)')
    assert '900*(1-g)+140' in js and 'rotate(${(8*' in js
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{body}'
            f'<script>{js}</script></body></html>')


def main(args):
    still = '--still' in args
    langs = [a for a in args if not a.startswith('--')] or list(E.LANGS)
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
        shutil.rmtree(fr, ignore_errors=True)
        print(mp4, n, 'frames')
        for p in profs:
            shutil.rmtree(p, ignore_errors=True)


if __name__ == '__main__':
    main(sys.argv[1:])
