"""App Store screenshots for Smart Bird ID (EU), 5.10.0: the NA designs (render_shots.py) with Europe's birds and words.
Owner 2026-12-07: "build new sets" (EU birds chosen one at a time) and "show me the EU screenshots".

Usage: python3 tools/make_eu_assets.py; python3 tools/render_eu.py [lang ...]   (run inside the heavy-run lock)
Output: production/appstore-eu/upload/<lang>/<device>/01-photo-id.png ... 10-level.png; _check/overview-iphone-<lang>.png
Birds (the owner's photos, photos/eu-*.png): 1 European Robin (adult, in flight), 2 Eurasian Blackbird (singing), 4 Eurasian
Blue Tit (bird page; Song #1 is the app's bundled recording, the range map the app's pack), 7 Common Buzzard (quiz), 5 Great
Spotted Woodpecker (garden), 3 Eurasian Jay (life list), 8 Blue Tit catalog (4 photos), 6 Barn Swallow (level), 9 stickers
from BirdMedia's review pile (Common Kingfisher, Atlantic Puffin, Western Barn Owl), 10 Birding Journey.
Names: smartbirdid.sqlite3 comNameEnUk (release/5.10.0). Forms: sbid_supplements (robin "(adult)", Blue Tit "(adult)") ->
formchoice.base.adult "Adult". Card words: LocalizableNew.xcstrings en-GB (garden.title "Garden birds near you", etc.).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_shots as R
import shot_text as T
import render_production as P

LANGS = ['en-GB']
OUT = os.path.join(R.ROOT, 'production', 'appstore-eu')

# ---------- words (en-GB) ----------
T.TEXT['en-GB'] = dict(T.TEXT['en-US'])
T.TEXT['en-GB'].update({'cardinal': 'European Robin', 'adult_male': 'Adult', 'chickadee': 'Eurasian Blackbird', 'song': 'Song',
                        'jay': 'Eurasian Jay', 'goldfinch': 'Eurasian Blue Tit', 'hummingbird': 'Great Spotted Woodpecker',
                        'garden': 'Garden birds near you', 'eagle': 'Atlantic Puffin', 'wooduck': 'Common Kingfisher', 'owl': 'Western Barn Owl'})
T.HEAD2['en-GB'] = dict(T.HEAD2['en-US']); T.HEAD2['en-GB'][5] = ("Who's in your", 'garden?')
T.SHARE8['en-GB'] = T.SHARE8['en-US']; T.JOURNEY_HEAD['en-GB'] = T.JOURNEY_HEAD['en-US']
T.JOURNEY['en-GB'] = dict(T.JOURNEY['en-US'], owl='Common Hoopoe')   # milestone bird (the Kingfisher is a sticker)
T.QUIZ_HAWK['en-GB'] = ('What bird is this?', ['Common Buzzard', 'Long-legged Buzzard', 'Rough-legged Buzzard', 'Red Kite'])
T.QUIZ['en-GB'] = T.QUIZ_HAWK['en-GB']; T.QUIZ_CHIP['en-GB'] = T.QUIZ_CHIP['en-US']
T.FORM_AMEGFI['en-GB'] = 'Adult'
_tiles, _song = T.tiles, T.song_pill
T.tiles = lambda lang: _tiles('en-US' if lang == 'en-GB' else lang)
T.song_pill = lambda lang: _song('en-US' if lang == 'en-GB' else lang)

# ---------- birds ----------
R.PREFIX = 'eu'
REVIEW = os.path.expanduser('~/Developer/YellowCardinal/BirdMedia/birdmedia/originals/stickers-to-revise')   # BirdMedia's review pile (read only)
# shot 9 (owner 2026-12-07): Kingfisher, Puffin, Barn Owl in front, all from BirdMedia's review pile, not yet in its final stickers/ folder.
# Tried first: Golden Eagle, Great Northern Diver (the loon), Barn Owl.
def trimmed(code, right=0.0):
    """The review-pile drawing with its empty margins cut (its canvas is padded more than the final stickers'), into photos/.
    right > 0 adds that much empty width on the left, so on a back card (only its right part shows) the bird sits in view."""
    from PIL import Image
    out = os.path.join(R.PH, f'sticker-{code}'); im = Image.open(os.path.join(REVIEW, code + '.png')).convert('RGBA')
    b = im.getchannel('A').point(lambda v: 255 if v > 10 else 0).getbbox(); p = round(.04 * max(b[2] - b[0], b[3] - b[1]))
    im = im.crop((b[0] - p, b[1] - p, b[2] + p, b[3] + p))
    if right:
        c = Image.new('RGBA', (round(im.width * (1 + right)), im.height)); c.paste(im, (c.width - im.width, 0)); im = c
    im.save(out + '.png'); return out


R.STICKERS9 = [(trimmed('atlpuf_adult_breeding', .55), 'eagle', 7, .27), (trimmed('comkin1_adult_male', .40), 'wooduck', 3, .02),
               (trimmed('webowl1_adult_male'), 'owl', -3, -.27)]
R.CAT8 = ('fly-blutit.png', ('cat-blutit-peanut-sq.png', 'cat-blutit-suet-sq.png', 'cat-blutit-perched-sq.png'))
EU_SHOTS = {
    1: dict(bird='eu-hero-european-robin.webp', head=(.28, .38), bscale={k: 1.22 for k in R.SIZES}, center=(.40, .50)),
    2: dict(bird='eu-singer-eurasian-blackbird.webp', bscale=None, stand=1.35, fade=True, fadew=.08, waves=(.235, .045),
            warc=(105, 175), head=(.38, .10), bl=62),
    3: dict(bird='eu-life-eurasian-jay.webp', anchor=.55, head=(.25, .15), xpfloat=(.80, .04), fade=True,
            bscale={k: 1.25 for k in R.SIZES}),
    4: dict(bird='eu-extra-eurasian-blue-tit.webp', head=(.45, .15), bodyx=.50, fade=True, fadew=.12, tilesvc=True, bscale=None, bl=None,
            tiles={'sounds': 'tile-sound-blutit.png', 'photos': 'tile-photo-blutit.png', 'videos': 'tile-video-blutit.png',
                   'range': 'tile-range-blutit.png'}),
    5: dict(bird='eu-extra-great-spotted-woodpecker.webp', head=(.85, .52), stand=.90, vcenter=True, fade=False, pin=(.55, .90, .10),
            ringy=1.05, room=230, bl=50),   # in flight: centred above the rings
    6: dict(bird='eu-extra-barn-swallow.webp', head=(.78, .38), bscale=None, stand=.86, vcenter=True, bl=46),
    7: dict(bird='eu-extra-common-buzzard.webp', head=(.77, .58), fade=False, stand=1.18, vcenter=False, bl=46, sink=70),
}


def setup():
    R.TILE_BIRD_W = .72          # shot 4: the Blue Tit is upright (the goldfinch was wide), so a narrower bird beside the tiles
    for n, o in EU_SHOTS.items():
        sh = dict(R.SHOTS[n]); sh.update(o)
        for k in [k for k, v in o.items() if v is None]:
            sh.pop(k)
        R.SHOTS[n] = sh


def main(langs):
    setup()
    P.OUT = OUT
    P.LANGS = langs
    P.main(langs)


if __name__ == '__main__':
    main(sys.argv[1:] or LANGS)
