"""Renders store screenshots 2-10 from one frame (shot 1 stays in render_shot1.py).
Usage: python3 tools/render_shots.py [shot ...] [--size key ...]  ->  mockups/shotN/na-<size>.png
UI cards are redrawn from the iOS code (facts and file:line in screenshots-plan.md §7). Numbers marked DEMO come from the
Dec 7 Debug capture and are placeholders until then.
"""
import os, sys, subprocess, colorsys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_shot1 import SIZES, ACCENT, IOS_FONT, ANDROID_FONT, CHROME, PH, ROOT, background, BIRD

STICKERS = os.path.expanduser('~/Developer/Sobremesa/SmartBirdID/smart_bird_id_ios/SmartBirdID/SmartBirdID-Stickers/'
                              'SmartBirdID-Stickers-NA/Stickers.xcassets/Sticker Pack.stickerpack')
SERIF = 'ui-serif, "New York", Georgia, serif'


BIRDMEDIA_STICKERS = os.path.expanduser('~/Developer/YellowCardinal/BirdMedia/birdmedia/stickers')


def bm_sticker(code):
    """BirdMedia's final flat-vector sticker, <species_id>_<form_code>.png (read only)."""
    return os.path.join(BIRDMEDIA_STICKERS, f'{code}.png')


def sticker_path(name):
    return os.path.join(STICKERS, f'{name}.sticker', f'{name}.png')


def pastel(path):
    """MyStickersViewController.swift:580-599: the art's most saturated colour, mixed 84% with white."""
    im = Image.open(path).convert('RGBA').resize((80, 80))
    best, best_s = (200, 200, 200), -1
    for r, g, b, a in im.get_flattened_data():
        if a < 200:
            continue
        h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        score = s * (1 - abs(l - .5) * 2)
        if score > best_s:
            best, best_s = (r, g, b), score
    return '#%02x%02x%02x' % tuple(round(c * .16 + 255 * .84) for c in best)


SKY = ('#0243B5', '#0A84FF')  # Profile v3 tier "sky", levels 10-19 (ProfileV3Delight.swift:26-44)
SINGER = 'na-singer-black-capped-chickadee.webp'
import shot_text
LANG = None          # None = the English mockups; a locale = production words from shot_text.py
HS_SCALE = {}        # size key -> one headline scale shared by every shot of a language


# ---------- ONE card for every shot (owner 2026-12-03: "the cards are not consistent") ----------
# Same box, same height, same type, same layout on every shot:
#   [visual 200pt]  Title (bold) / Subtitle      then one full-width pill.
# Only the visual, the words and the pill colour change. Words are the app's own strings (file refs in screenshots-plan §9).
BLUE, GREEN = '#0A84FF', '#28A745'
SONG = '#2E7D32'   # voctype_display.json palette['song']


def ring_visual(k, level=12, progress=.82):
    st = 22 * k
    return (f'<div style="position:relative;width:100%;height:100%;background:#fff">'
            f'<div style="position:absolute;inset:0;border-radius:50%;background:conic-gradient({SKY[0]} 0turn,{SKY[1]} {progress}turn,'
            f'#E5E5EA {progress}turn);-webkit-mask:radial-gradient(farthest-side,transparent calc(100% - {st}px),#000 calc(100% - {st}px))"></div>'
            f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-weight:800;'
            f'font-size:{88*k}px;color:#000">{level}</div></div>')


CARDS = {  # shot: (name, tag, tag colour). Facts only: no buttons anywhere (owner 2026-12-03).
    3: ('Blue Jay', 'New species', BLUE, 'check'),   # check after the name = saved (SoundIDv2View.swift:1326)
    31: ('Blue Jay', 'Photos · Sounds · Range map', BLUE),    # PPO variant B: bird page sections   # saved.progress.lifeList; 85 = DEMO until Dec 7
    1: ('Northern Cardinal', 'Adult male', BLUE),
    2: ('Black-capped Chickadee', 'Fee-bee song', SONG),   # the app's sound-type pill (voctype.fee-bee_song); song colour #2E7D32 (voctype_display.json palette)
    6: ('Level 17', '205 XP to level 18', BLUE),          # profileV3.level + xpToNext; Android 3.17.0 demo capture 2026-12-04
    4: ('American Goldfinch', 'Sounds · Photos · Videos', BLUE),   # the bird page's three buttons
    5: ('American Robin', 'Backyard birds near you', BLUE),        # garden.title (NA: backyard)
    7: ('Cedar Waxwing', 'Correct!', GREEN),                       # photoQuiz.question.feedback.correct
    8: ('American Goldfinch', 'From the community', BLUE),       # the bird's name + catalog.section.community; the Featured pill is on the tile only (owner 2026-12-05)
    9: ('Great Horned Owl', 'Collected', BLUE),
}


XP_FILLED = False      # owner chose the tinted tag (same style as cards 1 and 2), 2026-12-03; True = the app's filled XP chip
TILE_BIRD_W, TILE_BIRD_X, TILE_W = 1.35, .34, .29   # shot 4 tiles: bird width and body position (x frame), tile size cap (x frame)
TILE_ICONS = {   # simple line icons in the accent blue (SF Symbols-like): speaker, photo, play, map
    'sounds': '<path d="M4 9v6h4l5 4V5L8 9z"/><path d="M16.5 8.5a5 5 0 0 1 0 7"/><path d="M19.5 5.5a9 9 0 0 1 0 13"/>',
    'photos': '<rect x="3" y="4" width="18" height="16" rx="2.5"/><circle cx="8.5" cy="9.5" r="1.8"/><path d="M21 16l-5.5-5.5L5 20"/>',
    'videos': '<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M10 9l5 3-5 3z"/>',
    'range': '<path d="M9 4L3 6.5v13.5l6-2.5 6 2.5 6-2.5V4l-6 2.5z"/><path d="M9 4v13.5"/><path d="M15 6.5V20"/>',
}
TAG_PX = 64            # card tag size at k=1; was 46, owner "bigger tags" 2026-12-03


CARD_SCALE = {}      # size key -> (name scale, tag scale) shared by every card of a language (owner 2026-12-05: match sizes)
CARD_FIT = {}        # (shot, size key) -> (name fit, tag fit), filled by measure()


