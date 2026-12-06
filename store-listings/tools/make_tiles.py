"""Build shot 4's tile pictures and shot 8's catalog tiles into photos/ (gitignored). Sources are the app's own files and the owner's photos.

  Sounds:    spectrogram of three notes of the app's "Spinus tristis - Song #1.m4a" (iOS release/5.10.0, Common/Resources/Songs),
             thick strokes so it reads at App Store size
  Photos:    a 2x2 gallery of the owner's four goldfinch photos (master, bark perch, in flight, rear view)
  Videos:    the owner's rear view as a paused frame (render_shots draws the play button and the progress bar)
  Range map: the app's range pack + world_land_50m.bin, drawn as the app's card does, June (tools/range_tile.py)

Usage: python3 tools/make_tiles.py [ios repo] [downloads]   (defaults: ~/Developer/Sobremesa/SmartBirdID/smart_bird_id_ios, ~/Downloads)
Reads the iOS files with `git show origin/release/5.10.0:...`, so the iOS checkout is never switched."""
import os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
import range_tile, spectro_tile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PH = os.path.join(ROOT, 'photos')
REF = 'origin/release/5.10.0'
P = 'SmartBirdID/SmartBirdID/Common/'


def grad(size, top, bot):
    a = np.linspace(0, 1, size)[:, None, None]
    g = (np.array(top, float) * (1 - a) + np.array(bot, float) * a) * np.ones((size, size, 3))
    return Image.fromarray(g.astype('uint8'), 'RGB')


