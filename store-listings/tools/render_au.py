"""App Store screenshots for Smart Bird ID (AU), 5.10.0: the NA designs (render_shots.py) with Australia's birds, in en-AU.
Owner 2026-12-08: "now we need to do the AU screenshots" (birds chosen one photo at a time).

Usage: python3 tools/make_au_assets.py; python3 tools/render_au.py   (run inside the heavy-run lock)
Output: production/appstore-au/upload/en-AU/<device>/01-photo-id.png ... 10-level.png; _check/overview-iphone-en-AU.png
Birds (the owner's photos, photos/au-*.png): 1 Australian Magpie (adult male, in flight), 2 Superb Fairywren (singing),
4 Rainbow Lorikeet (bird page; Calls #1 is the app's bundled recording, the range map the app's pack), 7 Whistling Kite (quiz),
5 Crimson Rosella (garden, in flight), 3 Laughing Kookaburra (life list), 8 Rainbow Lorikeet catalog (4 photos), 6 Welcome
Swallow (level), 9 stickers: BirdMedia's final ones (Galah, Sulphur-crested Cockatoo, Tawny Frogmouth), 10 Birding Journey.
Names: smartbirdid.sqlite3 comNameEnAu (release/5.10.0). Forms: the stickers' form codes -> formchoice.base.* (magpie
"Adult male": the photo's clean white nape; Rainbow Lorikeet "(adult)" -> "Adult"). Card words: LocalizableNew.xcstrings
en-AU = en-GB ("Garden birds near you"). Headlines: en-GB's, but shot 5 says "backyard" (owner 2026-12-08: "Yes, backyard
headline"; BirdLife Australia's Aussie Backyard Bird Count, Birds in Backyards).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_eu as E          # en-GB words and the EU patches to shot_text; AU replaces the birds
import render_shots as R
import shot_text as T
import render_production as P

LANGS = ['en-AU']
OUT = os.path.join(R.ROOT, 'production', 'appstore-au')

# ---------- words (en-AU) ----------
T.TEXT['en-AU'] = dict(T.TEXT['en-GB'])
T.TEXT['en-AU'].update({'cardinal': 'Australian Magpie', 'adult_male': 'Adult male', 'chickadee': 'Superb Fairywren', 'song': 'Song',
                        'jay': 'Laughing Kookaburra', 'goldfinch': 'Rainbow Lorikeet', 'hummingbird': 'Crimson Rosella',
                        'garden': 'Garden birds near you', 'eagle': 'Galah', 'wooduck': 'Sulphur-crested Cockatoo',
                        'owl': 'Tawny Frogmouth'})
T.HEAD2['en-AU'] = dict(T.HEAD2['en-GB']); T.HEAD2['en-AU'][5] = ("Who's in your", 'backyard?')
T.SHARE8['en-AU'] = T.SHARE8['en-GB']; T.JOURNEY_HEAD['en-AU'] = T.JOURNEY_HEAD['en-GB']
T.JOURNEY['en-AU'] = dict(T.JOURNEY['en-GB'], owl='Superb Lyrebird')   # milestone bird (the Frogmouth is a sticker)
T.QUIZ_HAWK['en-AU'] = ('What bird is this?', ['Whistling Kite', 'Black Kite', 'Little Eagle', 'Swamp Harrier'])
T.QUIZ['en-AU'] = T.QUIZ_HAWK['en-AU']; T.QUIZ_CHIP['en-AU'] = T.QUIZ_CHIP['en-GB']
T.FORM_AMEGFI['en-AU'] = 'Adult'
_tiles, _song = T.tiles, T.song_pill
T.tiles = lambda lang: _tiles('en-GB' if lang == 'en-AU' else lang)
T.song_pill = lambda lang: _song('en-GB' if lang == 'en-AU' else lang)

# ---------- birds ----------
R.PREFIX = 'au'
def trimmed(code, right=0.0):
    """BirdMedia's final sticker with its empty margins cut, into photos/ (as render_eu.trimmed). right > 0 adds that much empty
    width on the left, so on a back card (only its right part shows) the bird sits in view (owner: "go": the Galah's face)."""
    from PIL import Image
    out = os.path.join(R.PH, f'sticker-{code}'); im = Image.open(R.bm_sticker(code)).convert('RGBA')
    b = im.getchannel('A').point(lambda v: 255 if v > 10 else 0).getbbox(); p = round(.04 * max(b[2] - b[0], b[3] - b[1]))
    im = im.crop((b[0] - p, b[1] - p, b[2] + p, b[3] + p))
    if right:
        c = Image.new('RGBA', (round(im.width * (1 + right)), im.height)); c.paste(im, (c.width - im.width, 0)); im = c
    im.save(out + '.png'); return out


R.STICKERS9 = [(trimmed('galah_adult_male', .55), 'eagle', 7, .27), (trimmed('succoc_adult_male', .40), 'wooduck', 3, .02),
               (trimmed('tawfro1_adult_male_gray_morph'), 'owl', -3, -.27)]      # BirdMedia's final stickers (read only)
R.CAT8 = ('fly-railor.png', ('cat-railor-pair-sq.png', 'cat-railor-feeder-sq.png', 'cat-railor-tray-sq.png'))
AU_SHOTS = {
    1: dict(bird='au-hero-australian-magpie.webp', head=(.15, .17), bscale={k: 1.12 for k in R.SIZES}, center=(.37, .50)),   # fills the viewfinder; the tail runs off the right (owner: "go")
    2: dict(bird='au-singer-superb-fairywren.webp', bscale=None, stand=1.20, fade=True, fadew=.08, waves=(.03, .17),
            warc=(105, 175), head=(.25, .12), bl=60,
            size={'appstore-ipad-13': .86, 'appstore-duo-inner': .86, 'appstore-duo-outer': .86}),
    3: dict(bird='au-life-laughing-kookaburra.webp', anchor=.55, head=(.55, .10), xpfloat=(.80, .04), fade=True,
            bscale={k: 1.25 for k in R.SIZES}),
    4: dict(bird='au-extra-rainbow-lorikeet.webp', head=(.30, .15), bodyx=.42, fade=True, fadew=.12, tilesvc=True, bscale=None, bl=None,
            tiles={'sounds': 'tile-sound-railor.png', 'photos': 'tile-photo-railor.png', 'videos': 'tile-video-railor.png',
                   'range': 'tile-range-railor.png'}),
    5: dict(bird='au-extra-crimson-rosella.webp', head=(.93, .18), stand=1.45, vcenter=True, fade=False, pin=(.72, .50, .02),
            ringy=1.05, room=230, bl={'appstore-iphone-6.9': 23, 'appstore-ipad-13': 36, 'appstore-duo-inner': 35, 'appstore-duo-outer': 33}, size={'appstore-ipad-13': .70, 'appstore-duo-inner': .72, 'appstore-duo-outer': .76}),   # wide (long tail): bigger, the tail runs off the left
    6: dict(bird='au-extra-welcome-swallow.webp', head=(.12, .60), bscale=None, stand=.86, vcenter=True, bl=50),
    7: dict(bird='au-extra-whistling-kite.webp', head=(.73, .09), fade=False, stand=1.6, vcenter=False, bl=44, sink=330),   # larger: more of the stump behind the quiz panel
}


def setup():
    E.setup()                    # the EU shot settings first (R.TILE_BIRD_W etc.), then AU's birds over them
    for n, o in AU_SHOTS.items():
        sh = dict(R.SHOTS[n]); sh.update(o)
        for k in [k for k, v in o.items() if v is None]:
            sh.pop(k)
        R.SHOTS[n] = sh


def main(langs):
    setup()
    P.OUT = OUT
    P.LANGS = LANGS
    P.main(langs)


if __name__ == '__main__':
    main(sys.argv[1:] or LANGS)
