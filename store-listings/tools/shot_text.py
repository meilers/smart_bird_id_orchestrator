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
XP_TAG = False   # owner 2026-12-05: '+100 XP' floats by the bird (render_shots xpfloat); the card's tag is 'New species' alone
                 # (was True from 2026-12-03: the card's tag was the app's whole XP line). The life-list line is no longer used.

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
        'singer': 'Centzontle Norteño', 'lifebird': 'Papamoscas Cardenalito',   # owner 2026-12-06: birds of Mexico (comNameEsMx)
        'adult_male': 'Macho adulto', 'song': 'Canto', 'life': f'Ave n.º {LIFE} de tu lista de vida', 'xp': '+100 XP · Especie nueva',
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
    return {1: (t['cardinal'], t['adult_male']), 2: (t.get('singer', t['chickadee']), t['song']),
            3: (t.get('lifebird', t['jay']), t['xp'] if XP_TAG else t['xp'].split(' · ', 1)[1]),   # owner 2026-12-05: 'New species' (profileV3.newSpeciesSingle)
            31: (t['jay'], t['page'])}


def stack(lang):
    t = TEXT[lang]
    return [t.get('singer', t['chickadee']), t['cardinal']]


# ---------- Shots 4-10 (Store, 2026-12-03, owner "do all the screenshots") ----------
# Sources (iOS origin/main 0b50a51 unless noted):
# - Bird names: smartbirdid.sqlite3 Species (the DB's backtick apostrophes written as ’).
# - 4 tag: L.strings sounds / images / videos, the bird page's three buttons (BirdViewController.swift:668-691).
# - 5 tag: garden.title; NA English is rewritten "garden" -> "backyard" at build (r744 edition words); es/fr are not.
#   A free list, "Most common near you first" (GardenBirdsView.swift). NOT the Nearby tab (that's members' posts).
# - 6: profileV3.level + profileV3.xpToNext. Level 17 / 205 XP to level 18 = Android 3.17.0's Profile v3 demo (capture
#   2026-12-04; L18 = 6,250 XP). The old 'Level 12 / 650 XP to level 13' was impossible: past L10 each level is +500 XP.
#   Profile v3 is behind profile_v3_enabled_ios (default OFF).
# - 7 tag: photoQuiz.question.feedback.correct.
# - 8: the bird's name + catalog.section.community; the tile pill is catalog.level.featured (CatalogLevel.swift:214). No "Medal" anywhere: it becomes
#   "Editors' pick" after 5.10.0 (orchestrator, 2026-12-05).
# - 9: stickers.scope.collected.
# - 10 controls: identify.widget.control.title / appShortcut.photo.title (IdentifyWidget.swift:73,90), iOS 18.
# - 10: identify.widget.* (SmartBirdID-Widget/Shared/IdentifyWidgetViews.swift:46-53), all editions.
MORE = {
    'en-US': {4: ('Every bird,', 'up close.'), 5: ("See who's", 'around you.'), 6: ('Level up', 'every outing.'),
              7: ('Learn as', 'you play.'), 8: ("The community's", 'best shots.'), 9: ('Collect', 'every bird.'),
              10: ('Identify in', 'one tap.'),
              'goldfinch': 'American Goldfinch', 'hummingbird': 'Ruby-throated Hummingbird', 'robin': 'American Robin', 'bluebird': 'Eastern Bluebird',
              'waxwing': 'Cedar Waxwing', 'bunting': 'Painted Bunting', 'oriole': 'Baltimore Oriole', 'owl': 'Great Horned Owl', 'eagle': 'Bald Eagle', 'wooduck': 'Wood Duck',
              'finch': 'House Finch', 'c_sound': 'Sound ID', 'c_photo': 'Photo ID',
              'media': 'Sounds · Photos · Videos', 'garden': 'Backyard birds near you', 'level': 'Level 17',
              'xpnext': '205 XP to level 18', 'correct': 'Correct!', 'community': 'From the community', 'featured': 'Featured',
              'collected': 'Collected', 'w_head': 'Identify a bird', 'w_sound': 'Sound', 'w_photo': 'Photo',
              'w_describe': 'Describe'},
    'es-MX': {1: ('Especie.<br>Sexo. Edad.', 'Al instante.'), 2: ('Sabe qué', 'escuchaste.'), 4: ('Cada ave,', 'de cerca.'), 5: ('Descubre quién', 'anda cerca.'), 6: ('Sube de nivel', 'en cada salida.'),
              7: ('Aprende', 'jugando.'), 8: ('Lo mejor', 'de la comunidad.'), 9: ('Colecciona', 'cada ave.'),
              10: ('Identifica', 'en un toque.'),
              'goldfinch': 'Jilguerito Canario', 'hummingbird': 'Colibrí Garganta Rubí', 'robin': 'Mirlo Primavera', 'bluebird': 'Azulejo Garganta Canela',
              'waxwing': 'Chinito', 'bunting': 'Colorín Sietecolores', 'oriole': 'Calandria de Baltimore', 'owl': 'Búho Cornudo', 'eagle': 'Águila Cabeza Blanca', 'wooduck': 'Pato Arcoíris',
              'finch': 'Pinzón Mexicano', 'c_sound': 'Identificación por sonido', 'c_photo': 'Identificación por foto',
              'media': 'Sonidos · Fotos · Videos', 'garden': 'Aves de jardín cerca de ti', 'level': 'Nivel 17',
              'xpnext': '205 XP para el nivel 18', 'correct': '¡Correcto!', 'community': 'De la comunidad', 'featured': 'Destacado',
              'collected': 'Coleccionados', 'w_head': 'Identificar un ave', 'w_sound': 'Sonido', 'w_photo': 'Foto',
              'w_describe': 'Describir'},
    'fr-CA': {1: ('Espèce.<br>Sexe. Âge.', 'En un instant.'), 2: ('Sachez', 'qui chante.'), 8: ('Partagez vos', 'belles photos.'), 4: ('Chaque oiseau,', 'de près.'), 5: ('Voyez qui', 'vit près de vous.'), 6: ('Progressez', 'à chaque sortie.'),
              7: ('Apprenez', 'en jouant.'), 8: ('Le meilleur', 'de la communauté.'), 9: ('Collectionnez', 'chaque oiseau.'),
              10: ('Identifiez', 'en un geste.'),
              'goldfinch': 'Chardonneret jaune', 'hummingbird': 'Colibri à gorge rubis', 'robin': 'Merle d’Amérique', 'bluebird': 'Merlebleu de l’Est',
              'waxwing': 'Jaseur d’Amérique', 'bunting': 'Passerin nonpareil', 'oriole': 'Oriole de Baltimore', 'owl': 'Grand-duc d’Amérique', 'eagle': 'Pygargue à tête blanche', 'wooduck': 'Canard branchu',
              'finch': 'Roselin familier', 'c_sound': 'Identification sonore', 'c_photo': 'Identification photo',
              'media': 'Sons · Photos · Vidéos', 'garden': 'Oiseaux du jardin près de chez vous', 'level': 'Niveau 17',
              'xpnext': '205 XP avant le niveau 18', 'correct': 'Bonne réponse !', 'community': 'De la communauté',
              'featured': 'En vedette', 'collected': 'Collectés', 'w_head': 'Identifier un oiseau', 'w_sound': 'Son',
              'w_photo': 'Photo', 'w_describe': 'Décrire'},
}
MORE['fr-FR'] = dict(MORE['fr-CA'])
for _l, _d in MORE.items():
    TEXT[_l].update(_d)


