"""English master drafts for the 7 listings. Run: python3 tools/drafts_en.py  -> drafts/*.md with character counts.
Every claim is tied to code/data in raw/ios-features.md and raw/android-features.md (see the 'Claims' table in each file).
"""
import os, textwrap

LIMITS = {'name': 30, 'subtitle': 30, 'promo': 170, 'keywords': 100, 'description': 4000,
          'title': 30, 'short': 80, 'full': 4000}

def count(field, text):
    n = len(text.encode('utf-8')) if field == 'keywords' else len(text)
    lim = LIMITS[field]
    assert n <= lim, f'{field} over limit: {n}/{lim}: {text[:60]}'
    return n, lim

# ---------- shared blocks ----------
LINKS = "Privacy Policy: https://smartbirdid.com/privacy\nTerms of Use: https://smartbirdid.com/terms"

def ios_description(region_line, yard_word, family=True, lifetime=True, colour='color', favorite='favorites'):
    plans = 'Monthly or yearly' + (', or once with Lifetime' if lifetime else '') + '. Cancel anytime.'
    fam = f"\n• Share Smart Bird ID+ with your family (up to 6 people)" if family else ''
    return f"""Identify birds by photo or by song. Free, with no ads.

Take a photo or let your phone listen. Smart Bird ID tells you which bird it is, shows you everything about it, and keeps every find in your own birding journal.

{region_line}

PHOTO ID
• Snap or pick a photo and get the species, often with sex and age.
• Suggestions come from the birds that live where the photo was taken.

SOUND ID
• Record a song or call and see who is singing.
• Runs on your phone, so it works without a signal on the trail.
• Compare with example recordings before you save.

EVERY BIRD, FREE
• Full bird pages: photos, songs and calls, and range maps.
• See the birds around you this season, with the most common first.
• Dark mode for early mornings and late evenings.

YOUR BIRDING JOURNAL
• Save sightings with photos, sounds and videos.
• Keep your life list, year list and {yard_word} list.
• Collect a sticker for every bird you find.
• Earn XP for new species, sounds and photos, level up and unlock milestones.

LEARN AS YOU PLAY
• The Academy: quizzes, games and short courses on songs, families, feathers and habitats.

THE COMMUNITY
• See photos, videos and sounds shared by birders near you.
• Every bird page has a catalog of the community's best photos, videos and sounds.
• Share yours with the Smart Bird ID team: we may feature {favorite} with credit. Get featured and earn XP for it.

SMART BIRD ID+
• Share your discoveries with the community
• Get featured by our team
• The Academy: extra quizzes, games & courses
• Your stats: year over year, species by month, first-of-season dates
• Back up & sync your sightings across your devices, plus nearby bird alerts{fam}
• The full catalog on every bird page
{plans}

MORE
• Home Screen widget and Control Center buttons for Photo ID and Sound ID.
• Siri and Shortcuts: start Photo ID or Sound ID with your voice.
• iMessage stickers.

{LINKS}"""

def play_full(region_line, yard_word, favorite='favorites'):
    return f"""Identify birds by photo or by song. Free, with no ads.

Take a photo or let your phone listen. Smart Bird ID tells you which bird it is, shows you everything about it, and keeps every find in your own birding journal.

{region_line}

PHOTO ID
• Snap or pick a photo and get the species, often with sex and age.
• Suggestions come from the birds that live where the photo was taken.

SOUND ID
• Record a song or call and see who is singing.
• Runs on your phone, so it works without a signal on the trail.
• Compare with example recordings before you save.

EVERY BIRD, FREE
• Full bird pages: photos, songs and calls, and range maps.
• See the birds around you this season, with the most common first.
• Dark mode for early mornings and late evenings.

YOUR BIRDING JOURNAL
• Save sightings with photos, sounds and videos.
• Keep your life list and year list.
• Collect a sticker for every bird you find.
• Earn XP for new species, sounds and photos, level up and unlock milestones.

LEARN AS YOU PLAY
• The Academy: quizzes, games and short courses on songs, families, feathers and habitats.

THE COMMUNITY
• See photos, videos and sounds shared by birders near you.
• Every bird page has a catalog of the community's best photos, videos and sounds.
• Our team may feature {favorite} with credit. Get featured and earn XP for it.

SMART BIRD ID+
• Share your discoveries with the community: post, comment and follow
• Get featured by our team
• The Academy: extra quizzes, games & courses
• Your {yard_word} list and your stats
• The full catalog on every bird page
Monthly or yearly. Cancel anytime in Google Play.

MORE
• A home screen widget and shortcuts for Photo ID, Sound ID and Search.

{LINKS}"""

