"""Draw a species' range map the way the iOS app's card does (RangeMap.swift, release/5.10.0): Web Mercator, ocean
#DCE9EF, Natural Earth land #F6F4EF with coast #B9C4C9, the species' res-4 cells in green #0CA948 (this month at alpha
0xC8, other months at 0x55). Inputs are the app's own files: the range pack and world_land_50m.bin.

Usage: python3 tools/range_tile.py <pack.bin> <world_land_50m.bin> <species code> <month 1-12> <out.png> [size]"""
import math, sys
import h3
from PIL import Image, ImageDraw
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from range_pack import RangePack

OCEAN, LAND, COAST, GREEN = (0xDC, 0xE9, 0xEF), (0xF6, 0xF4, 0xEF), (0xB9, 0xC4, 0xC9), (0x0C, 0xA9, 0x48)
MAXLAT = 85.05112878


def mx(lng): return (lng + 180) / 360
def my(lat):
    l = math.radians(max(-MAXLAT, min(MAXLAT, lat)))
    return (1 - math.log(math.tan(l) + 1 / math.cos(l)) / math.pi) / 2


def outline(path):
    b = open(path, 'rb').read(); assert b[:4] == b'SBWO'
    u32 = lambda p: int.from_bytes(b[p:p + 4], 'little')
    p = 10; rings = []
    def varint():
        nonlocal p
        v = s = 0
        while True:
            x = b[p]; p += 1; v |= (x & 0x7f) << s
            if x < 0x80: return v
            s += 7
    for _ in range(u32(6)):
        n = u32(p); p += 4; lng = lat = 0; ring = []
        for _ in range(n):
            z = varint(); lng += (z >> 1) ^ -(z & 1); z = varint(); lat += (z >> 1) ^ -(z & 1)
            ring.append((mx(lng / 100), my(lat / 100)))
        rings.append(ring)
    return rings


def draw(pack, world, code, month, out, size=1200, ss=2, aspect=1.0, margin=1.12):
    cells = RangePack(pack).cells(code)
    polys = []
    for cell, (mask, _) in cells.items():
        b = h3.cell_to_boundary(h3.int_to_str(cell))
        polys.append(([(mx(lng), my(lat)) for lat, lng in b], bool(mask & (1 << (month - 1)))))
    xs = [x for p, _ in polys for x, _ in p]; ys = [y for p, _ in polys for _, y in p]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    span = max(max(xs) - min(xs), (max(ys) - min(ys)) * aspect) * margin   # view width on the range (height = width / aspect)
    x0, y0 = cx - span / 2, cy - span / aspect / 2
    S = size * ss; Sh = round(S / aspect); f = lambda p: ((p[0] - x0) / span * S, (p[1] - y0) / span * S)
    im = Image.new('RGB', (S, Sh), OCEAN); d = ImageDraw.Draw(im)
    for ring in outline(world):
        if max(x for x, _ in ring) < x0 or min(x for x, _ in ring) > x0 + span: continue
        d.polygon([f(p) for p in ring], fill=LAND, outline=COAST, width=max(1, round(1.2 * ss)))
    for strong in (False, True):
        layer = Image.new('RGBA', (S, Sh), (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
        for p, s in polys:
            if s == strong: ld.polygon([f(q) for q in p], fill=GREEN + (255,))
        a = layer.getchannel('A').point(lambda v: round(v * (0xC8 if strong else 0x55) / 255)); layer.putalpha(a)
        im.paste(layer, (0, 0), layer)
    im.resize((size, round(size / aspect)), Image.LANCZOS).save(out)
    return len(cells)


if __name__ == '__main__':
    a = sys.argv
    print(draw(a[1], a[2], a[3], int(a[4]), a[5], int(a[6]) if len(a) > 6 else 1200), 'cells')
