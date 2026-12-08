"""Google Play screenshots and feature graphic for Smart Bird ID EU and AU, Android 3.17.0.
Owner 2026-12-08: "can we park that [India] and ship android NA, EU, AU first?"

Usage: python3 tools/render_play_regions.py eu|au [lang ...]   (one edition per run; inside the heavy-run lock)
       AU needs tools/make_au_assets.py run first (its cut-outs and tiles live in photos/, gitignored).
Output: production/play-eu/ and production/play-au/, the same layout as play-na (tools/render_play.py):
  upload/<lang>/phone-1080x1920/01..08, upload/<lang>/tablet-1600x2560/01..08, upload/<lang>/feature-graphic-1024x500.png
Same birds, words and settings as that edition's App Store set (render_eu.py / render_au.py), drawn at Play's sizes with
Play NA's differences: Android's quiz words and the Android font stack. Listings (README): EU en-GB, fr-FR, es-ES; AU en-AU.
Shot settings given per App Store device (bscale / bl / size) are read for Play from the iPhone 6.9" (phone) and the
iPad 13" (tablet) when that edition gives no Play value.
"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

EDITIONS = {
    'eu': dict(mod='render_eu', langs=['en-GB', 'fr-FR', 'es-ES'], header='appstore-eu', out='play-eu'),
    'au': dict(mod='render_au', langs=['en-AU'], header='appstore-au', out='play-au'),
}
# Android 3.17.0 strings (c830642a5): quiz_question_nav_title "Question %1$d" (values, values-fr), "Pregunta %1$d"
# (values-es); what_bird_is_this "What bird is this?", "Quel est cet oiseau?", "¿Qué ave es esta?". Android has no
# en-GB or en-AU override for either key; es-ES reads values-es (Android has one Spanish).
CHIP = {'en-GB': 'Question 3', 'en-AU': 'Question 3', 'fr-FR': 'Question 3', 'es-ES': 'Pregunta 3'}
QQ = {'en-GB': 'What bird is this?', 'en-AU': 'What bird is this?', 'fr-FR': 'Quel est cet oiseau?',
      'es-ES': '¿Qué ave es esta?'}
FROM = {'play-phone': 'appstore-iphone-6.9', 'play-tablet': 'appstore-ipad-13'}
# Play's phone frame is shorter than the iPhone's: two birds that reach up to the headline there are drawn smaller
# (Store's check, 2026-12-08: AU's map pin and EU's song waves touched the second headline line)
FIX = {'au': {5: {'size': {'play-phone': .80}}}, 'eu': {2: {'size': {'play-phone': .88}}}}


def prepare(ed):
    """Sets the edition's birds and words for Play and returns (render_shots, render_play). 'na' is render_play's own set."""
    import render_shots as R, shot_text as T, render_play as PL
    if ed == 'na':
        return R, PL
    cfg = EDITIONS[ed]
    M = importlib.import_module(cfg['mod'])          # sets the edition's words and birds
    M.setup()
    for sh in R.SHOTS.values():                      # per-device settings with no Play value: the nearest App Store device
        for k in ('bscale', 'bl', 'size'):
            v = sh.get(k)
            if isinstance(v, dict):
                for play, ios in FROM.items():
                    if play not in v and ios in v:
                        v[play] = v[ios]
    for n, o in FIX.get(ed, {}).items():
        for k, v in o.items():
            cur = R.SHOTS[n].get(k, 1)
            R.SHOTS[n][k] = dict(cur, **v) if isinstance(cur, dict) else dict({d: cur for d in R.SIZES}, **v)
    T.QUIZ_CHIP_PLAY.update(CHIP); T.QUIZ_Q_PLAY.update(QQ)
    PL.LANGS = {l: l for l in cfg['langs']}
    PL.POSTER = {l: l for l in cfg['langs']}
    PL.HEADER = os.path.join(R.ROOT, 'production', cfg['header'], 'header')
    PL.OUT = os.path.join(R.ROOT, 'production', cfg['out'])
    return R, PL


def main(ed, langs):
    R, PL = prepare(ed)
    PL.main(langs or EDITIONS[ed]['langs'])


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
