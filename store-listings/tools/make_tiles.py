"""Build shot 4's tile pictures into photos/ (gitignored). Sources are the app's own files and the owner's photos.

  Sounds:    spectrogram of the app's "Spinus tristis - Song #1.m4a" (iOS release/5.10.0, Common/Resources/Songs)
  Photos:    the owner's american-goldfinch-bark-perch-8k.png (head and body), on a soft green
  Videos:    the owner's american-goldfinch-in-flight-8k.png, on a sky gradient (the play button is drawn by render_shots)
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
    spectro_tile.draw(wav, os.path.join(PH, 'tile-sound-amegfi.png'), 900)
    range_tile.draw(pack, world, 'amegfi', 6, os.path.join(PH, 'tile-range-amegfi.png'), 1200)
    im = Image.open(os.path.join(dl, 'american-goldfinch-bark-perch-8k.png')); W, H = im.size
    c = im.crop((0, int(H * .02), int(W * .80), int(H * .02) + int(W * .80))).resize((900, 900), Image.LANCZOS)
    bg = grad(900, (196, 222, 170), (120, 160, 98)).filter(ImageFilter.GaussianBlur(20)); bg.paste(c, (0, 0), c)
    bg.save(os.path.join(PH, 'tile-photo-amegfi.png'))
    im = Image.open(os.path.join(dl, 'american-goldfinch-in-flight-8k.png')); im = im.crop(im.getchannel('A').getbbox())
    s = 900 / max(im.size) * .98; im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    bg = grad(900, (150, 200, 236), (214, 234, 246)); bg.paste(im, ((900 - im.width) // 2, (900 - im.height) // 2 + 30), im)
    bg.save(os.path.join(PH, 'tile-video-amegfi.png'))
    print('tiles written to', PH)


if __name__ == '__main__':
    a = sys.argv[1:]
    main(a[0] if a else os.path.expanduser('~/Developer/Sobremesa/SmartBirdID/smart_bird_id_ios'),
         a[1] if len(a) > 1 else os.path.expanduser('~/Downloads'))
