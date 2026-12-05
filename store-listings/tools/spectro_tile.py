"""A square spectrogram of one of the app's bundled recordings (shot 4's Sounds tile). Deep blue on white, 2-7.5 kHz, a time window.
Usage: python3 tools/spectro_tile.py <in.wav (mono)> <out.png> [size]"""
import sys, wave
import numpy as np
from PIL import Image, ImageFilter


def draw(src, out, size=1200, fmin=2000, fmax=7500, t0=0.0, t1=None, aspect=1.0, color=(0x0A, 0x60, 0xD8), bold=0, rng=40, gamma=1.2):
    w = wave.open(src); sr = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
    x = x[int(t0 * sr):int(t1 * sr) if t1 else None]                   # a few notes only, so each is a bold shape
    n, hop = 512, 24
    win = np.hanning(n)
    frames = np.stack([x[i:i + n] * win for i in range(0, len(x) - n, hop)])
    S = np.abs(np.fft.rfft(frames, axis=1)).T
    f = np.fft.rfftfreq(n, 1 / sr); S = S[(f >= fmin) & (f <= fmax)]
    db = 20 * np.log10(S + 1e-6); db -= db.max()
    v = np.clip((db + rng) / rng, 0, 1) ** gamma                    # rng dB range, quiet parts fade to white
    v = v[::-1]                                                     # high frequencies at the top
    blue = np.array(color, np.float32)
    img = (255 - v[..., None] * (255 - blue)).astype(np.uint8)
    im = Image.fromarray(img, "RGB").resize((size, round(size / aspect)), Image.LANCZOS)
    if bold:                                                        # thicker strokes: a min filter spreads the dark notes
        im = im.filter(ImageFilter.MinFilter(bold))
    im.filter(ImageFilter.GaussianBlur(size / 300)).save(out)


if __name__ == '__main__':
    draw(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 1200)