def std_card(n, k, font, notag=False, key=None):
    ns, ts = CARD_SCALE.get(key, (1, 1))
    name, tag, col, *extra = CARDS[n]
    if LANG:
        name, tag = shot_text.cards_all(LANG)[n]
    if n == 8 and SHARE8:                     # the award itself on the card: star.fill + Featured, in the badge's gold
        d = TAG_PX * k * .95; col = '#B07A00'
        tag = (f'<svg style="display:inline-block;vertical-align:-{d*.1:.0f}px;margin-right:{14*k:.0f}px" width="{d:.0f}" height="{d:.0f}" '
               f'viewBox="0 0 24 24"><path d="{STAR_PATH}" fill="#EDB321"/></svg>' + shot_text.TEXT[LANG or 'en-US']['featured'])
    if 'check' in extra:                      # checkmark.circle.fill after the name, as the app shows a saved bird
        d = 78 * k
        name += (f'<svg style="display:inline-block;vertical-align:-{d*.12:.0f}px;margin-left:{22*k}px" width="{d:.0f}" height="{d:.0f}" '
                 f'viewBox="0 0 24 24"><circle cx="12" cy="12" r="12" fill="#0CA948"/><path d="M6.8 12.4l3.4 3.4 7-7.4" stroke="#fff" '
                 f'stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    r, g, b_ = int(col[1:3], 16), int(col[3:5], 16), int(col[5:7], 16)
    xp = n == 3 and shot_text.XP_TAG and XP_FILLED   # filled = the app's XP chip; else the cards' usual tinted tag
    tagbg = ('linear-gradient(135deg,#0CA948,#0A84FF);color:#fff;box-shadow:0 ' + f'{6*k:.0f}px {16*k:.0f}px rgba(0,0,0,.18)'   # the app's XP chip (PV3Tier.flight)
             if xp else f'rgba({r},{g},{b_},.13)')
    return f"""<style>
.ct{{font:800 {96*k*ns}px/1.05 {font};color:#000;letter-spacing:-.015em;white-space:nowrap}}
.tg{{display:inline-block;white-space:nowrap;margin-top:{22*k}px;font:700 {TAG_PX*k*ts}px/1 {font};color:{col};background:{tagbg};
  border-radius:{60*k}px;padding:{18*k}px {34*k}px}}
</style><div class="ct">{name}</div>{'' if notag else f'<div class="tg">{tag}</div>'}{lvl_bar(k) if n == 6 and 6 in MOCK else ''}
<script>(function(){{var t=document.querySelector('.ct'),w=t.parentNode.clientWidth-{120*k},f=w/t.scrollWidth*{ns},s=Math.min(1,w/t.scrollWidth);
if(s<1)t.style.fontSize=({96*k*ns}*s)+'px';var gf=1;
var g=document.querySelector('.tg');if(g){{var gw=g.parentNode.clientWidth-{120*k},gs=Math.min(1,gw/g.scrollWidth);gf=gw/g.scrollWidth*{ts};
if(gs<1)g.style.fontSize=({TAG_PX*k*ts}*gs)+'px';}}document.body.setAttribute('data-card',f+' '+gf);}})();</script>"""


def lvl_bar(k):
    """Shot 6 mock: the level bar, 295 of level 17's 500 XP (6,045 / 6,250 XP; +500 per level past 10), in the XP chip's colours."""
    return (f'<div style="margin-top:{30*k:.0f}px;height:{30*k:.0f}px;border-radius:{15*k:.0f}px;background:rgba(0,0,0,.08);overflow:hidden">'
            f'<div style="width:59%;height:100%;border-radius:{15*k:.0f}px;background:linear-gradient(90deg,#0CA948,#0A84FF)"></div></div>')


def card_h(k):
    return (2 * 56 + 96 * 1.05 + 22 + 36 + TAG_PX) * k


STICKERS9 = [('baleag_adult_male', 'eagle', 7, .27),        # back: its right part (head) shows
             ('wooduc_adult_male_breeding', 'wooduck', 3, .02),
             ('grhowl_adult_male', 'owl', -3, -.27)]      # front, whole: a hand of cards, heads all visible
CAT8 = ('fly-amegfi.png', ('cat-amegfi-bark-sq.png', 'cat-amegfi-master-sq.png', 'cat-amegfi-rear-sq.png'))   # shot 8: hero, 3 squares
PREFIX = 'na'        # file names of the working pages (mockups/shotN/<PREFIX>-<size>...): 'eu' for render_eu.py


def sticker_fan(key, c):
    """Shot 9. Three big sticker cards from My Stickers, fanned. No cardinal (it's shot 1's bird)."""
    W, H, m, k = c['W'], c['H'], c['m'], c['k']
    font = c['font']
    t = shot_text.TEXT[LANG or 'en-US']
    # BirdMedia's final stickers (owner 2026-12-05: the iMessage pack is out of date), and not only songbirds:
    # an eagle, an owl and a duck (owner: no owls, birds of prey or non-songbirds were shown)
    picks = [(bm_sticker(code), t[word], rot, off) for code, word, rot, off in STICKERS9]   # back to front
    top, bottom = c['ht'] + 2 * c['hs'] * 1.25 + 90 * k, H - c['cb'] - card_h(k) - 60 * k
    chh = round(min((bottom - top) * .92, W * .575 * 1.45))   # owner 2026-12-05: cards ~15% bigger (were .80 / .50)
    cw = round(chh / 1.45)
    fit = (W - 80 * k) / (1.54 + 1.45 * (.122 + .052) / 2)              # the whole fan (offsets ±.27, 7° and 3° tilts) inside the frame
    if cw > fit: cw = round(fit); chh = round(cw * 1.45)
    cy = round((top + bottom) / 2 + 80 * k)
    out = [f"""<style>.fc{{position:absolute;width:{cw}px;height:{chh}px;border-radius:{cw*.11}px;
  box-shadow:0 {30*k}px {70*k}px rgba(0,0,0,.35)}}
.fc b{{position:absolute;top:{cw*.07}px;left:4%;right:4%;text-align:center;font:700 {cw*.075}px/1.1 {font};color:#000}}
.fc img{{position:absolute;left:6%;width:88%;bottom:9%;height:72%;object-fit:contain}}</style>"""]
    for n_, (f, name, rot, off) in enumerate(picks):
        p = f if os.path.isabs(f) else sticker_path(f)
        x = W / 2 - cw / 2 + off * cw
        y = cy - chh / 2 - (2 - n_) * 120 * k                                # the back cards sit a little higher
        front = n_ == len(picks) - 1
        bx = '' if front else 'text-align:right;left:auto;right:7%'            # back cards: names on the visible side
        out.append(f'<div class="fc" style="left:{x}px;top:{y}px;transform:rotate({rot}deg);background:{pastel(p)}">'
                   f'<b style="{bx}">{name}</b><img src="file://{p}"></div>')
    return ''.join(out)


QUIZ_POS = (0, 3, 1, 2)    # grid slots (row-major) for answers 0..3: the right one first, top-left


def quiz_h(k):
    return (2 * 50 + 38 * 1.2 + 16 + 24 + 66 * 1.1 + 34 + 2 * 150 + 26) * k   # + the quiz chip


def quiz_panel(key, c):
    """Shot 7. The app's quiz: its question and four answers, the right one green with a tick (owner idea 2026-12-05)."""
    W, H, m, k = c['W'], c['H'], c['m'], c['k']
    q, ans = (shot_text.QUIZ_HAWK if HAWK7 else shot_text.QUIZ)[LANG or 'en-US']
    chip = shot_text.QUIZ_CHIP[LANG or 'en-US']
    if key.startswith('play'):                 # Android's own quiz words (shot_text.QUIZ_CHIP_PLAY)
        chip = shot_text.QUIZ_CHIP_PLAY[LANG or 'en-US']; q = shot_text.QUIZ_Q_PLAY[LANG or 'en-US']
    pw = c['cw'] or (W - 2 * m); font = c['font'].replace('"', "'")
    tick = (f'<svg width="{54*k:.0f}" height="{54*k:.0f}" viewBox="0 0 24 24" style="flex:none"><circle cx="12" cy="12" r="12" fill="#fff"/>'
            f'<path d="M6.8 12.4l3.4 3.4 7-7.4" stroke="#0CA948" stroke-width="2.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    cells = [''] * 4
    for i, a in enumerate(ans):
        ok = i == 0
        st = ('background:#0CA948;color:#fff;box-shadow:0 ' + f'{10*k:.0f}px {24*k:.0f}px rgba(12,169,72,.35)') if ok else 'background:#F2F2F7;color:#1C1C1E'
        cells[QUIZ_POS[i]] = (f'<div style="{st};border-radius:{34*k:.0f}px;height:{150*k:.0f}px;display:flex;align-items:center;justify-content:center;'
                              f'gap:{16*k:.0f}px;padding:0 {24*k:.0f}px;box-sizing:border-box;font:{800 if ok else 700} {46*k:.0f}px/1.05 {font};'
                              f'text-align:center;letter-spacing:-.01em">{tick if ok else ""}<span>{a}</span></div>')
    return (f'<div style="position:absolute;left:{m}px;width:{pw}px;bottom:{c["cb"]}px;box-sizing:border-box;background:#fff;'
            f'border-radius:{60*k:.0f}px;padding:{50*k:.0f}px;box-shadow:0 {30*k:.0f}px {80*k:.0f}px rgba(0,0,0,.35)">'
            f'<div style="display:inline-block;margin-bottom:{24*k:.0f}px;padding:{8*k:.0f}px {22*k:.0f}px;border-radius:{30*k:.0f}px;'
            f'background:rgba(10,132,255,.12);color:#0A6FD6;font:700 {38*k:.0f}px/1.2 {font};white-space:nowrap">{chip}</div>'
            f'<div style="font:800 {66*k:.0f}px/1.1 {font};color:#000;letter-spacing:-.015em;margin-bottom:{34*k:.0f}px">{q}</div>'
            f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:{26*k:.0f}px">{"".join(cells)}</div></div>')


def photo_pending(key, c, label):
    """Placeholder where a not-yet-bought photo goes. Never ships."""
    W, H, k = c['W'], c['H'], c['k']
    ink = 'rgba(0,0,0,.45)' if c.get('light') else 'rgba(255,255,255,.6)'
    top = c['ht'] + 2 * c['hs'] * 1.25 + 90 * k; bottom = H - c['cb'] - card_h(k) - 60 * k
    return (f'<div style="position:absolute;left:{W*.18}px;right:{W*.18}px;top:{top}px;height:{bottom-top}px;border:{6*k}px dashed '
            f'{ink};border-radius:{40*k}px;display:flex;align-items:center;justify-content:center;text-align:center;'
            f'color:{ink};font-weight:700;font-size:{56*k}px">PHOTO TO BUY<br>{label}</div>')


STAR_PATH = 'M12 2.6l2.9 5.9 6.5.95-4.7 4.6 1.1 6.5L12 17.5l-5.8 3.05 1.1-6.5-4.7-4.6 6.5-.95z'


def featured_pill(k, size):
    """The app's Featured badge (CatalogLevelBadge, CatalogLevel.swift:236-242): white star.fill + "Featured" on a gold
    #EDB321 capsule. Featured is the only award a screenshot shows: "Medal" is retired after 5.10.0 (orchestrator, 2026-12-05)."""
    label = shot_text.TEXT[LANG or 'en-US']['featured']
    return (f'<div style="position:absolute;right:{20*k:.0f}px;top:{20*k:.0f}px;display:flex;align-items:center;gap:{size*.28:.0f}px;'
            f'padding:{size*.36:.0f}px {size*.62:.0f}px;border-radius:{size*2:.0f}px;background:#EDB321;color:#fff;font-weight:700;'
            f'font-size:{size:.0f}px;line-height:1;box-shadow:0 {4*k:.0f}px {12*k:.0f}px rgba(0,0,0,.25)">'
            f'<svg viewBox="0 0 24 24" width="{size*1.05:.0f}" height="{size*1.05:.0f}"><path d="{STAR_PATH}" fill="#fff"/></svg>{label}</div>')


def catalog_tiles(key, c):
    """Shot 8. The bird page's community grid (feature/n5-bird-catalog): photo tiles, the first one with the app's
    Featured pill (featured items come first). No medal badges (orchestrator 2026-12-05). Tiles use OUR licensed photos."""
    W, H, m, k = c['W'], c['H'], c['m'], c['k']
    top = c['ht'] + 2 * c['hs'] * 1.1 + 70 * k; bottom = H - c['cb'] - card_h(k) - 70 * k
    gap = 28 * k; aw = W - 2 * m; ah = bottom - top
    bw = min(aw * .6, ah * .9); sw = min(aw - bw - gap, (ah - gap) / 2)   # one big tile left, two small right
    th = max(bw * 1.05, 2 * sw + gap) if bw * 1.05 < ah else ah
    bw = min(bw, th / 1.05); x0 = (W - (bw + gap + sw)) / 2; y0 = top + (ah - th) / 2
    sh_ = 2 * sw + gap
    if 8 in MOCK:                               # mock: one bird's catalog (the app's grid is per species), the owner's four goldfinch photos, 2x2
        top -= 30 * k; bottom += 30 * k; ah = bottom - top   # bigger grid (owner 2026-12-05)
        if SHARE8:                              # mock: the featured photo as a big hero, the other three in a row below (owner 2026-12-05)
            sm = (aw - 2 * gap) / 3; hh = min(ah - gap - sm, aw * 1.1); y0 = top + (ah - hh - gap - sm) / 2; x0 = m
            shade = f'box-shadow:0 {24*k:.0f}px {60*k:.0f}px rgba(0,0,0,.30)'
            out = [f'<div style="position:absolute;left:{x0:.0f}px;top:{y0:.0f}px;width:{aw:.0f}px;height:{hh:.0f}px;border-radius:{48*k:.0f}px;'
                   f'overflow:hidden;{shade};background:linear-gradient(180deg,#96C8EC,#D6EAF6)">'
                   f'<img src="../../photos/{CAT8[0]}" style="position:absolute;left:5%;top:8%;width:90%;height:84%;object-fit:contain">'
                   + featured_pill(k, max(aw * .05, 48 * k)) + '</div>']
            for i, img in enumerate(CAT8[1]):
                out.append(f'<div style="position:absolute;left:{x0 + i * (sm + gap):.0f}px;top:{y0 + hh + gap:.0f}px;width:{sm:.0f}px;height:{sm:.0f}px;'
                           f'border-radius:{36*k:.0f}px;overflow:hidden;{shade}"><img src="../../photos/{img}" style="width:100%;height:100%;object-fit:cover"></div>')
            return ''.join(out)
        sz = min((aw - gap) / 2, (ah - gap) / 2); sh_ = min(sz * 1.4, (ah - gap) / 2)   # portrait tiles (1 : 1.4, as make_tiles cuts them) where the frame is tall
        x0 = (W - 2 * sz - gap) / 2; y0 = top + (ah - 2 * sh_ - gap) / 2
        cells = [('cat-amegfi-flight.png', 0, 0, True), ('cat-amegfi-bark.png', 1, 0, False), ('cat-amegfi-master.png', 0, 1, False), ('cat-amegfi-rear.png', 1, 1, False)]
        if sh_ < sz * 1.2:                      # square-ish tiles (iPad, Duo): the square photos, so no head is cropped
            cells = [(i.replace('.png', '-sq.png'), cx, cy, f) for i, cx, cy, f in cells]
        out = []
        for img, cx, cy, feat in cells:
            x, y = x0 + cx * (sz + gap), y0 + cy * (sh_ + gap)
            out.append(f'<div style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{sz:.0f}px;height:{sh_:.0f}px;border-radius:{40*k:.0f}px;'
                       f'overflow:hidden;box-shadow:0 {24*k:.0f}px {60*k:.0f}px rgba(0,0,0,.30)"><img src="../../photos/{img}" style="width:100%;height:100%;object-fit:cover">'
                       + (featured_pill(k, max(40 * k, sz * .065)) if feat else '') + '</div>')
        return ''.join(out)
    tiles = [('na-hero-northern-cardinal.webp', x0, y0, bw, th, (.5, .45)),
             ('na-singer-black-capped-chickadee.webp', x0 + bw + gap, y0 + (th - sh_) / 2, sw, sw, (.5, .5)),
             ('na-life-blue-jay.webp', x0 + bw + gap, y0 + (th - sh_) / 2 + sw + gap, sw, sw, (.44, .45))]
    out = []
    for img, x, y, w, h, (fx, fy) in tiles:
        md = max(70 * k, w * .16)
        out.append(f'<div style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;border-radius:{36*k:.0f}px;'
                   f'overflow:hidden;box-shadow:0 {24*k:.0f}px {60*k:.0f}px rgba(0,0,0,.30);background:linear-gradient(160deg,#9DB89A,#4E6B4A)">'
                   f'<div style="position:absolute;inset:-{30*k:.0f}px;background:url(../../photos/na-bg-woodland.png) center/cover;filter:blur({14*k:.0f}px)"></div>'
                   f'<img src="../../photos/{img}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{fx*100:.0f}% {fy*100:.0f}%">'
                   f'</div>')
    return ''.join(out)


ICON = os.path.expanduser('~/Developer/Sobremesa/SmartBirdID/smart_bird_id_ios/_orchestrator/brand/smartbirdid.png')
GLYPH = {  # simple stand-ins for SF Symbols mic.fill / camera.fill / text.bubble.fill / plus
    'sound': '<rect x="9" y="2.5" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0" fill="none" stroke-width="2" stroke-linecap="round"/><path d="M12 17.5V21" stroke-width="2" stroke-linecap="round"/>',
    'photo': '<path fill-rule="evenodd" d="M8.5 5l1.5-2h4l1.5 2H19a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2zM12 8.4a3.6 3.6 0 1 0 0 7.2a3.6 3.6 0 1 0 0-7.2z"/>',
    'describe': '<path d="M4 4h16a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-9l-5 4v-4H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><path d="M7 9h10M7 12.5h7" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/>',
    'add': '<path d="M12 5v14M5 12h14" fill="none" stroke-width="2.6" stroke-linecap="round"/>',
}


def identify_widget(key, c):
    """Shot 10. The Identify widget (IdentifyWidgetViews.swift): header [icon] "Identify a bird" ... [+]; three equal tiles,
    mic on pale mint (sbiGreen), camera on neutral, bubble on pale blue (sbiElectricBlue), one label style."""
    W, H, m, k = c['W'], c['H'], c['m'], c['k']
    t = shot_text.TEXT[LANG or 'en-US']; font = c['font'].replace('"', "'")   # inline style="..." needs single quotes
    top = c['ht'] + 2 * c['hs'] * 1.1 + 60 * k; bottom = H - c['cb']
    ww = min(W - 2 * m, (bottom - top) * 1.2); wh = ww / 2.14            # systemMedium proportions
    cs = ww * .26                                                          # the two iOS 18 Controls below it
    blk = wh if not CONTROLS10 else wh + 90 * k + cs + 150 * k     # no Controls: the widget alone, centred
    x0 = (W - ww) / 2; y0 = top + (bottom - top - blk) / 2
    if 10 in MOCK: y0 = top + 30 * k             # mock: widget and controls at the top of a home screen, the wallpaper's bird below
    u = ww / 338                                                          # 1 widget point
    pad, gap = 16 * u, 10 * u
    tw = (ww - 2 * pad - 2 * gap) / 3; th = wh - 2 * pad - 30 * u - 10 * u
    def svg(name, col, size):
        return (f'<svg viewBox="0 0 24 24" width="{size:.0f}" height="{size:.0f}" fill="{col}" stroke="{col}" stroke-width="0">'
                f'{GLYPH[name]}</svg>')
    tiles = ''
    for i, (name, fill, col) in enumerate((('sound', 'rgba(12,169,72,.14)', '#0CA948'), ('photo', '#EEEEF2', '#1C1C1E'),
                                           ('describe', 'rgba(10,132,255,.14)', '#0A84FF'))):
        tiles += (f'<div style="position:absolute;left:{pad + i*(tw+gap):.0f}px;top:{pad + 40*u:.0f}px;width:{tw:.0f}px;height:{th:.0f}px;'
                  f'border-radius:{16*u:.0f}px;background:{fill};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:{6*u:.0f}px">'
                  f'{svg(name, col, 34*u)}<div style="font:600 {13.5*u:.1f}px {font};color:#1C1C1E;white-space:nowrap">{t["w_" + name]}</div></div>')
    # a tap on the Sound tile (owner 2026-12-05: shows the headline's "one tap"): a green ring and a soft glow around the mic, clear of its label
    tx, ty = pad + tw / 2, pad + 40 * u + (th - 56 * u) / 2 + 17 * u     # the mic's centre (34u icon, 6u gap, label)
    tap = ''.join(f'<div style="position:absolute;left:{tx - r:.0f}px;top:{ty - r:.0f}px;width:{2*r:.0f}px;height:{2*r:.0f}px;border-radius:50%;'
                  f'border:{2.6*u:.1f}px solid rgba(12,169,72,{a_});box-sizing:border-box;{bg}"></div>'
                  for r, a_, bg in ((21 * u, .70, 'background:rgba(12,169,72,.12)'),))
    tap = (f'<div style="position:absolute;left:{tx - 44*u:.0f}px;top:{ty - 44*u:.0f}px;width:{88*u:.0f}px;height:{88*u:.0f}px;border-radius:50%;'
           f'background:radial-gradient(circle,rgba(12,169,72,.22) 0%,rgba(12,169,72,.10) 45%,rgba(12,169,72,0) 70%)"></div>') + tap
    head = (f'<img src="file://{ICON}" style="position:absolute;left:{pad:.0f}px;top:{pad:.0f}px;width:{26*u:.0f}px;height:{26*u:.0f}px;border-radius:{6*u:.0f}px">'
            f'<div style="position:absolute;left:{pad + 34*u:.0f}px;top:{pad:.0f}px;line-height:{26*u:.0f}px;font:700 {16*u:.1f}px {font};color:#1C1C1E;white-space:nowrap">{t["w_head"]}</div>'
            f'<div style="position:absolute;right:{pad:.0f}px;top:{pad:.0f}px;width:{26*u:.0f}px;height:{26*u:.0f}px;border-radius:50%;background:#EEEEF2;'
            f'display:flex;align-items:center;justify-content:center">{svg("add", "#1C1C1E", 16*u)}</div>')
    ctl = ''
    for i, (name, lab, col) in ([] if not CONTROLS10 else enumerate((('sound', t['c_sound'], '#0CA948'), ('photo', t['c_photo'], '#0A84FF')))):
        cx = W / 2 + (i - .5) * (cs + ww * .22) - cs / 2; cy = y0 + wh + 90 * k
        ctl += (f'<div style="position:absolute;left:{cx:.0f}px;top:{cy:.0f}px;width:{cs:.0f}px;height:{cs:.0f}px;border-radius:50%;'
                f'background:{"rgba(0,0,0,.32)" if 10 in MOCK else "rgba(255,255,255,.18)"};backdrop-filter:blur(20px);display:flex;align-items:center;justify-content:center;'
                f'box-shadow:0 {20*k:.0f}px {60*k:.0f}px rgba(0,0,0,.45)">{svg(name, "#fff", cs*.42)}</div>'
                f'<div style="position:absolute;left:{cx - cs*.4:.0f}px;width:{cs*1.8:.0f}px;top:{cy + cs + 26*k:.0f}px;text-align:center;'
                f'font:600 {44*k:.0f}px/1.15 {font};color:#fff;text-shadow:0 {2*k:.0f}px {10*k:.0f}px rgba(0,0,0,{.55 if 10 in MOCK else 0})">{lab}</div>')
    bird = ''
    if 10 in MOCK:                               # mock: the owner's goldfinch in flight fills the home screen below the controls
        bt = y0 + wh + 90 * k + cs + 26 * k + 120 * k; bw_ = min(W * .98, (H - bt - 40 * k) * 2400 / 1581)
        bird = (f'<img src="../../photos/fly-amegfi.png" style="position:absolute;left:{(W - bw_) / 2:.0f}px;top:{bt:.0f}px;width:{bw_:.0f}px;'
                f'filter:drop-shadow(0 {30*k:.0f}px {50*k:.0f}px rgba(0,40,80,.25))">')
    return bird + (f'<div style="position:absolute;left:{x0:.0f}px;top:{y0:.0f}px;width:{ww:.0f}px;height:{wh:.0f}px;border-radius:{22*u:.0f}px;'
            f'background:#fff;box-shadow:0 {30*k:.0f}px {90*k:.0f}px rgba(0,0,0,.55)">{head}{tiles}{tap}</div>{ctl}')


CORNERS = True
SPECTRO2 = False     # owner 2026-12-05: the spectrogram strip on shot 2 read as two stray strokes; off
CONTROLS10 = False   # owner 2026-12-05: no Sound ID / Photo ID Controls under the widget (they read as stray buttons out of context)
SHARE8 = True   # owner 2026-12-05: shot 8 sells getting featured: "Share your best shots", the featured photo as a big hero
MOCK = {6, 8}   # owner 2026-12-05: shot 6's level bar and shot 8's one-bird catalog are in; 10 (home screen) stays a mock-up
# Clean colour backgrounds (owner 2026-12-03: birds don't pop on the shared olive photo). Set BG_MODE='color' to use them.
# (centre, edge) per shot: the hue opposite the bird, light behind it, deeper at the edges.
BG_MODE = 'color'      # owner chose colour 2026-12-03; None = old woodland photo
# Light variant for the pale birds (owner 2026-12-03: chickadee and jay still felt dark). LIGHT=True uses it.
# centre, edge, headline-band colour (r,g,b), bird brightness. No vignette, no bottom darkening; waves in the accent blue.
LIGHT = True           # owner chose brighter shots 2 and 3, 2026-12-03
DARK_HEAD = True       # owner chose dark headlines on the light shots, 2026-12-03
DARK_INK, DARK_ACCENT = '#1C1C1E', '#0A72C2'   # near-black; a deeper brand blue that reads on cream
HEAD2 = True   # owner 2026-12-05: headlines 25% bigger (one shared size per language), new lines for shots 1, 2, 4, 5, 7, and on
if HEAD2:      # the light backgrounds a deeper shade of the sky blue (the old blue measured 2.2-3.4 contrast there)
    DARK_ACCENT = '#054A80'
BG_LIGHT = {2: ('#FFF0C4', '#F0BE62', (74, 44, 8), 1.08),
            3: ('#FFDCD0', '#F47E64', (82, 40, 18), 1.08),    # coral, echoes the icon's red-orange beak (owner 2026-12-03)
            31: ('#FFDCD0', '#F47E64', (82, 40, 18), 1.08),
            4: ('#E4F6FF', '#4FBDF2', (0, 0, 0), 1.04),      # icon sky blue: the goldfinch's yellow pops
            6: ('#FFF0C4', '#F0BE62', (0, 0, 0), 1.04),      # icon yellow: bluebird
            7: ('#E4F6FF', '#4FBDF2', (0, 0, 0), 1.04),      # sky blue: waxwing
            8: ('#FFDCD0', '#F47E64', (0, 0, 0), 1.0)}       # coral: catalog tiles
BG_COLOR = {1: ('#3A78E8', '#0A1A55'),     # icon royal blue (owner 2026-12-03; was teal #5FB8B0 → #0D3F49)
            2: ('#F7D58C', '#A8611E'),     # golden morning: the black cap and grey wings stand out
            3: ('#FFD2AE', '#C9703F'),     # bright peach/amber: opposite the jay's blue, lighter than the branch
            31: ('#FFD2AE', '#C9703F'),
            5: ('#3A78E8', '#0A1A55'),     # royal blue: robin
            9: ('#3A78E8', '#0A1A55'),     # royal blue: stickers
            10: ('#3A3A3C', '#0B0B0D'),
            4: ('#E4F6FF', '#4FBDF2'), 6: ('#FFF0C4', '#F0BE62'), 7: ('#E4F6FF', '#4FBDF2'), 8: ('#FFDCD0', '#F47E64')}   # light: BG_LIGHT wins    # icon black: the widget
# ---------- frame ----------
SHOTS = {
    1: dict(line1='Species. Sex. Age.', line2='Instantly.', bird=True, corners=True,
            tint='sepia(.18) saturate(1.1) hue-rotate(-8deg)'),                                   # warm
    2: dict(line1='Know exactly', line2='what you heard.', spectro='spec-bkcchi.png', bird=SINGER, bl=62.5, waves=(.073, .208),  # bill tip in the cutout
            bscale={'appstore-iphone-6.9': .90, 'appstore-ipad-13': .99, 'play-phone': .87, 'play-tablet': .99, 'appstore-duo-inner': .99, 'appstore-duo-outer': .99}, head=(.30, .22),
            tint='hue-rotate(2deg) saturate(.98) brightness(1.14)', glow=1.9),                   # bright spring
    3: dict(line1='Build your', line2='life list.', stack=['Black-capped Chickadee', 'Northern Cardinal'], bird='na-life-blue-jay.webp', anchor=.44, head=(.45, .30),
            xpfloat=(.74, .0),   # owner 2026-12-05: the app's +100 XP chip floats above-right of the jay
            bscale={'appstore-iphone-6.9': 2.10, 'appstore-ipad-13': 2.40, 'play-phone': 2.20, 'play-tablet': 2.30, 'appstore-duo-inner': 2.40, 'appstore-duo-outer': 2.40},   # capped by fit-above-stack
            tint='sepia(.25) saturate(1.1) hue-rotate(-12deg) brightness(1.08)', glow=1.6),     # warm, so the blue pops
    31: dict(line1='Every bird. Free.', line2='No ads.', bird='na-life-blue-jay.webp', anchor=.44, head=(.45, .30),
             bscale={'appstore-iphone-6.9': 1.74, 'appstore-ipad-13': 2.30, 'play-phone': 1.97, 'play-tablet': 2.13, 'appstore-duo-inner': 1.95, 'appstore-duo-outer': 2.10},
             tint='sepia(.25) saturate(1.1) hue-rotate(-12deg) brightness(1.08)', glow=1.6),    # PPO test variant for shot 3
    4: dict(line1='Every bird,', line2='up close.', bird='na-extra-american-goldfinch.webp', head=(.70, .16),   # owner's photo 2026-12-04
            tiles={'sounds': 'tile-sound-amegfi.png', 'photos': 'tile-photo-amegfi.png', 'videos': 'tile-video-amegfi.png',
                               'range': 'tile-range-amegfi.png'},   # owner 2026-12-05: the bird page's sections as tiles; name-only card (tools/make_tiles.py)
            bscale={'appstore-iphone-6.9': 1.58, 'appstore-ipad-13': 1.804, 'appstore-duo-inner': 1.748, 'appstore-duo-outer': 1.718, 'play-phone': 1.889, 'play-tablet': 1.845},   # bird 1.7 x frame width, or less so the whole photo fits between headline and card
            bl={'appstore-iphone-6.9': 30.99, 'appstore-ipad-13': 23.08, 'appstore-duo-inner': 24.69, 'appstore-duo-outer': 25.51, 'play-phone': 30.68, 'play-tablet': 27.36}),   # tail tip (x .353 of the image) 6% from the left edge; the hook runs off both sides
    5: dict(line1="See who's", line2='around you.', bird='na-extra-ruby-throated-hummingbird.webp', head=(.30, .18),   # owner's photo 2026-12-06 (8K cut-out), replaces the robin
            stand=1.14, fade=True, pin=(.45, .80, .12), ringy=.86, room=40,   # rings just under the tail fan (the wing tips run off the right)
            bl={'appstore-iphone-6.9': 62, 'appstore-ipad-13': 62, 'appstore-duo-inner': 62, 'appstore-duo-outer': 62, 'play-phone': 62, 'play-tablet': 62}),   # bigger than the frame: the tail tips and twig run off the right
    7: dict(line1='Learn as', line2='you play.', bird='na-extra-cedar-waxwing.webp', head=(.70, .14),   # owner's photo 2026-12-05 (8K cut-out)
            stand=1.0, quiz=True, fade=True, nocard=True, free=lambda key, c: quiz_panel(key, c),
            bl={'appstore-iphone-6.9': 50, 'appstore-ipad-13': 50, 'appstore-duo-inner': 50, 'appstore-duo-outer': 50, 'play-phone': 50, 'play-tablet': 50}),
    8: dict(line1="The community's", line2='best shots.', free=lambda key, c: catalog_tiles(key, c)),
    10: dict(line1='Identify in', line2='one tap.', free=lambda key, c: identify_widget(key, c), nocard=True),
    6: dict(line1='Level up', line2='every outing.', bird='na-extra-red-winged-blackbird.webp', head=(.15, .72),   # owner's photo 2026-12-05, replaces the bluebird
            bscale={'appstore-iphone-6.9': 0.892, 'appstore-ipad-13': 1.347, 'appstore-duo-inner': 1.305, 'appstore-duo-outer': 1.243, 'play-phone': 1.08, 'play-tablet': 1.219},   # 96% of frame width, or less so the whole bird fits between headline and card
            bl={'appstore-iphone-6.9': 50, 'appstore-ipad-13': 50, 'appstore-duo-inner': 50, 'appstore-duo-outer': 50, 'play-phone': 50, 'play-tablet': 50},
            tint='sepia(.35) saturate(1.2) hue-rotate(-18deg) brightness(.95)'),                  # golden
    9: dict(line1='Collect', line2='every bird.', free=sticker_fan,
            tint='brightness(.62) saturate(.9)'),                                                  # deep forest
}


# ---------- shot 10: the Birding Journey ----------
JOURNEY10 = True   # owner 2026-12-05: shot 10 shows the stats (Birding Journey + one Smart Bird ID+ card), not the widget
# Demo numbers that follow BirdingJourney.swift's rules: 214 species = 200th milestone passed, next 250 (36 to go, bar 14/50);
# the last 12 months are Jan-Dec 2026 (December current, darker); 31 lifers this year = the dots' months' lifers summed.
J_LIFE, J_YEAR, J_NEW, J_SIGHTINGS = 214, 96, 31, 1873
J_MONTHS = [22, 31, 58, 96, 124, 71, 44, 39, 67, 52, 28, 9]          # sightings per month
J_LIFERS = [2, 0, 3, 6, 9, 2, 0, 1, 5, 3, 0, 0]                       # sums to J_NEW
J_THIS = [14, 18, 31, 48, 62, 40, 29, 27, 41, 33, 19, 7]              # species per month, 2026 (max <= J_YEAR)
J_LAST = [11, 15, 24, 39, 51, 37, 22, 25, 36, 30, 17, 13]             # 2025
assert sum(J_LIFERS) == J_NEW and max(J_THIS) <= J_YEAR


def journey_panel(key, c):
    """Shot 10. BirdingJourneyView (header, "Milestones and firsts", "The last 12 months" with JourneyMonthsChart) on the
    grouped background, and ProfileV3StatsView's "Species by month" card layered over its foot. Built in iOS points, scaled."""
    W, H, m, k = c['W'], c['H'], c['m'], c['k']
    j = shot_text.JOURNEY[LANG or 'en-US']; font = c['font'].replace('"', "'")
    serif = SERIF.replace('"', "'")
    num = lambda v: f'{v:,}'.replace(',', j['sep'])
    sec, lab, g3 = 'rgba(60,60,67,.6)', '#000', '#C7C7CC'
    PW = 390                                                    # one iPhone screen, points
    # --- the Journey screen (fixed heights so the stack's height is known) ---
    nav = (f'<div style="height:44px;display:flex;align-items:center;justify-content:center;font:600 17px {font};color:{lab}">'
           f'{j["title"]}</div>')
    big = ''.join(f'<div style="flex:1"><div style="font:400 34px/41px {serif};color:{lab}">{num(v)}</div>'
                  f'<div style="font:400 15px/20px {font};color:{sec}">{t_}</div></div>'
                  for v, t_ in ((J_LIFE, j['life']), (J_YEAR, j['year']), (J_NEW, j['new'])))
    nxt = 250
    header = (f'<div style="height:186px">'
              f'<div style="font:500 15px/20px {font};color:{sec}">{j["since"]}</div>'
              f'<div style="display:flex;margin-top:10px;height:63px">{big}</div>'
              f'<div style="margin-top:10px;font:400 15px/20px {font};color:{sec}">{j["sightings"].format(n=num(J_SIGHTINGS))}</div>'
              f'<div style="margin-top:18px;font:400 17px/22px {font};color:{lab}">{j["next"].format(n=nxt - J_LIFE, m=num(nxt))}</div>'
              f'<div style="margin-top:8px;height:3px;border-radius:2px;background:rgba(120,120,128,.2)">'
              f'<div style="width:{(J_LIFE - 200) / (nxt - 200) * 100:.0f}%;height:3px;border-radius:2px;background:{sec}"></div></div></div>')
    chev = (f'<svg width="13" height="13" viewBox="0 0 24 24" style="flex:none;margin-top:6px"><path d="M5 9l7 7 7-7" fill="none" '
            f'stroke="{sec}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    def section(title, summary, extra='', h=73):
        return (f'<div style="height:{h - 28}px;padding:14px;background:#fff;border-radius:14px;box-shadow:inset 0 0 0 .5px rgba(60,60,67,.29);'
                f'margin-top:12px"><div style="display:flex;justify-content:space-between"><div>'
                f'<div style="font:400 20px/25px {serif};color:{lab}">{title}</div>'
                f'<div style="margin-top:3px;font:400 15px/20px {font};color:{sec};white-space:nowrap">{summary}</div></div>{chev}</div>{extra}</div>')
    sc = max(10, max(J_MONTHS))
    bars = ''.join(f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:4px">'
                   f'<div style="width:4px;height:4px;border-radius:2px;background:{lab};opacity:{1 if J_LIFERS[i] else 0}"></div>'
                   f'<div style="width:100%;height:{max(3, 90 * v / sc):.1f}px;border-radius:2px;background:{sec if i == 11 else g3}"></div>'
                   f'<div style="font:400 11px/13px {font};color:{sec}">{j["initials"][i]}</div></div>'
                   for i, v in enumerate(J_MONTHS))
    chart = f'<div style="display:flex;gap:6px;height:120px;margin-top:12px;align-items:flex-end">{bars}</div>'
    screen = (f'<div style="position:absolute;left:0;top:0;width:{PW}px;box-sizing:border-box;padding:0 16px 16px;background:#F2F2F7;'
              f'border-radius:44px;box-shadow:0 30px 80px rgba(0,0,0,.30);overflow:hidden">{nav}'
              f'<div style="padding-top:12px">{header}</div>'
              + section(j['ms_title'], j['ms_sum'].format(n=num(200), b=j['owl']))
              + section(j['mo_title'], j['mo_sum'].format(s=j['sightings'].format(n=num(sum(J_MONTHS)))), chart, h=73 + 132)
              + '<div style="height:120px"></div></div>')
    screen_h = 44 + 12 + 186 + 12 + 73 + 12 + 205 + 120 + 16
    # --- the Smart Bird ID+ card (ProfileV3StatsView.byMonth): this year in the "sky" gradient, last year systemGray3 ---
    top_ = max(J_THIS + J_LAST)
    pairs = ''.join(f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:4px">'
                    f'<div style="height:110px;width:100%;display:flex;align-items:flex-end;gap:1px">'
                    f'<div style="flex:1;height:{max(3, 110 * a / top_):.1f}px;border-radius:2px;background:{g3}"></div>'
                    f'<div style="flex:1;height:{max(3, 110 * b / top_):.1f}px;border-radius:2px;background:linear-gradient(135deg,{SKY[0]},{SKY[1]})"></div></div>'
                    f'<div style="font:400 11px/13px {font};color:{sec}">{j["initials"][i]}</div></div>'
                    for i, (a, b) in enumerate(zip(J_LAST, J_THIS)))
    legend = ''.join(f'<span style="display:inline-flex;align-items:center;gap:4px;margin-right:14px">'
                     f'<span style="width:10px;height:10px;border-radius:2px;background:{bg_}"></span>{y}</span>'
                     for y, bg_ in (('2026', f'linear-gradient(135deg,{SKY[0]},{SKY[1]})'), ('2025', g3)))
    CW = PW - 2 * 22
    plus = (f'<div style="position:absolute;left:22px;top:{screen_h - 128}px;width:{CW}px;box-sizing:border-box;padding:16px;background:#fff;'
            f'border-radius:16px;box-shadow:0 24px 60px rgba(0,0,0,.30),0 0 0 .5px rgba(0,0,0,.06)">'
            f'<div style="display:flex;justify-content:space-between;align-items:center;height:25px">'
            f'<div style="font:400 20px/25px {serif};color:{lab}">{j["bymonth"]}</div>'
            f'<div style="font:700 12px/22px {font};color:#fff;background:#0CA948;border-radius:11px;padding:0 9px;white-space:nowrap;flex:none">Smart Bird ID+</div></div>'
            f'<div style="display:flex;gap:3px;margin-top:12px">{pairs}</div>'
            f'<div style="margin-top:8px;font:400 13px/18px {font};color:{sec}">{legend}</div></div>')
    plus_h = 16 + 25 + 12 + 127 + 8 + 18 + 16
    total = screen_h - 128 + plus_h
    # --- fit between the headline and the foot ---
    t0 = c['ht'] + 2 * c['hs'] * HS_SCALE.get(key, 1) * 1.1 + 70 * k; b0 = H - c['cb']
    pw = c['cw'] or (W - 2 * m)
    s = min(pw / PW, (b0 - t0) / total)
    x = (W - PW * s) / 2; y = t0 + (b0 - t0 - total * s) / 2
    return (f'<div style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{PW}px;height:{total}px;transform:scale({s:.4f});'
            f'transform-origin:0 0">{screen}{plus}</div>')


SHOTS[10] = dict(line1='See how far', line2='you’ve come.', free=lambda key, c: journey_panel(key, c), nocard=True) if JOURNEY10 else SHOTS[10]
# owner 2026-12-05: the set's order is now 1, 2, 4, 7, 5, 3, 10, 9, 8, 6, so the quiz (7) sits beside shot 4's sky blue: coral instead
BG_LIGHT[7] = ('#FFDCD0', '#F47E64', (0, 0, 0), 1.0); BG_COLOR[7] = ('#FFDCD0', '#F47E64')
HAWK7 = 'perched'   # True = in flight; owner 2026-12-05: the quiz shows the owner's Red-tailed Hawk in flight (a bird of prey), not the Cedar Waxwing
if HAWK7:
    if HAWK7 == 'perched':   # the adult on a branch: its red tail shows (the field mark the quiz is about)
        SHOTS[7] = dict(SHOTS[7], bird='na-extra-red-tailed-hawk-perched.webp', head=(.65, .10), fade=True, stand=1.0)
    else:                    # in flight, swooping
        SHOTS[7] = dict(SHOTS[7], bird='na-extra-red-tailed-hawk.webp', head=(.20, .55), fade=False, stand=.94, vcenter=True)
if JOURNEY10:
    BG_LIGHT[10] = ('#FFF0C4', '#F0BE62', (0, 0, 0), 1.04)   # icon yellow, so the sky-blue bars pop
    BG_COLOR[10] = ('#FFF0C4', '#F0BE62')


LANG_SHOTS = {
    'es-MX': {
        2: dict(bird='na-singer-northern-mockingbird.webp', stand=.80, fade=True, fadew=.24, waves=(.205, .035), warc=(150, 222),   # bill tip; arcs along the raised bill
                head=(.35, .10), bl=58),
        3: dict(bird='na-life-vermilion-flycatcher.webp', anchor=.47, head=(.42, .14), xpfloat=(.84, .02), fade=True,
                bglight=('#E4F6FF', '#4FBDF2', (0, 0, 0), 1.04)),   # sky blue: a red bird on the coral would vanish
    },
}


def page(n, key, c):
    sh = dict(SHOTS[n])
    sh.update(LANG_SHOTS.get(LANG, {}).get(n, {}))
    BGL = sh.get('bglight') or BG_LIGHT.get(n)
    if LANG:
        sh['line1'], sh['line2'] = shot_text.TEXT[LANG][n]
        if sh.get('stack'):
            sh['stack'] = shot_text.stack(LANG)
    if n == 8 and SHARE8:
        sh['line1'], sh['line2'] = shot_text.SHARE8[LANG or 'en-US']
    if HEAD2 and n in shot_text.HEAD2[LANG or 'en-US']:
        sh['line1'], sh['line2'] = shot_text.HEAD2[LANG or 'en-US'][n]
    if n == 10 and JOURNEY10:
        sh['line1'], sh['line2'] = shot_text.JOURNEY_HEAD[LANG or 'en-US']
    nl = 2 + sh['line1'].count('<br>')          # headline lines (shot 1 in the headline mock: three)
    W, H, m, k = c['W'], c['H'], c['m'], c['k']
    bg = background(key, W, H)
    ch = card_h(k) - ((22 + 36 + TAG_PX) * k if sh.get('notag') else 0)   # a name-only card is one tag shorter
    if sh.get('quiz'): ch = quiz_h(k)                                    # shot 7: the quiz panel stands where the card goes
    font = c['font']
    hfont = IOS_FONT if 'appstore' in key else font
    card_w = f"width:{c['cw']}px;" if c['cw'] else f"right:{m}px;"
    body = ''
    spot = (W / 2, H * .47, W * .55)                                     # default: centre of the frame
    if sh.get('bird'):
        img = sh['bird'] if isinstance(sh['bird'], str) else BIRD
        sc = sh.get('bscale', 1); sc = sc.get(key, 1) if isinstance(sc, dict) else sc
        btop = max(c['bt'], c['ht'] + 2 * c['hs'] + round(40 * k)) if 'bscale' in sh else c['bt']
        bwpx = c['bw'] * sc
        iw, ih = Image.open(os.path.join(PH, img)).size
        if sh.get('tiles'):                      # shot 4 with tiles: a smaller bird on the left, the tiles column on the right
            bwpx = min(TILE_BIRD_W * W, (H - c['cb'] - ch - c['ht'] - 2 * c['hs'] * 1.1 - 40 * k) * iw / ih)
        if 'bscale' in sh:                       # centre the bird between the headline and the card
            top_ = c['ht'] + 2 * c['hs'] * 1.1 + 40 * k; bot_ = H - c['cb'] - ch + 30 * k + (110 * k if sh.get('stack') else 0)   # shot 3: tail tucks behind the stack
            if 'stack' in sh and bwpx * ih / iw > bot_ - top_:   # shrink to fit above the stack
                bwpx = (bot_ - top_) * iw / ih
            btop = max(top_, (top_ + bot_ - bwpx * ih / iw) / 2)
        if sh.get('stand'):                      # a standing bird (shot 5 robin): as tall as fits, its toes on the card's top edge
            top_ = c['ht'] + 2 * c['hs'] * HS_SCALE.get(key, 1) * 1.1 + 60 * k; bot_ = H - c['cb'] - ch + 8 * k
            if sh.get('pin'): bot_ -= sh.get('room', 150) * k    # room under the toes for the "near you" rings
            if sh.get('quiz'): bot_ -= 40 * k    # the tail tip clears the quiz panel
            bot_ += sh.get('sink', 0) * k        # the bottom (a post) tucks behind the card or panel
            sz = sh.get('size', 1); sz = sz.get(key, 1) if isinstance(sz, dict) else sz   # per device (EU shot 2 on iPad)
            bwpx = min(sh['stand'] * W, (bot_ - top_) * iw / ih) * sz; btop = bot_ - bwpx * ih / iw
            if sh.get('vcenter'): btop = top_ + (bot_ - top_ - bwpx * ih / iw) / 2   # a bird in flight floats in the middle
        if sh.get('corners') and key.startswith('play'):   # Play's shorter frames: the bird starts under the 3-line headline
            ft_ = max(c['ft'], c['ht'] + nl * .98 * c['hs'] * HS_SCALE.get(key, 1) + 50 * k)
            fb_ = min(c['fb'], H - c['cb'] - card_h(k) - 50 * k)
            btop = ft_ - 30 * k; bwpx = min(c['bw'], (fb_ - ft_ + 90 * k) * iw / ih)
        bl = sh.get('bl', c['bl']); bl = bl.get(key, c['bl']) if isinstance(bl, dict) else bl
        if sh.get('center') and sh.get('corners'):   # put this point of the image (fractions) at the middle of the corner frame
            ft_ = max(c['ft'], c['ht'] + nl * .98 * c['hs'] * HS_SCALE.get(key, 1) + 50 * k)
            fb_ = min(c['fb'], H - c['cb'] - card_h(k) - 50 * k)
            px_, py_ = sh['center']
            btop = (ft_ + fb_) / 2 - py_ * bwpx * ih / iw
            bl = (W / 2 - px_ * bwpx + bwpx / 2) / W * 100
        if sh.get('tiles') and sh.get('tilesvc'):   # centre the bird between the headline and the card
            top_ = c['ht'] + 2 * c['hs'] * HS_SCALE.get(key, 1) * 1.1 + 40 * k; bot_ = H - c['cb'] - ch - 30 * k
            btop = top_ + max(0, (bot_ - top_ - bwpx * ih / iw) / 2)
        if sh.get('tiles'):                      # bird body (x .70 of the image) at TILE_BIRD_X of the frame
            bl = (TILE_BIRD_X * W - sh.get('bodyx', .70) * bwpx + bwpx / 2) / W * 100
        if 'anchor' in sh:                       # put the bird (not the image centre) in the middle of the frame
            bl = 50 + (0.5 - sh['anchor']) * bwpx / W * 100
            if W * bl / 100 - bwpx / 2 > 0 and not sh.get('fade'):      # never let the branch end inside the frame (a faded branch may)
                bl = bwpx / 2 / W * 100
        hx, hy = sh.get('head', (.5, .5))                                       # light centred on the bird (or its head)
        spot = (W * bl / 100 - bwpx / 2 + hx * bwpx, btop + hy * bwpx * ih / iw, bwpx * (.5 if 'head' in sh else .62))
        img_ = f'<img class="bird" style="width:{bwpx}px;top:{btop}px;left:{bl}%" src="../../photos/{img}">'
        if sh.get('fade'):   # the branch ends fade out; the mask sits on a full-frame layer so it never clips the bird's shadow into a box
            x0_ = W * bl / 100 - bwpx / 2; x1_ = x0_ + bwpx; fw = sh.get('fadew', .07)
            img_ = (f'<div style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;-webkit-mask-image:linear-gradient(90deg,'
                    f'transparent {x0_:.0f}px,#000 {x0_ + fw * bwpx:.0f}px,#000 {x1_ - fw * bwpx:.0f}px,transparent {x1_:.0f}px)">{img_}</div>')
        body += img_
        if sh.get('check'):                                                     # white-stroke check in a circle
            cx_, cy_, r_ = sh['check']
            x0 = W * bl / 100 - bwpx / 2; cxp = x0 + cx_ * bwpx; cyp = btop + cy_ * bwpx * ih / iw; rp = r_ * bwpx
            st = round(16 * min(k, 1.15))
            body += (f'<svg style="position:absolute;inset:0" width="{W}" height="{H}"><circle cx="{cxp:.0f}" cy="{cyp:.0f}" r="{rp:.0f}" '
                     f'stroke="#fff" stroke-width="{st}" fill="none"/><path d="M{cxp-rp*.45:.0f},{cyp+rp*.02:.0f} L{cxp-rp*.1:.0f},{cyp+rp*.36:.0f} '
                     f'L{cxp+rp*.5:.0f},{cyp-rp*.34:.0f}" stroke="#fff" stroke-width="{st}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                     f'<text x="{cxp+rp*1.3:.0f}" y="{cyp+rp*.36:.0f}" fill="#fff" font-size="{rp*1.05:.0f}" font-weight="800" '
                     f'font-family="-apple-system, Helvetica Neue, Arial, sans-serif">+1</text></svg>')
        if sh.get('waves'):                                                     # sound cue: arcs from the open bill
            import math
            bx = W * bl / 100 - bwpx / 2 + sh['waves'][0] * bwpx
            by = btop + sh['waves'][1] * bwpx * ih / iw
            st = round((24 if BG_MODE == 'color' else 18) * min(k, 1.15)); r0 = 82 * k   # bolder on the light gold
            paths = []
            light_w = BG_MODE == 'color' and LIGHT and BGL is not None          # accent-blue waves on the light gold
            wcol = lambda i: (f'rgba(18,184,246,{1 - i * .12:.2f})' if light_w else f'rgba(255,255,255,{1 - i * .06:.2f})')
            for i, r in enumerate((r0, r0 * 1.8, r0 * 2.6)):
                a1, a2 = (math.radians(d) for d in sh.get('warc', (148, 218)))
                x1, y1 = bx + r * math.cos(a1), by - r * math.sin(a1)
                x2, y2 = bx + r * math.cos(a2), by - r * math.sin(a2)
                paths.append(f'<path d="M{x1:.0f},{y1:.0f} A{r:.0f},{r:.0f} 0 0 0 {x2:.0f},{y2:.0f}" '   # sweep 0: centred on the bill, bulging away (2026-12-06)
                             f'stroke="{wcol(i)}" stroke-width="{st}" fill="none" stroke-linecap="round"/>')
            body += (f'<svg style="position:absolute;inset:0;filter:drop-shadow(0 0 {10*k:.0f}px rgba(90,45,0,{0 if light_w else .45}))" '
                     f'width="{W}" height="{H}">{"".join(paths)}</svg>')
        if sh.get('pin'):                                                       # "near you": pulse rings at the toes + a map pin (owner idea 2026-12-05)
            fx, px, py = sh['pin']                                              # feet centre x, pin x/y (fractions of the bird image)
            x0 = W * bl / 100 - bwpx / 2
            cx_ = x0 + fx * bwpx; cy_ = btop + sh.get('ringy', 1) * bwpx * ih / iw - 6 * k
            rings = ''.join(f'<ellipse cx="{cx_:.0f}" cy="{cy_:.0f}" rx="{r*k:.0f}" ry="{r*k*.26:.0f}" fill="none" '
                            f'stroke="rgba(255,255,255,{a})" stroke-width="{max(4, 7*k):.0f}"/>' for r, a in ((190, .9), (330, .55), (470, .28)))
            fill = f'<ellipse cx="{cx_:.0f}" cy="{cy_:.0f}" rx="{190*k:.0f}" ry="{190*k*.26:.0f}" fill="rgba(10,132,255,.35)"/>'
            body = body.replace('<img class="bird"', f'<svg style="position:absolute;inset:0" width="{W}" height="{H}">{fill}{rings}</svg><img class="bird"', 1)
            pw = 150 * k; pxp = min(x0 + px * bwpx, W - m - pw / 2); pyp = btop + py * bwpx * ih / iw
            body += (f'<svg style="position:absolute;left:{pxp - pw/2:.0f}px;top:{pyp - pw*1.3:.0f}px;filter:drop-shadow(0 {14*k:.0f}px {24*k:.0f}px rgba(0,0,0,.35))" '
                     f'width="{pw:.0f}" height="{pw*1.3:.0f}" viewBox="0 0 24 31"><path d="M12 1C6 1 1.5 5.5 1.5 11.3 1.5 19 12 30 12 30S22.5 19 22.5 11.3C22.5 5.5 18 1 12 1Z" '
                     f'fill="#0A84FF" stroke="#fff" stroke-width="1.6"/><circle cx="12" cy="11.3" r="4" fill="#fff"/></svg>')
        if sh.get('xpfloat'):                                                   # the app's XP chip floating by the bird (owner idea 2026-12-05)
            fx, fy = sh['xpfloat']
            x0 = W * bl / 100 - bwpx / 2
            xc = x0 + fx * bwpx; yc = btop + fy * bwpx * ih / iw
            fs = 92 * k
            xc = min(xc, W - m - fs * 2.4)                                       # keep the chip (about 4.8 x fs wide) inside the margin
            hf = hfont.replace('"', "'")
            body += (f'<div style="position:absolute;left:{xc:.0f}px;top:{yc:.0f}px;transform:translate(-50%,-50%) rotate(-5deg);'
                     f'white-space:nowrap;font:800 {fs:.0f}px/1 {hf};color:#fff;letter-spacing:-.01em;'
                     f'background:linear-gradient(135deg,#0CA948,#0A84FF);border-radius:{fs:.0f}px;padding:{fs*.30:.0f}px {fs*.52:.0f}px;'
                     f'border:{max(4, 6*k):.0f}px solid rgba(255,255,255,.9);'
                     f'box-shadow:0 {14*k:.0f}px {34*k:.0f}px rgba(0,0,0,.28)">+100 XP</div>')
    if sh.get('tiles'):                          # the bird page's sections as square tiles, stacked on the right (owner idea 2026-12-05)
        tt = shot_text.tiles(LANG or 'en-US')
        top_ = c['ht'] + 2 * c['hs'] * HS_SCALE.get(key, 1) + 90 * k; bot_ = H - c['cb'] - ch - 60 * k
        g = 36 * k; n_ = len(tt)
        ts = min((bot_ - top_ - (n_ - 1) * g) / n_, TILE_W * W)
        x = W - m - ts; y0 = top_ + (bot_ - top_ - n_ * ts - (n_ - 1) * g) / 2
        hf = hfont.replace('"', "'"); ff = font.replace('"', "'")
        imgs = sh['tiles'] if isinstance(sh['tiles'], dict) else {}
        for i, (icon, label) in enumerate(tt):
            y = y0 + i * (ts + g)
            tile = (f'position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{ts:.0f}px;height:{ts:.0f}px;background:#fff;overflow:hidden;'
                    f'border-radius:{ts*.16:.0f}px;box-shadow:0 {16*k:.0f}px {40*k:.0f}px rgba(0,0,0,.22);box-sizing:border-box;')
            lw = max(len(x) for x in label.split())       # a long single word (de "Verbreitungskarte") can't wrap: shrink it to fit
            lfs = ts * .138 if lw <= 13 else min(ts * .138, ts * .88 / (.60 * lw))
            lab = f'font:800 {lfs:.0f}px/1.02 {ff};color:#000;text-align:center;white-space:normal;letter-spacing:-.01em'
            if icon in imgs:                     # real content: the picture on top, the app's word below
                ih_ = ts * .72
                extra = ''
                if icon == 'videos':             # a paused video: small play button bottom-left, a progress bar along the bottom
                    pb = ts * .2
                    extra = (f'<div style="position:absolute;left:{ts*.06:.0f}px;top:{ih_ - pb - ts*.08:.0f}px;width:{pb:.0f}px;height:{pb:.0f}px;'
                             f'border-radius:50%;background:rgba(0,0,0,.5);border:{max(3, 4*k):.0f}px solid rgba(255,255,255,.95);box-sizing:border-box">'
                             f'<div style="position:absolute;left:56%;top:50%;transform:translate(-50%,-50%);width:0;height:0;'
                             f'border-left:{pb*.32:.0f}px solid #fff;border-top:{pb*.2:.0f}px solid transparent;'
                             f'border-bottom:{pb*.2:.0f}px solid transparent"></div></div>'
                             f'<div style="position:absolute;left:0;right:0;top:{ih_ - ts*.035:.0f}px;height:{ts*.035:.0f}px;background:rgba(255,255,255,.55)">'
                             f'<div style="width:38%;height:100%;background:#0A84FF"></div></div>')
                # (the Sounds tile's 'Song' pill was dropped, owner 2026-12-05: unreadable at App Store size)
                body += (f'<div style="{tile}"><img src="../../photos/{imgs[icon]}" style="position:absolute;left:0;top:0;'
                         f'width:{ts:.0f}px;height:{ih_:.0f}px;object-fit:cover">{extra}'
                         f'<div style="position:absolute;left:{ts*.05:.0f}px;right:{ts*.05:.0f}px;top:{ih_:.0f}px;bottom:0;display:flex;'
                         f'align-items:center;justify-content:center;{lab}">{label}</div></div>')
            else:                                # icon only
                body += (f'<div style="{tile}display:flex;flex-direction:column;align-items:center;justify-content:center;'
                         f'gap:{ts*.07:.0f}px;padding:0 {ts*.06:.0f}px">'
                         f'<svg width="{ts*.36:.0f}" height="{ts*.36:.0f}" viewBox="0 0 24 24" fill="none" stroke="#0A84FF" stroke-width="2" '
                         f'stroke-linecap="round" stroke-linejoin="round">{TILE_ICONS[icon]}</svg>'
                         f'<div style="{lab}">{label}</div></div>')
    if sh.get('corners'):
        corner = round(96 * min(k, 1.15)); stroke = round(12 * min(k, 1.15)); rad = round(28 * min(k, 1.15))
        cs = f'position:absolute;width:{corner}px;height:{corner}px;border:0 solid rgba(255,255,255,.92);'
        for pos, bw_, br in (('left', 'top', 'top-left'), ('right', 'top', 'top-right'), ('left', 'bottom', 'bottom-left'), ('right', 'bottom', 'bottom-right')):
            fb = min(c['fb'], H - c['cb'] - card_h(k) - 50 * k)          # never under the card
            ft = max(c['ft'], c['ht'] + nl * .98 * c['hs'] * HS_SCALE.get(key, 1) + 50 * k)   # always below the headline
            y = ft if bw_ == 'top' else fb - corner
            body += (f'<div style="{cs}{pos}:{m}px;top:{y}px;border-{bw_}-width:{stroke}px;border-{pos}-width:{stroke}px;'
                     f'border-{br}-radius:{rad}px"></div>')
    if sh.get('spectro') and SPECTRO2:                        # shot 2: the song itself, a white strip above the card (owner 2026-12-05)
        sw_ = c['cw'] or (W - 2 * m); sh_h = sw_ * .92 / 4.2 / .84
        body += (f'<div style="position:absolute;left:{m}px;width:{sw_:.0f}px;bottom:{c["cb"] + ch + 36 * k:.0f}px;height:{sh_h:.0f}px;'
                 f'background:#fff;border-radius:{48*k:.0f}px;box-shadow:0 {24*k:.0f}px {60*k:.0f}px rgba(0,0,0,.28);overflow:hidden">'
                 f'<img src="../../photos/{sh["spectro"]}" style="position:absolute;left:4%;width:92%;top:8%;height:84%;object-fit:contain"></div>')
    if sh.get('stack'):                          # earlier entries peeking above the card = a list that grows
        cwid = c['cw'] or (W - 2 * m)
        for i, nm in reversed(list(enumerate(sh['stack']))):
            off, inset = (i + 1) * 84 * k, (i + 1) * 22 * k
            body += (f'<div style="position:absolute;left:{m+inset}px;width:{cwid-2*inset}px;bottom:{c["cb"]+off}px;height:{card_h(k)}px;'
                     f'box-sizing:border-box;background:{("#F2F2F7", "#E3E3E8")[i]};border-radius:{60*k}px;'
                     f'box-shadow:0 {12*k}px {40*k}px rgba(0,0,0,.25);padding:{22*k}px {60*k-inset}px;'
                     f'font-weight:700;font-size:{44*k}px;color:rgba(60,60,67,{.85 - i*.15:.2f});white-space:nowrap">{nm}</div>')
    if not sh.get('nocard'):
        body += f'<div class="card">{std_card(n, k, font, sh.get('notag'), key)}</div>'
    if sh.get('free'):
        body += sh['free'](key, dict(c, light=BG_MODE == 'color' and LIGHT and BGL is not None))
    if sh.get('panel'):
        pw = W - 2 * m
        pad = round(48 * k)
        top = c['ht'] + 2 * c['hs'] + round(40 * k)            # below the headline
        avail = H - c['cb'] - top - 2 * pad
        cols = 5 if 'ipad' in key else 3                        # MyStickersViewController.swift:146-162
        body += (f'<div class="panel" style="width:{pw}px;padding:{pad}px">'
                 f'{sh["panel"](k, font, pw - 2 * pad, avail, cols)}</div>')
    light = BG_MODE == 'color' and LIGHT and BGL is not None
    band, vig, bot, bbright = (BGL[2], 0, 0, BGL[3]) if light else ((0, 0, 0), .38, .25, 1)
    ba = (.9, .8, .3) if light else (.62, .5, .18)        # light: a deeper band so the blue line stays readable
    dark = light and DARK_HEAD
    if dark:
        ba = (0, 0, 0)
    hcol, hacc, hsh = (DARK_INK, DARK_ACCENT, 'none') if dark else ('#fff', ACCENT, '0 4px 24px rgba(0,0,0,.25)')
    if n == 10 and 10 in MOCK:                   # mock: a home screen; the wallpaper is the owner's goldfinch in flight
        bgcss = ".bg{position:absolute;inset:0;background:linear-gradient(180deg,#60AAE2 0%,#C8E4F6 100%)}"
    elif BG_MODE == 'color' and n in BG_COLOR:
        c0, c1 = BGL[:2] if light else BG_COLOR[n]
        bgcss = (f".bg{{{{position:absolute;inset:0;background:radial-gradient(ellipse {W*.95:.0f}px {H*.62:.0f}px at {spot[0]:.0f}px {spot[1]:.0f}px,"
                 f"{c0} 0%,{c1} 100%)}}}}"
                 f".bg::after{{{{content:'';position:absolute;inset:{-60*k}px;background:url(../../photos/{bg}) center/cover;"
                 f"filter:grayscale(1) blur({28*k}px);mix-blend-mode:soft-light;opacity:.35}}}}")
        bgcss = bgcss.replace('{{', '{').replace('}}', '}')
    else:
        bgcss = (f".bg{{position:absolute;inset:{-60*k}px;background:url(../../photos/{bg}) center/cover;"
                 f"filter:{sh.get('tint','')} blur({12*k}px) saturate(.82)}}")
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden}} body{{position:relative;font-family:{font}}}
{bgcss}
.spot{{position:absolute;inset:0;background:radial-gradient(circle {spot[2]}px at {spot[0]}px {spot[1]}px,
  rgba(255,246,220,{.34*sh.get('glow',1):.2f}) 0%,rgba(255,246,220,{.14*sh.get('glow',1):.2f}) 55%,rgba(255,246,220,0) 100%)}}
.vig{{position:absolute;inset:0;background:radial-gradient(ellipse 75% 62% at 50% 50%,rgba(0,0,0,0) 55%,rgba(0,0,0,{vig}) 100%)}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba({band[0]},{band[1]},{band[2]},{ba[0]}) 0%,rgba({band[0]},{band[1]},{band[2]},{ba[1]}) 12%,rgba({band[0]},{band[1]},{band[2]},{ba[2]}) 20%,rgba(0,0,0,0) 28%,rgba(0,0,0,0) 70%,rgba(0,0,0,{bot}) 100%)}}
h1{{position:absolute;left:{m}px;top:{c['ht']}px;margin:0;white-space:nowrap;font-family:{hfont};font-weight:900;font-size:{c['hs'] * HS_SCALE.get(key, 1):.1f}px;
   line-height:.98;letter-spacing:-.017em;word-spacing:.18em;text-transform:uppercase;color:{hcol};text-shadow:{hsh}}}
