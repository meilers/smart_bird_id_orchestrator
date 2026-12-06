# App Store — Smart Bird ID (NA) — worldwide flagship

Draft 1, English master (en-US (primary)). Store, 2026-12-02. For 5.10.0 / 3.17.0 (submit ~Dec 9).

Translations follow from this master once the owner OKs it (see README).

| Field | Text | Count / limit |
|---|---|---|
| Name | Smart Bird ID: Identify Birds | 29 / 30 |
| Subtitle | Bird Sound & Photo Identifier | 29 / 30 |
| Promotional text (until Jan 15) | New: dark mode, XP and levels, and Year in Birds: your year in five cards, until Jan 15. Identify birds by photo or song, free and with no ads. | 143 / 170 |
| Promotional text (from Jan 15) | Identify birds by photo or song, free and with no ads. Earn XP, level up, and get featured by our team. | 103 / 170 |
| Keywords | birdwatching,birding,call,song,field guide,backyard,feeder,life list,nature,wildlife,quiz,warbler | 97 / 100 bytes |

## Description (2342 / 4000)

```text
Identify birds by photo or by song. Free, with no ads.

Take a photo or let your phone listen. Smart Bird ID tells you which bird it is, shows you everything about it, and keeps every find in your own birding journal.

From your backyard to your travels, the field guide follows you and shows the birds that live where you are.

PHOTO ID
• Snap or pick a photo and get the species, often with sex and age.
• Suggestions come from the birds that live where the photo was taken.

SOUND ID
• Record a song or call and see who is singing.
• Picks out several species singing in the same recording.
• Runs on your phone, so it works without a signal on the trail.
• Compare with example recordings before you save.

EVERY BIRD, FREE
• Full bird pages: photos, songs and calls, and range maps.
• See the birds around you this season, with the most common first.
• Dark mode for early mornings and late evenings.

YOUR BIRDING JOURNAL
• Save sightings with photos, sounds and videos.
• Keep your life list, year list and yard list.
• Collect a sticker for every bird you find.
• Earn XP for new species, sounds and photos, level up and unlock milestones.

LEARN AS YOU PLAY
• The Academy: quizzes, games and short courses on songs, families, feathers and habitats.
• Daily challenges and mini-games that train your eye and ear.
• Courses made with Chirp Nook and The Nature Educator.

THE COMMUNITY
• See photos, videos and sounds shared by birders near you.
• Every bird page has a catalog of the community's best photos, videos and sounds.
• Share yours with the Smart Bird ID team: we may feature favorites with credit. Get featured and earn XP for it.

SMART BIRD ID+
• Share your discoveries with the community
• Get featured by our team
• The Academy: extra quizzes, games & courses
• Your stats: year over year, species by month, first-of-season dates
• Back up & sync your sightings across your devices, plus nearby bird alerts
• Share Smart Bird ID+ with your family (up to 6 people)
• The full catalog on every bird page
Monthly or yearly, or once with Lifetime. Cancel anytime.

MORE
• Home Screen widget and Control Center buttons for Photo ID and Sound ID.
• Siri and Shortcuts: start Photo ID or Sound ID with your voice.
• iMessage stickers.

Privacy Policy: https://smartbirdid.com/privacy
Terms of Use: https://smartbirdid.com/terms
```

## Notes
- Written for birders anywhere (owner, 2026-12-02). It never calls the community worldwide: the feed and catalog are regional until the Bird Platform move (owner ruling 2026-11-13).
- Keywords leave out words already in the name and subtitle (Apple indexes those): identify, birds, bird, sound, photo, identifier, smart, id.
- Subtitle (owner, 2026-12-05): "Bird Sound & Photo Identifier", the app's Sound ID word, no period; "song" moved into the keywords (was "chirp").

## Claims and sources
| Claim | Source |
|---|---|
| No ads | iOS `FeatureHelper+PaywallRule.swift:47`; no ad SDK in either app |
| Photo ID: species, often sex and age | Photo ID returns bird forms (3,114 forms, iOS `smartbirdid.sqlite3`); current store hero "SPECIES. SEX. AGE." |
| Suggestions from the birds where the photo was taken | Photo ID candidate list from the range pack (iOS `MultiModelCandidateBuilder.swift:65`) |
| Sound ID runs on the phone, works without a signal | Sound ID v2 (Perch) is on-device (iOS prefetch, Android install-time); v1 fallback is on-device too |
| Example recordings to compare | 5.9.0 What's New (approved) |
| Several species in one recording; Academy daily challenges and mini-games; courses with Chirp Nook and The Nature Educator | owner, 2026-12-06 ("All these are true, trust me"); all three were in the old listing |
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