LISTINGS = [
 # ---------------- APP STORE ----------------
 dict(file='appstore-na.md', store='App Store', app='Smart Bird ID (NA) — worldwide flagship', locale='en-US (primary)',
      name='Smart Bird ID: Identify Birds',
      subtitle='Bird Song & Photo Identifier',
      promo='New: dark mode, XP and levels, and Year in Birds: your year in five cards, until Jan 15. Identify birds by photo or song, free and with no ads.',
      promo_after='Identify birds by photo or song, free and with no ads. Earn XP, level up, and get featured by our team.',
      keywords='birdwatching,birding,call,chirp,field guide,backyard,feeder,life list,nature,wildlife,quiz,warbler',
      description=ios_description(
        "From your backyard to your travels, the field guide follows you and shows the birds that live where you are.",
        'yard'),
      notes=['Written for birders anywhere (owner, 2026-12-02). It never calls the community worldwide: the feed and catalog are regional until the Bird Platform move (owner ruling 2026-11-13).',
             'Keywords leave out words already in the name and subtitle (Apple indexes those): identify, birds, bird, song, photo, identifier, smart, id.']),
 dict(file='appstore-eu.md', store='App Store', app='EU edition (UK & Europe)', locale='en-GB (primary)',
      name='Smart Bird ID: Identify Birds',
      subtitle='Bird Song & Photo Identifier',
      promo='New: dark mode, XP and levels, and Year in Birds: your year in five cards, until 15 Jan. Identify birds by photo or song, free and with no ads.',
      promo_after='Identify the birds of the UK and Europe by photo or song, free and with no ads. Earn XP, level up, and get featured by our team.',
      keywords='birdwatching,birding,birdsong,call,field guide,garden,feeder,life list,nature,wildlife,quiz,robin',
      description=ios_description(
        "Made for the birds of the UK and Europe: in your garden, on a walk or on holiday, the field guide shows the birds that live where you are.",
        'garden', lifetime=False, colour='colour', favorite='favourites'),
      notes=['UK English ("garden", "favourites"), matching the app (EU says Garden).',
             'Lifetime is left out: the EU App Store page lists no Lifetime purchase (audit §6). Add it back if the owner confirms it is on sale.',
             'No third-party or competitor names in keywords (Apple rejects them).']),
 dict(file='appstore-au.md', store='App Store', app='AU edition (Australia & NZ)', locale='en-AU (primary)',
      name='Smart Bird ID: Identify Birds',
      subtitle='Bird Song & Photo Identifier',
      promo='New: dark mode, XP and levels, more birds recognised in Australia and NZ, and Year in Birds: your year in five cards, until 15 Jan.',
      promo_after='Identify the birds of Australia and New Zealand by photo or song, free and with no ads. Earn XP, level up and get featured by our team.',
      keywords='birdwatching,birding,birdsong,call,field guide,backyard,bushwalk,life list,nature,wildlife,parrot',
      description=ios_description(
        "Made for the birds of Australia and New Zealand: in the backyard, on a bushwalk or on a trip, the field guide shows the birds that live where you are.",
        'backyard', favorite='favourites'),
      notes=['AU says "backyard" (edition English rule, iOS b68121e91a) and "favourites".',
             '"More birds recognised in Australia and NZ" is the approved AU line of 5.9.0 (ios _orchestrator/5.9.0-whats-new.md).',
             'Fixes from the audit: no "ornithologists", no leaderboards / Look Around, links moved to smartbirdid.com.']),
 dict(file='appstore-in.md', store='App Store', app='IN edition (India)', locale='en-GB (primary)',
      name='Smart Bird ID: Identify Birds',
      subtitle='Bird Song & Photo Identifier',
      promo='New: dark mode, XP and levels, and Year in Birds: your year in five cards, until 15 Jan. Identify birds by photo or song, free and with no ads.',
      promo_after='Identify the birds of India by photo or song, free and with no ads. Earn XP, level up, and get featured by our team.',
      keywords='birdwatching,birding,birdsong,call,field guide,garden,life list,nature,wildlife,quiz,india,parrot',
      description=ios_description(
        "Made for the birds of India: in your garden, a city park or a wetland, the field guide shows the birds that live where you are.",
        'garden', favorite='favourites'),
      notes=['Name changed from "Smart Bird ID - Identify Birds" to a colon, like the other three.',
             'IN says "garden" (edition English rule). The app shows en-IN text in English; the store locale is en-GB because App Store Connect has no en-IN.',
             'Fixes from the audit: no "ornithologists", no leaderboards / Look Around, links moved to smartbirdid.com.']),
 # ---------------- PLAY ----------------
 dict(file='play-na.md', store='Google Play', app='Smart Bird ID (NA) — worldwide flagship', locale='en-US (default)',
      title='Smart Bird ID: Identify Birds',
      short='Identify birds by photo and song. A free bird guide with no ads.',
      full=play_full("From your backyard to your travels, the field guide follows you and shows the birds that live where you are.", 'yard'),
      notes=['Title changes from "Identify Birds – Smart Bird ID" to the same form as AU and the App Store.', 'Android differences from iOS, from the code: no Family plan, no backup claim (Android keeps no backup until the Bird Platform move), the yard list is Smart Bird ID+ (MembershipBlocker.YARD_LIST), no Siri/iMessage.',
             'Lifetime is not mentioned: its Play product is marked "TODO(owner): confirm created in Play Console" and the app hides it until Play returns it.']),
 dict(file='play-eu.md', store='Google Play', app='EU edition (UK & Europe)', locale='en-GB (default)',
      title='Smart Bird ID: Identify Birds',
      short='Identify birds by photo and birdsong. A free bird guide with no ads.',
      full=play_full("Made for the birds of the UK and Europe: in your garden, on a walk or on holiday, the field guide shows the birds that live where you are.", 'garden', favorite='favourites'),
      notes=['Title changes from "Identify Birds – Smart Bird ID" to the same form as AU and the App Store.', 'Android ships en, es, fr only: Play listings in other languages would describe an app that shows English, so only en-GB, fr-FR and es-ES are drafted.']),
 dict(file='play-au.md', store='Google Play', app='AU edition (Australia & NZ)', locale='en-AU (default)',
      title='Smart Bird ID: Identify Birds',
      short='Identify birds by photo and birdsong. A free bird guide with no ads.',
      full=play_full("Made for the birds of Australia and New Zealand: in the backyard, on a bushwalk or on a trip, the field guide shows the birds that live where you are.", 'backyard', favorite='favourites'),
      notes=['Play AU still showed 3.14.0 on Dec 1 (HANDOFF); the text is for 3.17.0.']),
]