h1 span{{display:block;color:{hacc}}}
.bird{{position:absolute;left:{c['bl']}%;top:{c['bt']}px;width:{c['bw']}px;transform:translateX(-50%);
  filter:brightness({bbright}) saturate(1.08) contrast(1.04) drop-shadow(0 {10*k}px {12*k}px rgba(0,0,0,.30)) drop-shadow(0 {36*k}px {64*k}px rgba(0,0,0,.28))}}
.card{{position:absolute;left:{m}px;{card_w}bottom:{c['cb']}px;background:#fff;border-radius:{60*k}px;
      padding:{56*k}px {60*k}px;overflow:hidden;box-shadow:0 {30*k}px {80*k}px rgba(0,0,0,.35)}}
.panel{{position:absolute;left:{m}px;bottom:{c['cb']}px;box-sizing:border-box;background:#fff;border-radius:{60*k}px;
      box-shadow:0 {30*k}px {80*k}px rgba(0,0,0,.35)}}
</style></head><body><div class="bg"></div><div class="spot"></div><div class="vig"></div><div class="shade"></div>
<h1>{sh['line1']}<span>{sh['line2']}</span></h1><script>(function(){{var h=document.querySelector('h1'),t={W-2*m},w=h.scrollWidth,s=Math.min(1,t/w);h.setAttribute('data-fit',t/w);   /* one size for every shot (owner 2026-12-03); shrink only on overflow */
if(s<1)h.style.fontSize=({c['hs'] * HS_SCALE.get(key, 1):.1f}*s)+'px';}})();</script>{body}</body></html>"""


def chrome(cmd, ok, before=None, tries=3):
    """Headless Chrome sometimes crashes at shutdown ("Teardown watchdog expired") and exits non-zero after doing the work
    (seen 2026-12-04, Chrome 158). Judge the output, not the exit code; retry up to 3 times."""
    for _ in range(tries):
        if before: before()
        r = subprocess.run(cmd, capture_output=True, text=True)
        if ok(r):
            return r
    raise RuntimeError(f'Chrome failed {tries} times (exit {r.returncode}): {cmd[-1]}\n{r.stderr[-500:]}')


def measure(n, key):
    """How much shot n's headline must shrink to fit at this size (1 = fits), measured in Chrome."""
    import re
    c = dict(SIZES[key]); saved = HS_SCALE.pop(key, None); saved_c = CARD_SCALE.pop(key, None)
    if HEAD2:
        c['hs'] = c['hs'] * 1.25
    out = os.path.join(ROOT, 'mockups', f'shot{n}'); html = os.path.join(out, f'{PREFIX}-{key}-{LANG or "en"}-measure.html')
    open(html, 'w').write(page(n, key, c))
    dom = chrome([CHROME, '--headless=new', '--disable-gpu', '--allow-file-access-from-files', f"--window-size={c['W']},{c['H']}",
                  '--dump-dom', f'file://{html}'], lambda r: 'data-fit="' in r.stdout).stdout
    os.remove(html)
    if saved is not None: HS_SCALE[key] = saved
    if saved_c is not None: CARD_SCALE[key] = saved_c
    mc = re.search(r'data-card="([0-9.e-]+) ([0-9.e-]+)"', dom)
    if mc: CARD_FIT[(n, key)] = (float(mc.group(1)), float(mc.group(2)))
    return min(1.0, float(re.search(r'data-fit="([0-9.]+)"', dom).group(1)))