def main(ios, dl):
    tmp = tempfile.mkdtemp()
    def show(path, out):
        with open(out, 'wb') as f:
            subprocess.run(['git', '-C', ios, 'show', f'{REF}:{path}'], stdout=f, check=True)
        return out
    pack = show('_data/birdcore_range_pack/birdcore_range_pack_2026.9.bin', os.path.join(tmp, 'pack.bin'))
    world = show(P + 'Resources/world_land_50m.bin', os.path.join(tmp, 'world.bin'))
    song = show(P + 'Resources/Songs/Spinus tristis/Spinus tristis - Song #1.m4a', os.path.join(tmp, 'song.m4a'))
    wav = os.path.join(tmp, 'song.wav')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', song, '-ac', '1', '-ar', '22050', wav], check=True)
    # Shot 2: the chickadee's first "fee-bee" from the app's bundled Song #1, a wide strip (owner 2026-12-05: show the sound)
    bsong = show(P + 'Resources/Songs/Poecile atricapillus/Poecile atricapillus - Song #1.m4a', os.path.join(tmp, 'bkc.m4a'))
    bwav = os.path.join(tmp, 'bkc.wav')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', bsong, '-ac', '1', '-ar', '22050', bwav], check=True)
    spectro_tile.draw(bwav, os.path.join(PH, 'spec-bkcchi.png'), 2000, t0=.15, t1=1.32, fmin=3250, fmax=4300, aspect=4.2,
                      color=(0x06, 0x4F, 0xC4), bold=15, rng=30, gamma=.5)
    A = 1000 / 720                                   # the picture's shape in a tile (render_shots: tile width x 0.72)
    spectro_tile.draw(wav, os.path.join(PH, 'tile-sound-amegfi.png'), 1000, t0=.245, t1=.64, fmin=2000, fmax=6200, aspect=A, color=(0x06, 0x4F, 0xC4), bold=9, rng=30, gamma=.5)
    range_tile.draw(pack, world, 'amegfi', 6, os.path.join(PH, 'tile-range-amegfi.png'), 1200, aspect=A, margin=1.04)

    def cut(name):
        im = Image.open(os.path.join(dl, name)); return im.crop(im.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())

    def on(im, w, h, top, bot, fill=.9, dy=0):
        """A cutout centred on a soft gradient of w x h, scaled to fill `fill` of the tighter side."""
        s_ = min(w * fill / im.width, h * fill / im.height); im = im.resize((round(im.width * s_), round(im.height * s_)), Image.LANCZOS)
        bg = grad(max(w, h), top, bot).resize((w, h)); bg.paste(im, ((w - im.width) // 2, (h - im.height) // 2 + dy), im); return bg

    def cover(im, w, h, top, bot, y=0.0):
        """A cutout scaled to the frame's width (its branch runs off both sides), the window starting at `y` of its height."""
        s_ = w / im.width; im = im.resize((w, round(im.height * s_)), Image.LANCZOS)
        bg = grad(max(w, h), top, bot).resize((w, h)); bg.paste(im, (0, -round(y * im.height)), im); return bg

    # Photos: a 2x2 gallery of the owner's four goldfinch photos
    W_, H_, g = 1000, 720, 10
    cw, chh = (W_ - g) // 2, (H_ - g) // 2
    cells = [on(cut('american-goldfinch-master-8k.png'), cw, chh, (170, 214, 240), (108, 180, 228), 1.0, 10),
             on(cut('american-goldfinch-bark-perch-8k.png'), cw, chh, (196, 222, 170), (120, 160, 98), .96, 8),
             on(cut('american-goldfinch-in-flight-8k.png'), cw, chh, (150, 200, 236), (214, 234, 246), .96),
             cover(cut('american-goldfinch-rear-view-8k.png'), cw, chh, (236, 222, 190), (205, 182, 140), -.05)]
    sheet = Image.new('RGB', (W_, H_), 'white')
    for i, c in enumerate(cells):
        sheet.paste(c, ((i % 2) * (cw + g), (i // 2) * (chh + g)))
    sheet.save(os.path.join(PH, 'tile-photo-amegfi.png'))
    # Videos: the rear view as a paused frame (render_shots draws the play button and the progress bar)
    cover(cut('american-goldfinch-rear-view-8k.png'), W_, H_, (205, 228, 190), (140, 178, 120), -.05).save(os.path.join(PH, 'tile-video-amegfi.png'))
    # Shot 8: one bird's community catalog, the owner's four goldfinch photos as portrait tiles, 1 : 1.4 (owner 2026-12-05:
    # bigger grid). Perched birds stand on the tile's bottom edge; the flying and the master bird are centred.
    S, SH = 1100, 1540

    def floor(im, w, h, top, bot, z=1.0):
        """A cutout scaled to `z` x the frame's width, centred, standing on its bottom edge (its perch runs off the bottom)."""
        s_ = w * z / im.width; im = im.resize((round(im.width * s_), round(im.height * s_)), Image.LANCZOS)
        bg = grad(max(w, h), top, bot).resize((w, h)); bg.paste(im, ((w - im.width) // 2, h - im.height + 6), im); return bg
    on(cut('american-goldfinch-in-flight-8k.png'), S, SH, (150, 200, 236), (214, 234, 246), .98).save(os.path.join(PH, 'cat-amegfi-flight.png'))
    floor(cut('american-goldfinch-bark-perch-8k.png'), S, SH, (196, 222, 170), (120, 160, 98)).save(os.path.join(PH, 'cat-amegfi-bark.png'))
    floor(cut('american-goldfinch-rear-view-8k.png'), S, SH, (236, 222, 190), (205, 182, 140), 1.04).save(os.path.join(PH, 'cat-amegfi-rear.png'))
    on(cut('american-goldfinch-master-8k.png'), S, SH, (170, 214, 240), (108, 180, 228), 1.3, 40).save(os.path.join(PH, 'cat-amegfi-master.png'))
    # Square versions for frames where the tiles come out square (iPad, Duo): cropping the tall ones there cuts heads off
    on(cut('american-goldfinch-in-flight-8k.png'), S, S, (150, 200, 236), (214, 234, 246), .98).save(os.path.join(PH, 'cat-amegfi-flight-sq.png'))
    on(cut('american-goldfinch-bark-perch-8k.png'), S, S, (196, 222, 170), (120, 160, 98), 1.0, 30).save(os.path.join(PH, 'cat-amegfi-bark-sq.png'))
    cover(cut('american-goldfinch-rear-view-8k.png'), S, S, (236, 222, 190), (205, 182, 140), .02).save(os.path.join(PH, 'cat-amegfi-rear-sq.png'))
    on(cut('american-goldfinch-master-8k.png'), S, S, (170, 214, 240), (108, 180, 228), 1.05, 40).save(os.path.join(PH, 'cat-amegfi-master-sq.png'))
    # Shot 10 mock-up only (not approved): the goldfinch in flight for the home screen
    fl = cut('american-goldfinch-in-flight-8k.png'); fl.resize((2400, round(fl.height * 2400 / fl.width)), Image.LANCZOS).save(os.path.join(PH, 'fly-amegfi.png'))
    print('tiles written to', PH)


if __name__ == '__main__':
    a = sys.argv[1:]
    main(a[0] if a else os.path.expanduser('~/Developer/Sobremesa/SmartBirdID/smart_bird_id_ios'),
         a[1] if len(a) > 1 else os.path.expanduser('~/Downloads'))
