"""A square spectrogram of one of the app's bundled recordings (shot 4's Sounds tile). Blue on white, 1.5-8.5 kHz.
Usage: python3 tools/spectro_tile.py <in.wav (mono)> <out.png> [size]"""
import sys, wave
import numpy as np
from PIL import Image, ImageFilter


def draw(src, out, size=1200, fmin=1500, fmax=8500):
    w = wave.open(src); sr = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
    n, hop = 1024, 96
    win = np.hanning(n)
    frames = np.stack([x[i:i + n] * win for i in range(0, len(x) - n, hop)])
    S = np.abs(np.fft.rfft(frames, axis=1)).T
    f = np.fft.rfftfreq(n, 1 / sr); S = S[(f >= fmin) & (f <= fmax)]
    db = 20 * np.log10(S + 1e-6); db -= db.max()
    v = np.clip((db + 48) / 48, 0, 1) ** 1.1                       # 48 dB range, quiet parts fade to white
    v = v[::-1]                                                     # high frequencies at the top
    blue = np.array([0x0A, 0x84, 0xFF], np.float32)
    img = (255 - v[..., None] * (255 - blue)).astype(np.uint8)
    Image.fromarray(img, "RGB").resize((size, size), Image.LANCZOS).filter(ImageFilter.GaussianBlur(size / 400)).save(out)


if __name__ == '__main__':
    draw(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 1200)