def render(n, key, png=None):
    c = dict(SIZES[key])
    if HEAD2:
        c['hs'] = c['hs'] * 1.25
    out = os.path.join(ROOT, 'mockups', f'shot{n}'); os.makedirs(out, exist_ok=True)
    html = os.path.join(out, f'{PREFIX}-{key}' + (f'-{LANG}' if LANG else '') + '.html')
    png = png or os.path.join(out, f'{PREFIX}-{key}.png')
    os.makedirs(os.path.dirname(png), exist_ok=True)
    open(html, 'w').write(page(n, key, c))
    def shot_ok(r):
        try:
            with Image.open(png) as im: im.load(); return im.size == (c['W'], c['H'])
        except Exception:
            return False
    chrome([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
            '--allow-file-access-from-files', f"--window-size={c['W']},{c['H']}", f'--screenshot={png}',
            f'file://{html}'], shot_ok, before=lambda: os.path.exists(png) and os.remove(png))
    assert Image.open(png).size == (c['W'], c['H'])
    return png


if __name__ == '__main__':
    args = sys.argv[1:]
    sizes = args[args.index('--size') + 1:] if '--size' in args else list(SIZES)
    shots = [int(a) for a in (args[:args.index('--size')] if '--size' in args else args)] or list(SHOTS)
    for n in shots:
        for key in sizes:
            print(render(n, key))