CLAIMS = """| Claim | Source |
|---|---|
| No ads | iOS `FeatureHelper+PaywallRule.swift:47`; no ad SDK in either app |
| Photo ID: species, often sex and age | Photo ID returns bird forms (3,114 forms, iOS `smartbirdid.sqlite3`); current store hero "SPECIES. SEX. AGE." |
| Suggestions from the birds where the photo was taken | Photo ID candidate list from the range pack (iOS `MultiModelCandidateBuilder.swift:65`) |
| Sound ID runs on the phone, works without a signal | Sound ID v2 (Perch) is on-device (iOS prefetch, Android install-time); v1 fallback is on-device too |
| Example recordings to compare | 5.9.0 What's New (approved) |
| Full bird pages (no count: owner 2026-12-05, "way more than 2,467"; BirdCore has 10,984 species) | bird pages in both apps |
| Birds around you this season, most common first | Nearby / Backyard ("Most common near you first", iOS b68121e91a) |
| Dark mode | 5.9.0 (iOS), live on Android 3.16.0 |
| Life / year / yard (garden) lists | iOS Journal; Android yard list is Smart Bird ID+ |
| Stickers for every bird you find | stickers for every form (iOS 914452dd7a) |
| XP, levels, milestones | Profile v3, **on by Remote Config at release** (`profile_v3_enabled_*`); free on both |
| Academy quizzes, games, courses; extra with Smart Bird ID+ | paywall row 5 (iOS `SubscriptionStoreView.swift`), Android `PaywallBenefits.kt` |
| Catalog on every bird page | **5.10.0 / 3.17.0** (N5): if N5 slips, drop this line and "The full catalog" |
| "may feature favorites with credit" | app string `community.teamshare.banner.sound.subtitle` |
| "Get featured by our team" | paywall row 4, reworded: no award names in store text, the award is renamed after 5.10.0 (orchestrator, 2026-12-05) |
| XP for being featured | **5.10.0 / 3.17.0** (N2): `ProfileV3Rules.xpFeatured` 100; drop "and earn XP for it" if N2 slips |
| Stats: year over year, species by month, first-of-season | paywall row 6, shown only with Profile v3 on |
| Back up & sync, nearby bird alerts (iOS only) | paywall row 7; Android has no backup today |
| Family up to 6 (iOS only) | `SubscriptionStoreView.swift:220` |
| Widget, Control Center, Siri/Shortcuts, iMessage (iOS) | `IdentifyWidget.swift`, `SmartBirdIDShortcuts.swift:12`, Stickers target |
| Android widget and shortcuts | 1 Identify widget; shortcuts Photo ID, Sound ID, Search, Share |

Left out on purpose:
- "works offline" (Photo ID needs the internet);
- "experts" and "ornithologists";
- "thousands of stickers";
- "9,700+ species" (Sound ID): no worldwide wording yet, and v2 is iOS 26+ only;
- the 10-a-day Photo ID cap: not enforced on the server; no fixed numbers;
- "seen by thousands";
- leaderboards;
- Look Around;
- reviews and ratings.
"""