# Shot 4 tag: the app's own form label for the goldfinch's breeding male (BirdFormChoiceLabel.compose: base
# formchoice.base.adult_male + ", " + formchoice.extra.breeding, sbid_supplements.json on release/5.10.0). Owner 2026-12-05.
FORM_AMEGFI = {'en-US': 'Adult male, breeding', 'es-MX': 'Macho adulto, reproductivo',
               'fr-CA': 'Mâle adulte, nuptial', 'fr-FR': 'Mâle adulte, nuptial'}


# Shot 7 quiz panel: the app's own question (quiz.question.title; es-419 has none, so the app falls back to es) and the bird
# list's names (smartbirdid.sqlite3 comNameEn / EsMx / FrCa / Fr), release/5.10.0. Answer 0 is right. Owner 2026-12-05.
QUIZ = {'en-US': ('What bird is this?', ['Cedar Waxwing', 'Bohemian Waxwing', 'Tufted Titmouse', 'Northern Cardinal']),
        'es-MX': ('¿Qué ave es ésta?', ['Chinito', 'Ampelis Europeo', 'Herrerillo Bicolor', 'Cardenal Rojo']),
        'fr-CA': ('Quel est cet oiseau?', ['Jaseur d’Amérique', 'Jaseur boréal', 'Mésange bicolore', 'Cardinal rouge']),
        'fr-FR': ('Quel est cet oiseau?', ['Jaseur d’Amérique', 'Jaseur boréal', 'Mésange bicolore', 'Cardinal rouge'])}


