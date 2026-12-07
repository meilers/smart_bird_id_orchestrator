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

LANGS = ['en-GB', 'de', 'fr-FR', 'es-ES', 'it', 'nl', 'sv', 'pt-PT', 'pl', 'cs', 'nb']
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

_W = {   # the app's words, release/5.10.0 (see the docstring); keys: robin, blackbird, bluetit, woodpecker, jay, hoopoe, puffin, kingfisher, barnowl, buzzard, longleg, rough, kite, adult, newspecies, garden, level, xpnext, correct, community, featured, collected, quizq, quizchip, sounds, photos, videos, range, j_title, j_since, j_life, j_year, j_new, j_sightings, j_next, j_ms, j_mssum, j_mo, j_mosum, j_bymonth, song
    'de': ['Rotkehlchen', 'Amsel', 'Blaumeise', 'Buntspecht', 'Eichelhäher', 'Wiedehopf', 'Papageitaucher', 'Eisvogel', 'Schleiereule', 'Mäusebussard', 'Adlerbussard', 'Raufußbussard', 'Rotmilan', 'Adult', 'Neue Art', 'Gartenvögel in deiner Nähe', 'Level 17', 'Noch 205 XP bis Level 18', 'Richtig!', 'Aus der Community', 'Ausgezeichnet', 'Gesammelt', 'Welcher Vogel ist das?', 'Foto-Quiz · Runde mit 10 Fragen', 'Geräusche', 'Fotos', 'Videos', 'Verbreitungskarte', 'Meine Vogelreise', 'Vögel beobachten seit %@', 'Lebensliste', 'Dieses Jahr', 'Neu dieses Jahr', '%lld Beobachtungen', 'Noch %lld Arten bis {n}', 'Meilensteine und Premieren', 'Zuletzt: %1$@ Arten · %2$@', 'Die letzten 12 Monate', '%@ in den letzten 12 Monaten', 'Arten pro Monat', 'Gesang'],
    'fr-FR': ['Rougegorge familier', 'Merle noir', 'Mésange bleue', 'Pic épeiche', 'Geai des chênes', 'Huppe fasciée', 'Macareux moine', "Martin-pêcheur d'Europe", 'Effraie des clochers', 'Buse variable', 'Buse féroce', 'Buse pattue', 'Milan royal', 'Adulte', 'Nouvelle espèce', 'Oiseaux du jardin près de chez vous', 'Niveau 17', '205 XP avant le niveau 18', 'Bonne réponse !', 'De la communauté', 'En vedette', 'Collectés', 'Quel oiseau est-ce?', 'Quiz photo · Partie de 10 questions', 'Sons', 'Photos', 'Vidéos', 'Carte de répartition', "Parcours d'observation", 'Vous observez les oiseaux depuis %@', 'Liste à vie', 'Cette année', 'Nouvelles cette année', '%lld observations', 'Encore %lld espèces pour atteindre {n}', 'Jalons et premières fois', 'Dernier : %1$@ espèces · %2$@', 'Les 12 derniers mois', '%@ au cours des 12 derniers mois', 'Espèces par mois', 'Chant'],
    'es-ES': ['Petirrojo europeo', 'Mirlo común', 'Herrerillo común', 'Pico picapinos', 'Arrendajo euroasiático', 'Abubilla común', 'Frailecillo atlántico', 'Martín pescador común', 'Lechuza común occidental', 'Busardo ratonero', 'Busardo moro', 'Busardo calzado', 'Milano real', 'Adulto', 'Especie nueva', 'Aves de jardín cerca de ti', 'Nivel 17', '205 XP para el nivel 18', '¡Correcto!', 'De la comunidad', 'Destacado', 'Coleccionados', '¿Qué ave es esta?', 'Cuestionario de fotos · Ronda de 10 preguntas', 'Sonidos', 'Fotos', 'Videos', 'Mapa de distribución', 'Mi recorrido de aves', 'Observando aves desde %@', 'Lista de vida', 'Este año', 'Nuevas este año', '%lld avistamientos', '%lld especies más para llegar a {n}', 'Hitos y primeras veces', 'Último: %1$@ especies · %2$@', 'Los últimos 12 meses', '%@ en los últimos 12 meses', 'Especies por mes', 'Canto'],
    'it': ['Pettirosso', 'Merlo', 'Cinciarella', 'Picchio rosso maggiore', 'Ghiandaia', 'Upupa', 'Pulcinella di mare', 'Martin pescatore', 'Barbagianni', 'Poiana', 'Poiana codabianca', 'Poiana calzata', 'Nibbio reale', 'Adulto', 'Nuova specie', 'Uccelli da giardino vicino a te', 'Livello 17', '205 XP al livello 18', 'Corretto!', 'Dalla community', 'In evidenza', 'Raccolti', 'Che uccello è?', 'Quiz fotografico · Round da 10 domande', 'Suoni', 'Foto', 'Video', 'Mappa di distribuzione', 'Il mio percorso birdwatching', 'Birdwatcher da %@', 'Lista della vita', "Quest'anno", "Nuove quest'anno", '%lld avvistamenti', 'Ancora %lld specie per arrivare a {n}', 'Traguardi e prime volte', 'Ultimo: %1$@ specie · %2$@', 'Gli ultimi 12 mesi', '%@ negli ultimi 12 mesi', 'Specie per mese', 'Canto'],
    'nl': ['Roodborst', 'Merel', 'Pimpelmees', 'Grote bonte specht', 'Gaai', 'Hop', 'Papegaaiduiker', 'IJsvogel', 'Kerkuil', 'Buizerd', 'Arendbuizerd', 'Ruigpootbuizerd', 'Rode wouw', 'Volwassen', 'Nieuwe soort', 'Tuinvogels bij jou in de buurt', 'Niveau 17', 'Nog 205 XP tot niveau 18', 'Correct!', 'Uit de community', 'Uitgelicht', 'Verzameld', 'Welke vogel is dit?', 'Fotoquiz · Ronde met 10 vragen', 'Geluiden', "Foto's", "Video's", 'Verspreidingskaart', 'Mijn vogelreis', 'Vogelen sinds %@', 'Levenslijst', 'Dit jaar', 'Nieuw dit jaar', '%lld waarnemingen', 'Nog %lld soorten tot {n}', 'Mijlpalen en eerste keren', 'Laatste: %1$@ soorten · %2$@', 'De afgelopen 12 maanden', '%@ in de afgelopen 12 maanden', 'Soorten per maand', 'Zang'],
    'sv': ['Rödhake', 'Koltrast', 'Blåmes', 'Större hackspett', 'Nötskrika', 'Härfågel', 'Lunnefågel', 'Kungsfiskare', 'Tornuggla', 'Ormvråk', 'Örnvråk', 'Fjällvråk', 'Röd glada', 'Adult', 'Ny art', 'Trädgårdsfåglar nära dig', 'Nivå 17', '205 XP till nivå 18', 'Rätt!', 'Från gemenskapen', 'Utvald', 'Samlade', 'Vilken fågel är det här?', 'Fotoquiz · Runda med 10 frågor', 'Ljud', 'Foton', 'Videor', 'Utbredningskarta', 'Min fågelresa', 'Fågelskådare sedan %@', 'Livslista', 'I år', 'Nya i år', '%lld observationer', '%lld arter kvar till {n}', 'Milstolpar och första gånger', 'Senast: %1$@ arter · %2$@', 'De senaste 12 månaderna', '%@ de senaste 12 månaderna', 'Arter per månad', 'Sång'],
    'pt-PT': ['Pisco-de-peito-ruivo', 'Melro', 'Chapim-azul', 'Pica-pau-malhado', 'Gaio', 'Poupa', 'Papagaio-do-mar', 'Guarda-rios', 'Coruja-das-torres', "Águia-d'asa-redonda", 'Bútio-mourisco', 'Bútio-calçado', 'Milhafre-real', 'Adulto', 'Espécie nova', 'Aves de jardim perto de si', 'Nível 17', '205 XP para o nível 18', 'Correto!', 'Da comunidade', 'Destaque', 'Recolhidos', 'Que ave é esta?', 'Quiz de fotos · Ronda de 10 perguntas', 'Sons', 'Fotografias', 'Vídeos', 'Mapa de distribuição', 'O meu percurso de observação', 'A observar aves desde %@', 'Lista de vida', 'Este ano', 'Novas este ano', '%lld observações', 'Faltam %lld espécies para chegar a {n}', 'Marcos e primeiras vezes', 'Último: %1$@ espécies · %2$@', 'Os últimos 12 meses', '%@ nos últimos 12 meses', 'Espécies por mês', 'Canto'],
    'pl': ['Rudzik', 'Kos', 'Modraszka', 'Dzięcioł duży', 'Sójka', 'Dudek', 'Maskonur', 'Zimorodek', 'Płomykówka', 'Myszołów', 'Kurhannik', 'Myszołów włochaty', 'Kania ruda', 'Dorosły', 'Nowy gatunek', 'Ptaki ogrodowe w pobliżu', 'Poziom 17', '205 XP do poziomu 18', 'Poprawnie!', 'Od społeczności', 'Wyróżnione', 'Zebrane', 'Jaki to ptak?', 'Quiz ze zdjęciami · Runda z 10 pytaniami', 'Dźwięki', 'Zdjęcia', 'Wideo', 'Mapa występowania', 'Moja ptasia podróż', 'Obserwujesz ptaki od %@', 'Lista życiowa', 'W tym roku', 'Nowe w tym roku', '%lld obserwacji', 'Jeszcze %lld gatunku do {n}', 'Kamienie milowe i pierwsze razy', 'Ostatni: %1$@ gatunków · %2$@', 'Ostatnie 12 miesięcy', '%@ w ostatnich 12 miesiącach', 'Gatunki według miesięcy', 'Śpiew'],
    'cs': ['Červenka obecná', 'Kos černý', 'Sýkora modřinka', 'Strakapoud velký', 'Sojka obecná', 'Dudek chocholatý', 'Papuchalk severní', 'Ledňáček říční', 'Sova pálená', 'Káně lesní', 'Káně bělochvostá', 'Káně rousná', 'Luňák červený', 'Dospělý', 'Nový druh', 'Ptáci na zahradě ve vašem okolí', 'Úroveň 17', '205 XP do úrovně 18', 'Správně!', 'Od komunity', 'Vybráno', 'Sebrané', 'Jaký je to pták?', 'Foto kvíz · Kolo s 10 otázkami', 'Zvuky', 'Fotografie', 'Videa', 'Mapa rozšíření', 'Moje ptačí cesta', 'Pozorujete ptáky od %@', 'Celoživotní seznam', 'Letos', 'Letos nové', '%lld pozorování', 'Ještě %lld druhů do {n}', 'Milníky a první úlovky', 'Poslední: %1$@ druhů · %2$@', 'Posledních 12 měsíců', '%@ za posledních 12 měsíců', 'Druhy podle měsíců', 'Zpěv'],
    'nb': ['Rødstrupe', 'Svarttrost', 'Blåmeis', 'Flaggspett', 'Nøtteskrike', 'Hærfugl', 'Lunde', 'Isfugl', 'Tårnugle', 'Musvåk', 'Ørnvåk', 'Fjellvåk', 'Rødglente', 'Voksen', 'Ny art', 'Hagefugler nær deg', 'Nivå 17', '205 XP til nivå 18', 'Riktig!', 'Fra fellesskapet', 'Fremhevet', 'Samlet', 'Hvilken fugl er dette?', 'Fotoquiz · Runde med 10 spørsmål', 'Lyder', 'Bilder', 'Videoer', 'Utbredelseskart', 'Fuglereisen min', 'Fuglekikker siden %@', 'Livsliste', 'I år', 'Nye i år', '%lld observasjoner', '%lld arter til for å nå {n}', 'Milepæler og første ganger', 'Sist: %1$@ arter · %2$@', 'De siste 12 månedene', '%@ de siste 12 månedene', 'Arter per måned', 'Sang'],
}

