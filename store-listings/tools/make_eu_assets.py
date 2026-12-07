"""EU App Store screenshots: the birds' cut-outs, shot 4's Blue Tit tiles and shot 8's catalog tiles, into photos/ (gitignored).
Owner 2026-12-07: "build new sets" (EU), one photo at a time; "show me the EU screenshots".

Sources: the owner's photos in photos/eu-*.png (saved from ~/Downloads, 2026-12-06/07), and the app's own files read with
`git show origin/release/5.10.0:...` (the iOS checkout is never switched):
  Sounds tile:  the app's bundled "Cyanistes caeruleus - Song #1.m4a" (Common/Resources/Songs)
  Range tile:   the app's range pack + world_land_50m.bin, the Blue Tit (blutit), June (tools/range_tile.py)
Usage: python3 tools/make_eu_assets.py [ios repo]"""
import os, subprocess, sys, tempfile
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
import range_tile, spectro_tile
from make_tiles import grad

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PH = os.path.join(ROOT, 'photos')
REF = 'origin/release/5.10.0'
P = 'SmartBirdID/SmartBirdID/Common/'
# photos/<source>.png -> photos/<cut-out>.webp (trimmed to the bird, at most 4000 px on the long side)
CUTS = {'eu-hero-european-robin': 'eu-hero-european-robin.webp',
        'eu-singer-eurasian-blackbird': 'eu-singer-eurasian-blackbird.webp',
        'eu-perched-eurasian-blue-tit': 'eu-extra-eurasian-blue-tit.webp',
        'eu-quiz-common-buzzard': 'eu-extra-common-buzzard.webp',
        'eu-garden-great-spotted-woodpecker-flight': 'eu-extra-great-spotted-woodpecker.webp',
        'eu-lifelist-eurasian-jay': 'eu-life-eurasian-jay.webp',
        'eu-level-barn-swallow': 'eu-extra-barn-swallow.webp'}


def cut(name):
    im = Image.open(os.path.join(PH, name + '.png')).convert('RGBA')
    return im.crop(im.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())


def on(im, w, h, top, bot, fill=.9, dy=0, left=False):
    """A cutout centred on a soft gradient; left=True puts its left edge on the tile's (the feeder is cut there in the photo)."""
    s_ = min(w * fill / im.width, h * fill / im.height); im = im.resize((round(im.width * s_), round(im.height * s_)), Image.LANCZOS)
    bg = grad(max(w, h), top, bot).resize((w, h))
    bg.paste(im, (0 if left else (w - im.width) // 2, (h - im.height) // 2 + dy), im); return bg


def main(ios):
    for src, dst in CUTS.items():
        im = cut(src); s = min(1, 4000 / max(im.size))
        im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS).save(os.path.join(PH, dst), quality=92)
    tmp = tempfile.mkdtemp()
    def show(path, out):
        with open(out, 'wb') as f:
            subprocess.run(['git', '-C', ios, 'show', f'{REF}:{path}'], stdout=f, check=True)
        return out
    pack = show('_data/birdcore_range_pack/birdcore_range_pack_2026.9.bin', os.path.join(tmp, 'pack.bin'))
    world = show(P + 'Resources/world_land_50m.bin', os.path.join(tmp, 'world.bin'))
    song = show(P + 'Resources/Songs/Cyanistes caeruleus/Cyanistes caeruleus - Song #1.m4a', os.path.join(tmp, 'song.m4a'))
    wav = os.path.join(tmp, 'song.wav')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', song, '-ac', '1', '-ar', '22050', wav], check=True)
    A = 1000 / 720
    T0 = float(os.environ.get('EU_SONG_T0', '1.30')); T1 = float(os.environ.get('EU_SONG_T1', '1.95'))
    spectro_tile.draw(wav, os.path.join(PH, 'tile-sound-blutit.png'), 1000, t0=T0, t1=T1, fmin=3300, fmax=6600, aspect=A,
                      color=(0x06, 0x4F, 0xC4), bold=13, rng=14, gamma=.6)   # four clear notes (owner review 2026-12-07)
    range_tile.draw(pack, world, 'blutit', 6, os.path.join(PH, 'tile-range-blutit.png'), 1200, aspect=A, margin=1.04)
    fl, pe, pn, su = (cut(n) for n in ('eu-flight-eurasian-blue-tit', 'eu-perched-eurasian-blue-tit',
                                       'eu-feeder-peanut-eurasian-blue-tit', 'eu-feeder-suet-eurasian-blue-tit'))
    SKY, LEAF, WARM, MIST = ((150, 200, 236), (214, 234, 246)), ((196, 222, 170), (120, 160, 98)), \
        ((236, 222, 190), (205, 182, 140)), ((170, 214, 240), (108, 180, 228))
    # Shot 4 Photos tile: a 2x2 gallery of the owner's four Blue Tit photos
    W_, H_, g = 1000, 720, 10
    cw, chh = (W_ - g) // 2, (H_ - g) // 2
    cells = [on(pe, cw, chh, *MIST, .96), on(pn, cw, chh, *LEAF, 1.0, left=True), on(fl, cw, chh, *SKY, .96), on(su, cw, chh, *WARM, .96)]
    sheet = Image.new('RGB', (W_, H_), 'white')
    for i, c in enumerate(cells):
        sheet.paste(c, ((i % 2) * (cw + g), (i // 2) * (chh + g)))
    sheet.save(os.path.join(PH, 'tile-photo-blutit.png'))
    # Shot 4 Videos tile: the peanut-feeder bird as a paused frame (render_shots draws the play button and the bar)
    on(pn, W_, H_, *LEAF, 1.05, 20, left=True).save(os.path.join(PH, 'tile-video-blutit.png'))
    # Shot 8: the featured photo (in flight) as the hero, three squares below
    fl.resize((2400, round(fl.height * 2400 / fl.width)), Image.LANCZOS).save(os.path.join(PH, 'fly-blutit.png'))
    S = 1100
    on(pn, S, S, *LEAF, 1.0, 20, left=True).save(os.path.join(PH, 'cat-blutit-peanut-sq.png'))
    on(su, S, S, *WARM, .96).save(os.path.join(PH, 'cat-blutit-suet-sq.png'))
    on(pe, S, S, *MIST, .96, 10).save(os.path.join(PH, 'cat-blutit-perched-sq.png'))
    print('EU assets written to', PH)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/Developer/Sobremesa/SmartBirdID/smart_bird_id_ios'))