def cards_all(lang):
    t = TEXT[lang]
    c = cards(lang)
    c.update({4: (t['goldfinch'], FORM_AMEGFI[lang]), 5: (t['hummingbird'], t['garden']), 6: (t['level'], t['xpnext']),
              7: (t['waxwing'], t['correct']), 8: (t['goldfinch'], t['community']), 9: (t['owl'], t['collected'])})
    return c


def tiles(lang):
    """Shot 4 tiles: the bird page's sections (iOS 5.10.0 BirdViewController: Sounds / Photos / Videos buttons, Range map card).
    Words: Localizable sounds / images / videos, LocalizableNew rangeMap.title."""
    w = {'en-US': ('Sounds', 'Photos', 'Videos', 'Range map'),
         'es-MX': ('Sonidos', 'Fotos', 'Videos', 'Mapa de distribución'),
         'fr-CA': ('Sons', 'Photos', 'Vidéos', 'Carte de répartition'),
         'fr-FR': ('Sons', 'Photos', 'Vidéos', 'Carte de répartition')}[lang]
    return list(zip(('sounds', 'photos', 'videos', 'range'), w))


def song_pill(lang):
    """Shot 4's Sounds tile: the app's sound-type pill for a song (_perch/voctype_display.json voctype.song: en "song",
    es "canto", fr "chant"), sentence-cased as the app's pills are."""
    return {'en-US': 'Song', 'es-MX': 'Canto', 'fr-CA': 'Chant', 'fr-FR': 'Chant'}[lang]


# Shot 8 headline (owner approved 2026-12-05): sell getting featured, not browsing. Replaces MORE[...][8] when render_shots.SHARE8.
SHARE8 = {'en-US': ('Share your', 'best shots.'), 'es-MX': ('Comparte tus', 'mejores fotos.'),
          'fr-CA': ('Partagez vos', 'meilleures photos.'), 'fr-FR': ('Partagez vos', 'meilleures photos.')}

# Headlines (owner approved 2026-12-05; replace TEXT[...][n] when render_shots.HEAD2): new hooks, and shorter lines so one bigger size fits every shot
# (shot 1 stacks on three lines; shot 2 drops "exactly"). 4: free is the edge ("2,467 birds with full pages",
# free); 5: a question, the garden list ("Backyard birds near you"); 7: the outcome, not the activity. No "expert" words.
HEAD2 = {'en-US': {1: ('Species.<br>Sex. Age.', 'Instantly.'), 2: ('Know what', 'you heard.'), 4: ('Every bird.', 'All free.'), 5: ("Who's in your", 'backyard?'), 7: ('Become a', 'better birder.')},
         'es-MX': {1: ('Especie.<br>Sexo. Edad.', 'Al instante.'), 2: ('Sabe qué', 'escuchaste.'), 4: ('Cada ave.', 'Gratis.'), 5: ('¿Quién está en', 'tu jardín?'), 7: ('Reconoce', 'más aves.')},
         'fr-CA': {1: ('Espèce.<br>Sexe. Âge.', 'En un instant.'), 2: ('Sachez', 'qui chante.'), 8: ('Partagez vos', 'belles photos.'), 4: ('Chaque oiseau.', 'Gratuit.'), 6: ('Montez', 'de niveau.'), 5: ('Qui est dans', 'votre cour?'), 7: ('Reconnaissez', 'plus d’oiseaux.')},
         'fr-FR': {1: ('Espèce.<br>Sexe. Âge.', 'En un instant.'), 2: ('Sachez', 'qui chante.'), 8: ('Partagez vos', 'belles photos.'), 4: ('Chaque oiseau.', 'Gratuit.'), 6: ('Montez', 'de niveau.'), 5: ('Qui est dans', 'votre jardin\u202f?'), 7: ('Reconnaissez', 'plus d’oiseaux.')}}