# ---------- the other 10 EU languages (owner 2026-12-07: "Yes, go ahead") ----------
# Card and screen words: the app's own (release/5.10.0): bird names from BirdCore species_common_name through the app's
# name_locale_fallback (es es_ES>es>en, nb no>en, pt-PT pt_PT>en, cs cs>en; first letter capitalised as the app does);
# formchoice.base.adult (sbid_supplements.json); Localizable.strings sounds / images / videos / photoQuiz.question.feedback.correct /
# academy.speedPhotoQuiz.play.prompt / academy.allQuizzes.meta.*; LocalizableNew.xcstrings garden.title, rangeMap.title,
# catalog.*, stickers.scope.collected, profileV3.*, journey.* (Polish "36": the plural's "many" form). Song pill: BirdMedia
# models/perch/voctype_display.json labels_i18n voctype.song, sentence-cased. Month and number formats: Foundation
# (setLocalizedDateFormatFromTemplate("MMMMyyyy"), "MMMMM", String(format:"%lld", locale:)), as BirdingJourney.swift does.
# Headlines: Store's translations (de and fr-FR as in the NA set; es-ES uses tú, Spain; pt-PT and cs formal, as the app).
_HEAD_EU = {
    'es-ES': {1: ('Especie.<br>Sexo. Edad.', 'Al instante.'), 2: ('Sabe qué', 'has oído.'), 3: ('Crea tu', 'lista de vida.'),
              4: ('Cada ave.', 'Gratis.'), 5: ('¿Quién está en', 'tu jardín?'), 6: ('Sube de nivel', 'en cada salida.'),
              7: ('Reconoce', 'más aves.'), 8: ('Comparte tus', 'mejores fotos.'), 9: ('Colecciona', 'cada ave.'),
              10: ('Mira cuánto', 'has avanzado.')},
    'it': {1: ('Specie.<br>Sesso. Età.', 'All’istante.'), 2: ('Scopri chi', 'hai sentito.'), 3: ('Crea la tua', 'lista della vita.'),
           4: ('Ogni uccello.', 'Gratis.'), 5: ('Chi c’è nel', 'tuo giardino?'), 6: ('Sali di livello', 'a ogni uscita.'),
           7: ('Riconosci', 'più uccelli.'), 8: ('Condividi le tue', 'foto migliori.'), 9: ('Colleziona', 'ogni uccello.'),
           10: ('Guarda quanta', 'strada hai fatto.')},
    'nl': {1: ('Soort.<br>Geslacht. Leeftijd.', 'Direct.'), 2: ('Weet wat', 'je hoorde.'), 3: ('Bouw je', 'levenslijst.'),
           4: ('Elke vogel.', 'Gratis.'), 5: ('Wie zit er in', 'je tuin?'), 6: ('Stijg een niveau', 'bij elk uitje.'),
           7: ('Herken', 'meer vogels.'), 8: ('Deel je', 'beste foto’s.'), 9: ('Verzamel', 'elke vogel.'),
           10: ('Zie hoe ver', 'je bent gekomen.')},
    'sv': {1: ('Art.<br>Kön. Ålder.', 'Direkt.'), 2: ('Vet vad', 'du hörde.'), 3: ('Bygg din', 'livslista.'),
           4: ('Varje fågel.', 'Gratis.'), 5: ('Vem finns i', 'din trädgård?'), 6: ('Gå upp i nivå', 'på varje tur.'),
           7: ('Känn igen', 'fler fåglar.'), 8: ('Dela dina', 'bästa bilder.'), 9: ('Samla', 'varje fågel.'),
           10: ('Se hur långt', 'du har kommit.')},
    'pt-PT': {1: ('Espécie.<br>Sexo. Idade.', 'Num instante.'), 2: ('Saiba o que', 'ouviu.'), 3: ('Crie a sua', 'lista de vida.'),
              4: ('Todas as aves.', 'Grátis.'), 5: ('Quem está no', 'seu jardim?'), 6: ('Suba de nível', 'em cada saída.'),
              7: ('Reconheça', 'mais aves.'), 8: ('Partilhe as suas', 'melhores fotos.'), 9: ('Colecione', 'todas as aves.'),
              10: ('Veja o quanto', 'já avançou.')},
    'pl': {1: ('Gatunek.<br>Płeć. Wiek.', 'Od razu.'), 2: ('Dowiedz się,', 'co słyszysz.'), 3: ('Twórz swoją', 'listę życiową.'),
           4: ('Każdy ptak.', 'Za darmo.'), 5: ('Kto jest w', 'twoim ogrodzie?'), 6: ('Awansuj', 'z każdą wyprawą.'),
           7: ('Rozpoznawaj', 'więcej ptaków.'), 8: ('Pokaż swoje', 'najlepsze zdjęcia.'), 9: ('Zbieraj', 'każdego ptaka.'),
           10: ('Zobacz', 'swoje postępy.')},
    'cs': {1: ('Druh.<br>Pohlaví. Věk.', 'Okamžitě.'), 2: ('Zjistěte, co', 'jste slyšeli.'), 3: ('Budujte svůj', 'seznam druhů.'),
           4: ('Každý pták.', 'Zdarma.'), 5: ('Kdo je na', 'vaší zahradě?'), 6: ('Každá vycházka', 'vás posune.'),
           7: ('Poznávejte', 'více ptáků.'), 8: ('Sdílejte své', 'nejlepší fotky.'), 9: ('Sbírejte', 'každého ptáka.'),
           10: ('Podívejte se,', 'kam jste došli.')},
    'nb': {1: ('Art.<br>Kjønn. Alder.', 'Med en gang.'), 2: ('Vit hva', 'du hørte.'), 3: ('Bygg din', 'livsliste.'),
           4: ('Hver fugl.', 'Gratis.'), 5: ('Hvem er i', 'hagen din?'), 6: ('Gå opp i nivå', 'på hver tur.'),
           7: ('Kjenn igjen', 'flere fugler.'), 8: ('Del dine', 'beste bilder.'), 9: ('Samle', 'hver fugl.'),
           10: ('Se hvor langt', 'du har kommet.')},
}
for _l in ('de', 'fr-FR'):     # the NA set's headlines; shot 5 already says garden / jardin
    _h = dict(T.TEXT[_l]); _h.update(T.HEAD2[_l]); _h[8] = T.SHARE8[_l]; _h[10] = T.JOURNEY_HEAD[_l]
    _HEAD_EU[_l] = {n: _h[n] for n in range(1, 11)}
