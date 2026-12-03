"""Per-language words for the App Store NA screenshots (shots 1, 2, 3 and test variant 31).

Sources:
- Bird names: the app's bundled smartbirdid.sqlite3 (Species.comNameEn / comNameEsMx / comNameFrCa / comNameFr).
- "Adult male": BirdCore/sbid_supplements.json formchoice.base.adult_male (es "Macho adulto", fr "Mâle adulte").
- Life list: LocalizableNew.xcstrings saved.progress.lifeList (en "Bird #%d on your life list",
  es-419 "Ave n.º %d de tu lista de vida", fr-CA/fr "Oiseau nº %d de votre liste à vie").
- Sound type (shot 2): _perch/voctype_display.json voctype.fee-bee_song (en "fee-bee song", es "canto fee-bee", fr "chant
  fee-bee"), sentence-cased as the app's pills do (PerchShareRenderer.swift sentenceCasedPill). The chickadee's sample
  bkcchi_fee-bee_song.m4a ships in the app. Sound ID shows no confidence word (SoundIDv2View.swift header: confidence is an
  invisible gate), so the old "High confidence" tag was dropped (owner 2026-12-03).
- Headlines: Store's translations (AGENTS: Store writes them; es-MX uses tú; French "liste à vie" as in the app).
- XP (shot 3 option): profileV3.xpGain "+%1$lld XP · %2$@" + profileV3.newSpeciesSingle (New species / Especie nueva /
  Nouvelle espèce); 100 = ProfileV3Rules.xpNewSpecies (feature/n2-medal-xp, ships in 5.10.0).
LIFE = 85 is a DEMO count until the Dec 7 capture.
"""
LIFE = 85
XP_TAG = True    # owner chose the XP badge on shot 3, 2026-12-03 (shot 3 tag: the app's XP line, not the life-list line)

TEXT = {
    'en-US': {
        1: ('Species. Sex. Age.', 'Instantly.'),
        2: ('Know exactly', 'what you heard.'),
        3: ('Build your', 'life list.'),
        31: ('Every bird. Free.', 'No ads.'),
        'cardinal': 'Northern Cardinal', 'chickadee': 'Black-capped Chickadee', 'jay': 'Blue Jay',
        'adult_male': 'Adult male', 'song': 'Fee-bee song', 'life': f'Bird #{LIFE} on your life list', 'xp': '+100 XP · New species',
        'page': 'Photos · Sounds · Range map',
    },
    'es-MX': {
        1: ('Especie. Sexo. Edad.', 'Al instante.'),
        2: ('Sabe exactamente', 'qué escuchaste.'),
        3: ('Crea tu', 'lista de vida.'),
        31: ('Cada ave. Gratis.', 'Sin anuncios.'),
        'cardinal': 'Cardenal Rojo', 'chickadee': 'Carbonero Cabecinegro', 'jay': 'Chara Azul',
        'adult_male': 'Macho adulto', 'song': 'Canto fee-bee', 'life': f'Ave n.º {LIFE} de tu lista de vida', 'xp': '+100 XP · Especie nueva',
        'page': 'Fotos · Sonidos · Mapa de distribución',
    },
    'fr-CA': {
        1: ('Espèce. Sexe. Âge.', 'Instantanément.'),
        2: ('Sachez exactement', 'qui chante.'),
        3: ('Bâtissez votre', 'liste à vie.'),
        31: ('Tous les oiseaux.', 'Gratuit, sans pub.'),
        'cardinal': 'Cardinal rouge', 'chickadee': 'Mésange à tête noire', 'jay': 'Geai bleu',
        'adult_male': 'Mâle adulte', 'song': 'Chant fee-bee', 'life': f'Oiseau nº {LIFE} de votre liste à vie', 'xp': '+100 XP · Nouvelle espèce',
        'page': 'Photos · Sons · Carte de répartition',
    },
    # Added to NA with 5.10.0 (console-steps.md §1). Not usable in a test until that version is live.
    'fr-FR': {
        1: ('Espèce. Sexe. Âge.', 'Instantanément.'),
        2: ('Sachez exactement', 'qui chante.'),
        3: ('Créez votre', 'liste à vie.'),
        31: ('Tous les oiseaux.', 'Gratuit, sans pub.'),
        'cardinal': 'Cardinal rouge', 'chickadee': 'Mésange à tête noire', 'jay': 'Geai bleu',
        'adult_male': 'Mâle adulte', 'song': 'Chant fee-bee', 'life': f'Oiseau nº {LIFE} de votre liste à vie', 'xp': '+100 XP · Nouvelle espèce',
        'page': 'Photos · Sons · Carte de répartition',
    },
}


def cards(lang):
    t = TEXT[lang]
    return {1: (t['cardinal'], t['adult_male']), 2: (t['chickadee'], t['song']), 3: (t['jay'], t['xp'] if XP_TAG else t['life']),
            31: (t['jay'], t['page'])}


def stack(lang):
    t = TEXT[lang]
    return [t['chickadee'], t['cardinal']]