# Shot 10, owner 2026-12-05: the Birding Journey (free) and one Smart Bird ID+ stats card replace the widget.
# Strings are the app's own (LocalizableNew.xcstrings, origin/release/5.10.0; es-MX shows es-419, fr-FR shows fr).
JOURNEY_HEAD = {'en-US': ('See how far', 'you’ve come.'), 'es-MX': ('Mira cuánto', 'has avanzado.'),
                'fr-CA': ('Voyez le chemin', 'parcouru.'), 'fr-FR': ('Voyez le chemin', 'parcouru.')}
_JFR = dict(title='Parcours d’observation', since='Vous observez les oiseaux depuis avril 2023', life='Liste à vie', year='Cette année',
            new='Nouvelles cette année', sightings='{n} observations', next='Encore {n} espèces pour atteindre {m}',
            ms_title='Jalons et premières fois', ms_sum='Dernier : {n} espèces · {b}', mo_title='Les 12 derniers mois',
            mo_sum='{s} au cours des 12 derniers mois', bymonth='Espèces par mois', owl='Harfang des neiges',
            initials='JFMAMJJASOND', sep=' ')
JOURNEY = {
    'en-US': dict(title='Birding Journey', since='Birding since April 2023', life='Life list', year='This year', new='New this year',
                  sightings='{n} sightings', next='{n} more species to reach {m}', ms_title='Milestones and firsts',
                  ms_sum='Latest: {n} species · {b}', mo_title='The last 12 months', mo_sum='{s} in the last 12 months',
                  bymonth='Species by month', owl='Snowy Owl', initials='JFMAMJJASOND', sep=','),
    'es-MX': dict(title='Mi recorrido de aves', since='Observando aves desde abril de 2023', life='Lista de vida', year='Este año',
                  new='Nuevas este año', sightings='{n} avistamientos', next='{n} especies más para llegar a {m}',
                  ms_title='Hitos y primeras veces', ms_sum='Último: {n} especies · {b}', mo_title='Los últimos 12 meses',
                  mo_sum='{s} en los últimos 12 meses', bymonth='Especies por mes', owl='Búho Nival', initials='EFMAMJJASOND', sep=','),
    'fr-CA': _JFR, 'fr-FR': _JFR,
}

# Shot 7 with the owner's Red-tailed Hawk (2026-12-05): lookalike hawks, as a real quiz asks; names from smartbirdid.sqlite3
QUIZ_HAWK = {'en-US': ('What bird is this?', ['Red-tailed Hawk', 'Red-shouldered Hawk', 'Cooper’s Hawk', 'Rough-legged Hawk']),
             'es-MX': ('¿Qué ave es ésta?', ['Aguililla Cola Roja', 'Aguililla Pecho Rojo', 'Gavilán de Cooper', 'Aguililla Ártica']),
             'fr-CA': ('Quel est cet oiseau?', ['Buse à queue rousse', 'Buse à épaulettes', 'Épervier de Cooper', 'Buse pattue']),
             'fr-FR': ('Quel est cet oiseau\u202f?', ['Buse à queue rousse', 'Buse à épaulettes', 'Épervier de Cooper', 'Buse pattue'])}

# The quiz panel's chip (owner 2026-12-05: show it's a quiz): the app's own quiz-list labels, academy.allQuizzes.meta.photoQuiz
# + academy.allQuizzes.meta.round.many with 10 (QuizRepository's rounds are 10 questions); es-MX shows es-419, fr-FR shows fr
QUIZ_CHIP = {'en-US': 'Photo Quiz · 10-question round', 'es-MX': 'Cuestionario de fotos · Ronda de 10 preguntas',
             'fr-CA': 'Quiz photo · Partie de 10 questions', 'fr-FR': 'Quiz photo · Partie de 10 questions'}