_SINCE = {'de': 'April 2023', 'fr-FR': 'avril 2023', 'es-ES': 'abril de 2023', 'it': 'aprile 2023', 'nl': 'april 2023',
          'sv': 'april 2023', 'pt-PT': 'abril de 2023', 'pl': 'kwiecień 2023', 'cs': 'duben 2023', 'nb': 'april 2023'}
_SEP = {'de': '.', 'fr-FR': ' ', 'es-ES': '', 'it': '', 'nl': '.', 'sv': '\xa0', 'pt-PT': '', 'pl': '', 'cs': '\xa0', 'nb': '\xa0'}
_INI = {'es-ES': 'EFMAMJJASOND', 'it': 'GFMAMGLASOND', 'pl': list('slmkmclswplg'), 'cs': [str(i) for i in range(1, 13)]}
_NEXT_PL = 'Jeszcze %lld gatunków do {n}'   # journey.nextMilestone pl "many" (36)
_K = ('robin blackbird bluetit woodpecker jay hoopoe puffin kingfisher barnowl buzzard longleg rough kite adult newspecies garden '
      'level xpnext correct community featured collected quizq quizchip sounds photos videos range j_title j_since j_life j_year '
      'j_new j_sightings j_next j_ms j_mssum j_mo j_mosum j_bymonth song').split()