os.makedirs('drafts', exist_ok=True)
for L in LISTINGS:
    out = [f"# {L['store']} — {L['app']}\n", f"Draft 1, English master ({L['locale']}). Store, 2026-12-02. For 5.10.0 / 3.17.0 (submit ~Dec 9).\n",
           "Translations follow from this master once the owner OKs it (see README).\n"]
    if L['store'] == 'App Store':
        rows = [('Name', 'name', L['name']), ('Subtitle', 'subtitle', L['subtitle']),
                ('Promotional text (until Jan 15)', 'promo', L['promo']), ('Promotional text (from Jan 15)', 'promo', L['promo_after']),
                ('Keywords', 'keywords', L['keywords'])]
        body = ('Description', 'description', L['description'])
    else:
        rows = [('Title', 'title', L['title']), ('Short description', 'short', L['short'])]
        body = ('Full description', 'full', L['full'])
    out.append('| Field | Text | Count / limit |\n|---|---|---|')
    for label, f, t in rows:
        n, lim = count(f, t)
        out.append(f'| {label} | {t} | {n} / {lim}{" bytes" if f=="keywords" else ""} |')
    n, lim = count(body[1], body[2])
    out.append(f"\n## {body[0]} ({n} / {lim})\n\n```text\n{body[2]}\n```\n")
    out.append('## Notes\n' + '\n'.join('- ' + x for x in L['notes']) + '\n')
    out.append('## Claims and sources\n' + CLAIMS)
    open('drafts/' + L['file'], 'w').write('\n'.join(out))
    print(L['file'], 'ok')

# ---- export masters for translators ----
import json
CAPTIONS_IOS = ['Identify birds by photo', "Know who's singing", 'Every bird, free', 'See the birds around you',
                'Your birding journal', 'Earn XP and level up', "The community's best, on every bird",
                'Learn as you play', 'Collect a sticker for every bird', 'Dark mode for early mornings']
masters = {}
for L in LISTINGS:
    key = L['file'][:-3]
    d = {k: L[k] for k in ('name', 'subtitle', 'promo', 'promo_after', 'keywords', 'description', 'title', 'short', 'full') if k in L}
    d['captions'] = CAPTIONS_IOS if L['store'] == 'App Store' else CAPTIONS_IOS[:8]
    masters[key] = d
json.dump(masters, open('drafts/en-masters.json', 'w'), ensure_ascii=False, indent=1)
