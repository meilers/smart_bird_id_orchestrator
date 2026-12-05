"""Read BirdCore's range pack (format 2), the same file the iOS app ships (_data/birdcore_range_pack/*.bin), and return a
species' res-4 H3 cells, as the species page map draws them (GBIF-placed groups left out). A Python port of the reading
parts of the iOS app's RangePack.swift (release/5.10.0); used only to draw shot 4's range-map tile."""
import struct, zlib, collections


class Reader:
    def __init__(self, b, at=0): self.b, self.at = b, at
    def u8(self): v = self.b[self.at]; self.at += 1; return v
    def u16(self): v = struct.unpack_from('<H', self.b, self.at)[0]; self.at += 2; return v
    def u32(self): v = struct.unpack_from('<I', self.b, self.at)[0]; self.at += 4; return v
    def u64(self): v = struct.unpack_from('<Q', self.b, self.at)[0]; self.at += 8; return v
    def bytes(self, n): v = self.b[self.at:self.at + n]; self.at += n; return v
    def string(self): return self.bytes(self.u8()).decode()
    def varint(self):
        v = shift = 0
        while True:
            b = self.u8(); v |= (b & 0x7f) << shift
            if not b & 0x80: return v
            shift += 7


def inflate(b): return zlib.decompress(b, -15)


class RangePack:
    def __init__(self, path):
        d = self.d = open(path, 'rb').read()
        assert d[:8] in (b'BCRPACK\0', b'BCRPTEST'), 'bad magic'
        r = Reader(d, 8)
        self.version = r.u16(); r.u16()
        self.header = r.u32(); self.tile_res = r.u8(); self.cell_res = r.u8(); r.u16()
        self.n_species, self.n_tiles, self.n_codes = r.u32(), r.u32(), r.u32()
        r.u64(); r.u64(); r.bytes(96)
        self.sec = [(r.u64(), r.u64(), r.u64()) for _ in range(6)]
        self.catalog = r.string(); self.label = r.string()
        v = Reader(d, self.sec[0][0])
        self.statuses = [v.string() for _ in range(v.u8())]
        self.origins = [v.string() for _ in range(v.u8())]
        dr = Reader(d, self.sec[2][0])
        self.directory = [(dr.u64(), dr.u32(), dr.u32(), dr.u32()) for _ in range(self.n_tiles)]
        sp = Reader(inflate(self._sec(1)))
        self.species = [sp.string() for _ in range(self.n_species)]
        ix = Reader(inflate(self._sec(4)))
        self.tile_pos = []
        for _ in range(self.n_species):
            pos = 0; lst = []
            for _ in range(ix.varint()):
                pos += ix.varint(); lst.append(pos)
            self.tile_pos.append(lst)

    def _sec(self, i): o, l, _ = self.sec[i]; return self.d[o:o + l]

    def groups(self, p):
        tile, off, dfl, infl = self.directory[p]
        base = self.sec[3][0] + off
        raw = inflate(self.d[base:base + dfl]); assert len(raw) == infl
        h = Reader(raw); count = h.u32(); lengths = [h.u32() for _ in range(8)]
        starts = [36]
        for l in lengths: starts.append(starts[-1] + l)
        de, co, cd = Reader(raw, starts[0]), Reader(raw, starts[1]), Reader(raw, starts[2])
        out = []; si = 0
        for g in range(count):
            si += de.varint(); code = 0; codes = []
            for _ in range(co.varint()):
                code += cd.varint(); codes.append(code)
            st = raw[starts[6] + g]
            out.append(dict(species=si, codes=codes, mask=raw[starts[3] + g] | raw[starts[4] + g] << 8,
                            status=self.statuses[st & 0x7f], gbif=self.version >= 2 and bool(st & 0x80)))
        return tile, out

    @staticmethod
    def res4_cells(code, tile):
        def digit(c, r): return (c >> (3 * (15 - r))) & 7
        def make(d2, d3, d4):
            return (tile & ~(15 << 52) & ~(0o777 << 33)) | (4 << 52) | ((1 << 33) - 1) | d2 << 39 | d3 << 36 | d4 << 33
        pent_bases = {4, 14, 24, 38, 49, 58, 63, 72, 83, 97, 107, 117}
        pentagon = ((tile >> 45) & 127) in pent_bases and digit(tile, 1) == 0
        ok = lambda prefix, d: not (pentagon and d == 1 and all(x == 0 for x in prefix))
        c = code
        if 57 <= c <= 399: k = c - 57; return [make(k // 49, k // 7 % 7, k % 7)]
        if 8 <= c <= 56:
            k = c - 8; d2, d3 = k // 7, k % 7
            return [make(d2, d3, d4) for d4 in range(7) if ok([d2, d3], d4)]
        if 1 <= c <= 7:
            d2 = c - 1
            return [make(d2, d3, d4) for d3 in range(7) if ok([d2], d3) for d4 in range(7) if ok([d2, d3], d4)]
        return [make(d2, d3, d4) for d2 in range(7) if ok([], d2) for d3 in range(7) if ok([d2], d3)
                for d4 in range(7) if ok([d2, d3], d4)]

    def cells(self, species):
        """{res-4 cell (int): (12-bit month mask, set of statuses)} for a species, GBIF-placed groups left out."""
        i = self.species.index(species); out = collections.defaultdict(lambda: [0, set()])
        for p in self.tile_pos[i]:
            tile, gs = self.groups(p)
            for g in gs:
                if g['species'] != i or g['gbif']: continue
                for code in g['codes']:
                    for cell in self.res4_cells(code, tile):
                        out[cell][0] |= g['mask']; out[cell][1].add(g['status'])
        return dict(out)