_TILES_EU, _SONG_EU = {}, {}


def _sub(s):
    return s.replace('{n}', '{m}').replace('%lld', '{n}')


for _l, _v in _W.items():
    x = dict(zip(_K, _v)); h = _HEAD_EU[_l]
    if _l == 'pl':
        x['j_next'] = _NEXT_PL
    t = T.TEXT[_l] = dict(T.TEXT.get(_l) or T.TEXT['en-US'])
    t.update({n: h[n] for n in h}); t[31] = h[4]
    t.update({'cardinal': x['robin'], 'adult_male': x['adult'], 'chickadee': x['blackbird'], 'song': x['song'], 'jay': x['jay'],
              'goldfinch': x['bluetit'], 'hummingbird': x['woodpecker'], 'eagle': x['puffin'], 'wooduck': x['kingfisher'],
              'owl': x['barnowl'], 'xp': '+100 XP · ' + x['newspecies'], 'garden': x['garden'], 'level': x['level'],
              'xpnext': x['xpnext'], 'correct': x['correct'], 'community': x['community'], 'featured': x['featured'],
              'collected': x['collected']})
    for _k in ('singer', 'lifebird'):
        t.pop(_k, None)
    T.HEAD2[_l] = {n: h[n] for n in (1, 2, 4, 5, 6, 7)}
    T.SHARE8[_l] = h[8]; T.JOURNEY_HEAD[_l] = h[10]
    q = T.QUIZ_HAWK['fr-FR'][0] if _l == 'fr-FR' else x['quizq']      # fr-FR: as in the NA set (with the French space)
    T.QUIZ_HAWK[_l] = (q, [x['buzzard'], x['longleg'], x['rough'], x['kite']]); T.QUIZ[_l] = T.QUIZ_HAWK[_l]
    T.QUIZ_CHIP[_l] = x['quizchip']; T.FORM_AMEGFI[_l] = x['adult']
    _TILES_EU[_l] = (x['sounds'], x['photos'], x['videos'], x['range']); _SONG_EU[_l] = x['song']
    T.JOURNEY[_l] = dict(title=x['j_title'].replace("'", '’'), since=x['j_since'].replace('%@', _SINCE[_l]), life=x['j_life'],
                         year=x['j_year'].replace("'", '’'), new=x['j_new'].replace("'", '’'), sightings=_sub(x['j_sightings']),
                         next=_sub(x['j_next']), ms_title=x['j_ms'],
                         ms_sum=x['j_mssum'].replace('%1$@', '{n}').replace('%2$@', '{b}'), mo_title=x['j_mo'],
                         mo_sum=x['j_mosum'].replace('%@', '{s}'), bymonth=x['j_bymonth'], owl=x['hoopoe'],
                         initials=_INI.get(_l, 'JFMAMJJASOND'), sep=_SEP[_l])
