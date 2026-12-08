"""AU App Store screenshots: the birds' cut-outs, shot 4's Rainbow Lorikeet tiles and shot 8's catalog tiles, into photos/ (gitignored).
Owner 2026-12-08: "now we need to do the AU screenshots"; birds chosen one photo at a time.

Sources: the owner's photos in photos/au-*.png (saved from ~/Downloads, 2026-12-08), and the app's own files read with
`git show origin/release/5.10.0:...` (the iOS checkout is never switched):
  Sounds tile:  the app's bundled "Trichoglossus moluccanus - Calls #1.mp3" (Common/Resources/Songs)
  Range tile:   the app's range pack + world_land_50m.bin, the Rainbow Lorikeet (railor5), June (tools/range_tile.py)
Usage: python3 tools/make_au_assets.py [ios repo]"""
import os, subprocess, sys, tempfile
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
import range_tile, spectro_tile
from make_tiles import grad
from make_eu_assets import ROOT, PH, REF, P, cut, on

# photos/<source>.png -> photos/<cut-out>.webp (trimmed to the bird, at most 4000 px on the long side)
CUTS = {'au-hero-australian-magpie': 'au-hero-australian-magpie.webp',
        'au-singer-superb-fairywren': 'au-singer-superb-fairywren.webp',
        'au-lifelist-laughing-kookaburra': 'au-life-laughing-kookaburra.webp',
        'au-perched-rainbow-lorikeet': 'au-extra-rainbow-lorikeet.webp',
        'au-garden-crimson-rosella-flight': 'au-extra-crimson-rosella.webp',
        'au-level-welcome-swallow': 'au-extra-welcome-swallow.webp',
        'au-quiz-whistling-kite': 'au-extra-whistling-kite.webp'}


FADE_RIGHT = {'au-quiz-whistling-kite': .18}


def fade_right(im, w):
    """Fades the right w (fraction of the width) of a cut-out to transparent."""
    import numpy as np
    a = np.asarray(im.getchannel('A'), np.float32); n = round(im.width * w)
    a[:, -n:] *= np.linspace(1, 0, n, dtype=np.float32) ** 1.4
    im = im.copy(); im.putalpha(Image.fromarray(a.astype(np.uint8))); return im


def bleed(im, w, h, top, bot, valign='c'):
    """A photo whose branch or feeder runs off its left and right edges: as wide as the tile, so the cut edges stay out of view.
    valign 't' / 'b' keeps a top or bottom cut (ropes, a tray) on the tile's edge."""
    s_ = w / im.width; im = im.resize((w, round(im.height * s_)), Image.LANCZOS)
    if im.height > h * .96 and valign == 'c':
        s2 = h * .96 / im.height; im = im.resize((round(im.width * s2), round(im.height * s2)), Image.LANCZOS)
    bg = grad(max(w, h), top, bot).resize((w, h))
    y = {'t': 0, 'b': h - im.height, 'c': (h - im.height) // 2}[valign]
    bg.paste(im, ((w - im.width) // 2, y), im); return bg


def main(ios):
    for src, dst in CUTS.items():
        im = cut(src); s = min(1, 4000 / max(im.size))
        if src in FADE_RIGHT:                    # the photo cuts the perch at its right edge: fade it out instead
            im = fade_right(im, FADE_RIGHT[src])
        im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS).save(os.path.join(PH, dst), quality=92)
    tmp = tempfile.mkdtemp()
    def show(path, out):
        with open(out, 'wb') as f:
            subprocess.run(['git', '-C', ios, 'show', f'{REF}:{path}'], stdout=f, check=True)
        return out
    pack = show('_data/birdcore_range_pack/birdcore_range_pack_2026.9.bin', os.path.join(tmp, 'pack.bin'))
    world = show(P + 'Resources/world_land_50m.bin', os.path.join(tmp, 'world.bin'))
    song = show(P + 'Resources/Songs/Trichoglossus moluccanus/Trichoglossus moluccanus - Calls #1.mp3', os.path.join(tmp, 'song.mp3'))
    wav = os.path.join(tmp, 'song.wav')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', song, '-ac', '1', '-ar', '22050', wav], check=True)
    A = 1000 / 720
    # The lorikeet's call is a harsh screech (broadband, not clean notes): its densest stretch (1.15-1.62 s, 1.5-8 kHz), with a
    # wider loudness range than the EU Blue Tit's whistles so the screech shows as strokes rather than a few dots
    spectro_tile.draw(wav, os.path.join(PH, 'tile-sound-railor.png'), 1000, t0=1.15, t1=1.62, fmin=1500, fmax=8000, aspect=A,
                      color=(0x06, 0x4F, 0xC4), bold=9, rng=28, gamma=.8)
    range_tile.draw(pack, world, 'railor5', 6, os.path.join(PH, 'tile-range-railor.png'), 1200, aspect=A, margin=1.04)
    fl, pr, fd, tr = (cut(n) for n in ('au-flight-rainbow-lorikeet', 'au-pair-branch-rainbow-lorikeet',
                                       'au-feeder-pair-rainbow-lorikeet', 'au-feeder-tray-rainbow-lorikeet'))
    SKY, LEAF, WARM, MIST = ((150, 200, 236), (214, 234, 246)), ((196, 222, 170), (120, 160, 98)), \
        ((236, 222, 190), (205, 182, 140)), ((170, 214, 240), (108, 180, 228))
    # Shot 4 Photos tile: a 2x2 gallery of the owner's lorikeet photos
    W_, H_, g = 1000, 720, 10
    cw, chh = (W_ - g) // 2, (H_ - g) // 2
    cells = [bleed(pr, cw, chh, *MIST), bleed(fd, cw, chh, *LEAF, 't'), on(fl, cw, chh, *SKY, .96), bleed(tr, cw, chh, *WARM, 'b')]
    sheet = Image.new('RGB', (W_, H_), 'white')
    for i, c in enumerate(cells):
        sheet.paste(c, ((i % 2) * (cw + g), (i // 2) * (chh + g)))
    sheet.save(os.path.join(PH, 'tile-photo-railor.png'))
    # Shot 4 Videos tile: the feeder pair as a paused frame (render_shots draws the play button and the bar)
    bleed(fd, W_, H_, *LEAF, 't').save(os.path.join(PH, 'tile-video-railor.png'))
    # Shot 8: the featured photo (in flight) as the hero, three squares below
    fl.resize((2400, round(fl.height * 2400 / fl.width)), Image.LANCZOS).save(os.path.join(PH, 'fly-railor.png'))
    S = 1100
    bleed(pr, S, S, *MIST).save(os.path.join(PH, 'cat-railor-pair-sq.png'))
    bleed(fd, S, S, *LEAF, 't').save(os.path.join(PH, 'cat-railor-feeder-sq.png'))
    bleed(tr, S, S, *WARM, 'b').save(os.path.join(PH, 'cat-railor-tray-sq.png'))
    print('AU assets written to', PH)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/Developer/Sobremesa/SmartBirdID/smart_bird_id_ios'))