# Long labels on the Journey panel (owner review of the first EU render): one line each, a little smaller, instead of running
# into the line below (cs "Celoživotní seznam") or pushing the Smart Bird ID+ pill onto two lines (pl "Gatunki według miesięcy").
T.JOURNEY['cs']['life'] = '<span style="white-space:nowrap;font-size:12.5px">' + T.JOURNEY['cs']['life'] + '</span>'
T.JOURNEY['pl']['bymonth'] = '<span style="white-space:nowrap;font-size:17px">' + T.JOURNEY['pl']['bymonth'] + '</span>'
# Shorter headlines (owner 2026-12-07: "Yes, go ahead"): one headline size per language follows its widest line, and these
# lines held de, fr-FR, pl and nl at 71-73% of full size (en-GB 96%). Old line -> new line, wherever it appears.
_SHORT = {
    'de': {('Art.<br>Geschlecht. Alter.', 'Sofort.'): ('Art. Alter.<br>Geschlecht.', 'Sofort.'),
           ('Steig auf', 'mit jedem Ausflug.'): ('Jeder Ausflug', 'zählt.'),
           ('Sieh, wie weit', 'du gekommen bist.'): ('Sieh deine', 'Fortschritte.'),
           ('Wer ist in', 'deinem Garten?'): ('Wer ist', 'im Garten?')},
    'fr-FR': {('Partagez vos', 'meilleures photos.'): ('Partagez', 'vos photos.'),
              ('Voyez le chemin', 'parcouru.'): ('Suivez', 'vos progrès.')},
    'pl': {('Pokaż swoje', 'najlepsze zdjęcia.'): ('Pochwal się', 'zdjęciami.'),
           ('Awansuj', 'z każdą wyprawą.'): ('Zdobywaj XP', 'na wyprawach.'),
           ('Kto jest w', 'twoim ogrodzie?'): ('Kto jest', 'w ogrodzie?')},
    'nl': {('Soort.<br>Geslacht. Leeftijd.', 'Direct.'): ('Soort.<br>Geslacht.', 'Leeftijd. Direct.'),
           ('Stijg een niveau', 'bij elk uitje.'): ('Elk uitje', 'telt.'),
           ('Zie hoe ver', 'je bent gekomen.'): ('Zie je', 'vooruitgang.')},
}
for _l, _m in _SHORT.items():
    _hit = set()
    for _tab in (T.TEXT[_l], T.HEAD2[_l]):
        for _n, _v in list(_tab.items()):
            if _v in _m: _tab[_n] = _m[_v]; _hit.add(_v)
    for _tab in (T.SHARE8, T.JOURNEY_HEAD):
        if _tab[_l] in _m: _hit.add(_tab[_l]); _tab[_l] = _m[_tab[_l]]
    assert _hit == set(_m), (_l, set(_m) - _hit)
T.tiles = lambda lang: (list(zip(('sounds', 'photos', 'videos', 'range'), _TILES_EU[lang])) if lang in _TILES_EU
                        else _tiles('en-US' if lang == 'en-GB' else lang))
T.song_pill = lambda lang: _SONG_EU.get(lang) or _song('en-US' if lang == 'en-GB' else lang)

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
            warc=(105, 175), head=(.38, .10), bl=62,
            size={'appstore-ipad-13': .86, 'appstore-duo-inner': .86, 'appstore-duo-outer': .86}),   # iPad and Duo: the waves reached the headline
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
    P.LANGS = LANGS               # the whole EU list: a run for some languages keeps the others
    P.main(langs)


if __name__ == '__main__':
    main(sys.argv[1:] or LANGS)
