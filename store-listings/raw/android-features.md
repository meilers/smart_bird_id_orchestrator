# Smart Bird ID Android: fact sheet for the Play listings (read-only audit, 2026-12-02)

Sources, read without switching any branch:
- **Live (3.16.0, 383):** worktree `~/Developer/Sobremesa/SmartBirdID/smart_bird_id_android-release-3.16.0` at `f55f849cc` (= `origin/main`).
  Paths below are relative to it. `SB/` means `SmartBirdID/`.
- **3.17.0 (coming):** branches `feature/journal-readback` (`63ba8a677`), `feature/n1-rive-models` (`49b89d5bc`),
  `feature/n2-medal-xp` (`cf32c8a27`), `feature/n3-pro-invite` (`1aceee8f0`), `feature/n4-caf-playable` (`99ee71b32`),
  `feature/n5-catalog` (`411ed6a5b`), `feature/n7-whats-new` (`005d678c7`, no commits of its own; the work is
  **uncommitted** in worktree `smart_bird_id_android-r875-n7`).
- Version: `SB/app/build.gradle.kts:58-59` (`versionCode = 383`, `versionName = "3.16.0"`). Editions:
  `SB/app/build.gradle.kts:139-185` (na/eu/au → `com.smartbirdid.na|.eu|.au`). minSdk 35 (Android 15+), per
  `_orchestrator/regional-matrix.md:7` (not re-measured).
- AU still on 3.14.0 on Play: **not verifiable from the repo.** Release steps upload NA, then EU, then AU
  (`_orchestrator/3.16.0-release-steps.md` §6c).

---

## 1. Features as users see them

Status key: **LIVE** = in 3.16.0 and on by default · **RC** = behind a Remote Config switch (key, app default,
`SB/app/src/main/res/xml/remote_config_defaults.xml:<line>`) · **3.17** = on a 3.17.0 branch · **NO** = not built.

| Feature | Status | Evidence |
|---|---|---|
| Tabs: Community, Journal, Identify, Academy, Profile | LIVE | `SB/app/src/main/res/menu/home_bottom_nav_menu.xml:9-31`; Community label `strings_community.xml:4`; shell `ui/shell/AppShell.kt` (rail on ≥600 dp, so tablets/foldables) |
| **Photo ID** (cloud, Gemini function per edition) | LIVE | `SB/app/build.gradle.kts:149-182` (`GEMINI_IMAGE_FUNCTION_URL` per region) |
| Photo ID offline "Best guess" (on-device TFLite, species only, only when cloud can't answer) | LIVE | `app/.../photoid/ondevice/OnDeviceGuess.kt:13-19` |
| Photo ID free daily limit screen (free 10 / Plus 50) | RC: `photo_id_server_free_limit_enabled` = false (:157); numbers `photo_id_free_user_daily_limit` 10 (:165), `photo_id_user_daily_limit` 50 (:161). Owner turns on per edition (release steps §1c) | `ui/store/PaywallBenefits.kt:7-8,32-45` |
| **Live camera ID** | NO (no CameraX `ImageAnalysis` anywhere in `app/src/main`) | grep |
| **Sound ID v2 (Perch 2 + head v2b)**, on-device, offline | LIVE: `bird_sound_id_perch_enabled` = true (:27) | models `SB/perch_models/src/main/assets/models/*.onnx` |
| Perch delivery | **install-time** Play Asset Delivery pack, NOT fast-follow (r709 reversed r603) | `SB/perch_models/build.gradle.kts:1-9,26`; `SB/app/build.gradle.kts:52` |
| Sound ID legacy (TFLite per edition) | in the build as the other path (Perch switch off) | `SB/app/src/{na,eu,au}/assets/BirdSoundClassifier10002500.tflite` |
| Sound ID "world" (no location mask) | RC: `sound_id_world_enabled` = false (:73) | |
| Sound ID session share video / caption | LIVE | `soundid/session/SessionVideoExporter.kt`, `ShareCaption.kt` |
| Describe a bird ("Bird Finder" / "Describe") | LIVE | `strings.xml:17` "Bird Finder", `:952` "Describe", `:958` tip |
| **Field guide** (all birds, colour filter, Regional / Continental / International sections by phone location) | LIVE | `ui/bird/BirdListFragment.kt:105-190`; `strings.xml:5` "Field Guide", `:12` "Filter by color" |
| Field guide from BirdCore range pack ("birds found around here") | RC: `birdcore_field_guide_enabled` = false (:64) | `BirdListFragment.kt:153-154`, `range/RangePackStore.kt` |
| World birds free (no lock on international birds) | RC: `all_birds_free_enabled` = true (:59) | `helpers/AllBirdsFree.kt:7-17` |
| Bird pictures: 400 px main photo per bird in the app; larger/extra photos hosted | LIVE (`catalog_images_enabled` = true, :48) | `modules/OnDemandModules.kt:11-16` |
| Bird songs/calls (reference recordings) | LIVE, downloaded on demand per module | `SB/soundsNA0/src/main/AndroidManifest.xml` (`dist:on-demand`), `modules/SongModules.kt` |
| Range maps | LIVE | `app/.../range/RangeMaps.kt`, `ui/map/` |
| Bird names in 25 languages (setting "Bird names") | LIVE | `res/values/language_entries.xml` (25 items), `strings.xml:350-351`, `res/xml/nearby_birds_settings.xml:110-116` |
| **Journal** (sightings with photos, videos, sounds; life list) | LIVE | `ui/journal/`, `ui/submit/` |
| Birding Journey (life list, milestones, firsts) | LIVE, every profile version | release steps §1d row "Birding Journey: none" |
| Garden/Backyard list (EU says "garden") | LIVE, Smart Bird ID+ (`MembershipBlocker.YARD_LIST`) | `ui/home/profile/HomeProfileFragment.kt:202`; EU words `SB/app/src/eu/res/values/strings.xml` |
| **Stickers** (in-app collectible bird stickers, "My Stickers", share sheet; sticker as avatar = Plus) | LIVE | `ui/birdies/StickerShare.kt`, `BirdieFragment.kt:123` (AVATAR blocker) |
| **Community** tab: feed, Nearby with "Choose a place", likes, comments, follow, share; videos full screen with sound | LIVE: `community_feed_v2_enabled` = true (:99) | `ui/community/*`, `CommunityVideoActivity.kt`, `CommunityManualPlace.kt` |
| Block | RC: `block_enabled_android` = true (:105) | |
| Report | RC: `report_enabled_android` = **false** (:111) | |
| Posting to the community | Smart Bird ID+ (`FEED_SHARING`) | `ui/submit/SubmitFragment.kt:1655` |
| Community media on the **bird page** (Photos/Videos from the community) | **NO in 3.16.0**: the bird page's Photos/Videos open a Google Images/Videos search; nothing in a release build reads `featured*` | `git show feature/n5-catalog:_orchestrator/catalog-screen-plan-android.md` lines 8-11. Owner, 2026-11-02 (orchestrator `HANDOFF.md:611`): "Android has no community media yet" |
| Medals and Featured | LIVE as **display only**: medal seal / Featured chip on posts, medal counts on profile, medals page; awarding is server-side (editors), no in-app action | `_orchestrator/r819-report.md:41`; `ui/medals/MedalsLandingPageActivity.kt:98` (MEDALS blocker) |
| Recognition paused while community is on Bird Platform | hides "Get featured" row | `PaywallBenefits.kt:9,59`; `r820-report.md:124` |
| **Profile v3**: level, XP, milestones (free); "Smart Bird ID+ stats" (year over year, species by month, first of season) | RC: `profile_v3_enabled_android` = false (:145); owner sets **true** at go-live (release steps §1b) | `strings_profile_v3.xml:4-34` |
| Profile v2 | RC: `profile_v2_enabled_android` = false (:140), not this release | |
| **Your year in birds** (Journal card, Dec 1 – Jan 15) | RC: `year_in_birds_enabled_android` = false (:150); owner sets true at go-live (§1b) | `strings_year_in_birds_v2.xml:6-25` |
| **Dark mode** (app-wide) | LIVE: `dark_mode_enabled_android` = true (:134, kill switch); `res/values-night/` | release steps line 24-25 |
| Onboarding with the edition's bird (NA Northern Cardinal, EU European Robin, AU Superb Fairywren), Google sign-in offer | LIVE (new installs) | `SB/app/src/{na,eu,au}/res/values/strings_onboarding_hero.xml`; `ui/onboarding/OnboardingFollowUpActivity.kt:232-235` |
| **Widget**: one "Identify" home-screen widget | LIVE | `AndroidManifest.xml:246-256`; `strings.xml:971-972` |
| **App shortcuts**: Photo ID, Sound ID, Search birds, Share app (same in all editions) | LIVE | `SB/app/src/na/res/xml/shortcuts.xml:11-51`; `strings.xml:998-1005` |
| Bird Academy quizzes (Beginner/Intermediate/Advanced; image and sound questions) | LIVE; full Academy = Plus | `models/QuizLevel.kt:11-12`; `ui/quiz/` |
| Monthly hoodie giveaway | LIVE: `show_contest` = true (:33) | `strings.xml:374,962` |
| **Backup / sync** | **Unclear — don't claim.** Paywall row "Back up and sync your birds" shows (`paywall_backup_benefit_android` = true, :169), but `allowBackup="false"` (`AndroidManifest.xml:16`) and release steps say "Android keeps no backup of it" (`3.16.0-release-steps.md:12`). Cloud backup runs through Bird Platform's outbox for moved accounts only; `platform_switch_enabled_android` = false (:124), move days Jan 6/7/11 | `account/SignOutFlow.kt:25-58` |
| Account deletion | LIVE | `account/DeleteAccountFlow.kt`, `ui/account/DeleteAccountActivity.kt` |
| Ads | NO (no ads SDK in app) | grep `MobileAds|AdView|play-services-ads`: none |
| Siri / App Intents, iMessage stickers | NO (iOS only) | |

### Coming in 3.17.0 (branches)
| Item | Status | Evidence |
|---|---|---|
| **Bird catalog** per species (Photos / Videos / Sounds tabs, form chips, Featured → Medal → catalog order; free sees first 3 then a Plus card; Plus sees all) | built | `feature/n5-catalog` `476cbb2da`, `260345d51`; RC `catalog_free_items_per_bird` = 3 (new in defaults) |
| **XP for medals** (50 per medal) and Featured 100 (ready, waits for Cloud's level field) | built | `feature/n2-medal-xp` `caf56bbc6`, `cf32c8a27` |
| **Smart Bird ID+ invitation** after a level-up | built, RC `pro_invitation_after_level_up_android` = false | `feature/n3-pro-invite` `1aceee8f0` |
| **"What's new"** screen after an update | written, **uncommitted** | worktree `smart_bird_id_android-r875-n7`: `ui/whatsnew/WhatsNew.kt`, `res/values/strings_whats_new.xml` |
| Sound that can't play says so | built | `feature/journal-readback` `18f3aab0c` |
| Journal read-back from Bird Platform (moved accounts) | built, invisible until move | `feature/journal-readback` `e25f2079f`, `6792db7a3` |
| Rive animated birds | NO (docs only, "Android bundles no Rive model yet") | `feature/n1-rive-models` `49b89d5bc` |
| Playing iPhone CAF sounds | plan only, "nothing built" | `feature/n4-caf-playable` `99ee71b32` |

### Per-edition differences
- Same code and same feature set in all three. Differences: package / Firebase project / Gemini region
  (`build.gradle.kts:139-185`), onboarding hero bird, EU "garden" wording, AU/GB "favourite" (giveaway), Photo ID offline model,
  legacy Sound ID model, song modules, deep-link scheme (`sbid`, `sbid-eu`, `sbid-au`).
- India: no Android app (`regional-matrix.md:7,17`).

---

## 2. Numbers measured from bundled data and models

Commands (from `~/Developer/Sobremesa/SmartBirdID/smart_bird_id_android-release-3.16.0/SmartBirdID`):

```bash
DB=database/src/main/assets/databases/smartbirdid.sqlite3
sqlite3 $DB "select count(*), sum(na=1), sum(eu=1), sum(au=1), count(distinct family) from Species"
#  2467 | 928 | 463 | 778 | 193
python3 -c "import sqlite3;db=sqlite3.connect('$DB');print(sum(max(1,len([x for x in (t or '').split(',') if x.strip()])) for (t,) in db.execute('select traits from Species')))"
#  3353   (birds incl. sex/age forms; matches BirdManager.kt comment "3,353 birds")
for f in na eu au; do unzip -p app/src/$f/assets/BirdImageClassifier.tflite labels.txt | grep -c . ; done        # 563 / 320 / 418 labels
for f in na eu au; do unzip -p app/src/$f/assets/BirdImageClassifier.tflite labels.txt | sed 's/ (.*//' | sort -u | grep -c . ; done  # 405 / 239 / 356 species
for f in na eu au; do unzip -p app/src/$f/assets/BirdSoundClassifier10002500.tflite probability_labels.txt | grep -c . ; done  # 67 / 42 / 59
python3 -c "import json;print(len(json.load(open('app/src/main/assets/perch/head_classes_v2b.json'))))"   # 10298
ls cvo/src/main/res/drawable | wc -l       # 3387 bird pictures in base (53 MB)
for e in NA EU AU; do find sounds${e}*/src/main/assets -type f -name '*.mp3' | wc -l; find sounds${e}*/src/main/assets -mindepth 1 -maxdepth 1 -type d | wc -l; du -ck sounds${e}*/src/main/assets | tail -1; done
find app/src/main/assets/birdcore/media -type f | wc -l    # 605 (11 MB)
```

| Number | Value | Notes |
|---|---|---|
| Species in the app's bird list (all editions, one global DB) | **2,467** species, **3,353** birds incl. forms, 193 families | How editions limit species: they **don't** limit the list. Every edition loads all rows (`SpeciesDao.kt:23`, `BirdManager.kt:84-160`). The field guide sorts them into Regional (phone location + season, `Species+SmartBirdID.kt:46-100`; or range pack when `birdcore_field_guide_enabled`), Continental (edition flag column) and International (`BirdListFragment.kt:153-172`). Flag-column counts 928/463/778 are only the "Continental" section; the owner's rule is location, so don't quote them as edition species counts. |
| Photo ID (cloud) | no fixed class list in the app | Gemini; candidates checked against the app's list |
| Photo ID offline model | NA 563 labels / 405 species; EU 320 / 239; AU 418 / 356 | `OnDeviceGuess.kt:14-15` |
| Sound ID v2 head | 10,298 classes; 2,388 match an eBird code in the app's DB (2,450 rows have codes) | results are limited by location unless `sound_id_world_enabled` |
| Sound ID sound types | 573 types, 194 species | `3.16.0-release-steps.md` "Bird data" paragraph (BirdMedia `5b69566d9`) |
| Legacy Sound ID model | NA 67 / EU 42 / AU 59 species | |
| Bundled sound samples (base) | 605 files, 11 MB ("598 sounds across 197 species" per release steps) | `app/src/main/assets/birdcore/media` |
| Song modules (on demand) | NA 2,744 recordings / 774 species / 469 MB in 45 modules; EU 1,172 / 438 / 479 MB; AU 1,539 / 606 / 737 MB | source-asset sizes, not Play download sizes |
| Bird pictures in base | 3,387 (400 px) + per-edition overrides NA 38 / EU 39 / AU 42 | |
| Perch models (install-time pack) | 24.9 MB + 31.7 MB = 56.6 MB, uncompressed | `perch_models/src/main/assets/models/` |
| BirdCore facts pack (on demand) | 10 MB | `birdcore_facts/build.gradle.kts:18` |
| Day-one download (NA, Pixel 8) | 186.1 MB, measured r711 (2026-11-01), **stale** | `_orchestrator/release-limits.md:12`. Re-measure on 383 before quoting. |
| Bird-name languages | 25 | `language_entries.xml` |

---

## 3. Monetization (exact UI strings, `SB/app/src/main/res/values/strings.xml` unless noted)

- **Name:** "Smart Bird ID+" (`:1058`, `strings_profile_v3.xml:33-34`). Lifetime = "Smart Bird ID+ Personal"
  (`:1088-1089`). Old strings still say "membership" / "Become a member!" (`:441,464-473`) and Play product titles
  "Premium (Yearly)" / "Premium (Monthly)" (`:505-506`). No Family plan on Android (`PaywallBenefits.kt:15`).
- **Products** (`SB/app/src/na/java/com/smartbirdid/app/constants/SBIProduct.kt:12-23`, same shape for eu/au):
  `com.smartbirdid.{na|eu|au}.pro.month`, `.pro.year` (subscriptions), `.pro.lifetime` (one-time, never consumed;
  **"TODO(owner): confirm created in Play Console… the paywall's Lifetime link stays hidden"** until Play returns it,
  `:20-23`). Legacy one-time: `remove_ads`, `unlimited_identifications`, `songs_photos_and_videos`, `extra_quizzes`, `all_in_one`.
- **Paywall:** title "Smart Bird ID+", "Take your birding further.", "Cancel anytime." (`:1058-1060`). Plans "Monthly" /
  "Annual" (`:1069-1070`), "%1$s / month · billed yearly", "Save %1$d%%" (`:1073,1076`).
- **Benefit rows, in order** (`PaywallBenefits.kt:51-61`; strings `:1061-1068`, `strings_paywall_v2.xml:4-11`):
  1. "More Photo IDs every day" / "Up to %1$d Photo IDs a day (free: %2$d)." — only when the free limit is enforced;
  2. "Share your discoveries with the community" / "Post your photos, videos, sounds & stories.";
  3. "Get featured & earn medals" / "Your best contributions can appear in our bird library." — hidden while recognition is paused;
  4. "Every quiz and course in the Academy" / "Learn more about the birds you discover.";
  5. "Discover insights from your birding journey" / "See your stats, trends & milestones come to life." — only with Profile v3;
  6. "Back up and sync your birds" / "Keep your sightings safe on all your devices." — or, if that row is off, "Nearby bird alerts" / "Get an alert when someone spots a bird near you."
- **Gated (Plus):** posting to the community, comments/likes, following, medals, sticker as avatar, Garden/Backyard
  list, full Academy, Plus stats, bird alerts, backup (`MembershipBlocker` sites listed in §1; `ProSubscribeFragment.kt:554-561`).
  **Free:** Photo ID, Sound ID (Sound ID has no daily limit, `:201-202`), field guide incl. world birds, Journal, XP/levels/milestones
  ("Your XP and levels stay free", n3 branch), stickers.
- **Trial:** no fixed trial text. Shown only if Play's offer has a free phase: "%1$d-day free trial" (plurals `:1103-1106`,
  also weeks/months), CTA "Start free trial" (`:1078`), "then %1$s/month" / "then %1$s/year" (`:1074-1075`). Lifetime:
  "Pay once. Enjoy Smart Bird ID+ Personal forever.", "Get Lifetime · %1$s", "One-time purchase. No free trial." (`:1088,1092-1093`).

---

## 4. Wording rules found in `_orchestrator/`

- **No "ornithologists"** in any language; a unit test enforces it: "`NoOrnithologistsR862Test` fails on 'ornitholog',
  'ornitólog' or 'ornitolog' in every module's and flavor's values files" (`_orchestrator/r862-report.md:96-103`). Medal text
  became "Smart Bird ID awards medals…".
- **Paywall never promises:** "the world's birds (they stay free, owner r860), family sharing (Android has no family plans),
  field trips or 'a team of ornithologists' (r859, r860), a fixed trial text (r859)" (`SB/app/.../ui/store/PaywallBenefits.kt:15-16`).
  No fixed Photo ID numbers in text; they come from Remote Config (`:7-8`; `r860-report.md:92`).
- **"Get featured & earn medals"** / "Your best contributions can appear in our bird library." (`_orchestrator/owner-specs/subscription-screen-redesign.md:53`).
- **Catalog vs medal vs featured** (`feature/n5-catalog:_orchestrator/catalog-screen-plan-android.md:30-41`): levels
  `CATALOG < MEDAL < FEATURED`; Featured has a "Featured" ribbon (100 XP), Medal a seal (50 XP), catalog none (0). An item
  with no level reads as CATALOG, so nothing is "featured" until Cloud adds the field.
- "may feature favorites": **not found** in the Android repo; only in the orchestrator's `store-listings/brief.md:73`.
- What's New words must match app strings: "Birding Journey", "Nearby" (`release-notes/android-3.16.0.md:20`). Photo ID
  limit wording: "a day", never "until midnight"/"tomorrow" (`PaywallBenefits.kt:46-48`).

---

## 5. Shipped locales
- App UI: **en, es, fr** (`res/values` 1,243 strings; `values-es`, `values-fr` 1,198 each). `values-en-rGB/-rAU/-rIN`
  hold only 2 "favourite" strings. Same in all three editions (no `localeFilters`/`resConfigs` in `app/build.gradle.kts`).
  Flavor overrides exist in `values`, `values-es`, `values-fr` only.
- Bird names: 25 languages (§2).

---

## 6. Existing Play material and screenshot tools
- `_playStore/au/en/phone/Screenshot_1609637270.png`, `…1609638827.png` (1080×2280) and `tablet/…1609640079.png`,
  `…1609640271.png` (1800×2560): AU English only, last commit `a16134517` 2021-01-19. **Stale.** No listing text or feature
  graphic anywhere in the repo.
- `_orchestrator/promo_frame_android.png`, `cover_frame_android.png` (`94c3209f4`, 2026-08-29); `promo_frame_android_STALE_r357.png`;
  `_orchestrator/brand/` (`smartbirdid.png`, `bird-head.png`, `paywall-hero/`, 2026-10-07).
- **Harness:** `SB/app/src/androidTest/java/com/smartbirdid/app/layout/LayoutR855DeviceTest.kt`: each screen at 8 sizes
  (n0 default/largest, small/large phone, 7"/10" tablet, foldable folded/open; `:31-39`) in light and dark; `-e sizes …`,
  `-e screens year|pv3|onb` (`:86-95`); needs `JourneyR855DeviceTest#seed` first (which uploads to the signed-in account, `:23,90-91`).
  Runs on the **real device** ("no emulator (they freeze)", `:15`). PNGs to the app's external files dir `r855-layout/`.
  `FeedPostsR857DeviceTest.kt` shoots Feed cards from **debug sample posts** (nothing written to any server).
- **Debug switches** (`adb shell settings put global …`, debug builds): `sbi_debug_profile_v3_demo`, `sbi_debug_owned`,
  `sbi_debug_paywall`, `sbi_debug_year_in_birds(_month, _v)`, `sbi_debug_community_posts/_samples_only/_samples_r857`,
  `sbi_debug_region`, `sbi_debug_location`, `sbi_debug_onboarding_preview`, `sbi_debug_journey_preview`, `sbi_debug_quiz_seed`,
  `sbi_debug_widget_card`, others. `DemoNotInReleaseR862Test` keeps demo data out of release.
- Fixtures: `_orchestrator/profile-v3-fixture.json`, `profile-v3-fixture-ios.json`.
- **AVDs** (`~/.android/avd`): `r645_api35` (1080×2400, API 35), `sbi_r869_au` (1080×2400, API 35, used for AU onboarding in
  release steps §9b), `r585_api36_tablet` (1600×2560, API 36), `r398_api35`, `r712_lowmem_2g`, `splash_small_api33`,
  `Pixel_6_API_33`, `Pixel_6_Pro_API_31`, `Pixel_4(a)_API_31`, `Pixel_3a_API_30`, `7.6_Fold-in_with_outer_display_API_33`.
  Real device: Pixel 8 "N0" `39051FDJH005N0`.
- **Test accounts:** a "test account" is used on N0 (`r863-report.md:118-135`, `r865-report.md:93`) and Play "tester account"
  (`SHIP_CHECKLIST.md:260`). No credentials read or printed.

---

## 7. What's New texts
- **3.16.0:** approved by the owner 2026-11-30, `_orchestrator/release-notes/android-3.16.0.md:24-175` (NA/EU set and an AU set
  that opens with "More birds recognised in Australia and New Zealand."; en-US/GB/AU, fr-CA/FR, es-ES/419, all ≤ 500 chars).
  English NA/EU: Level up…XP · Smart Bird ID+ stats · Your year in birds, until Jan 15 · Birding Journey · Dark mode, and
  Community videos full screen with sound · A fresh welcome, with a bird from your region · Nearby: choose a place · Bug fixes.
  Each line's switch: release steps §1d (`3.16.0-release-steps.md:110-127`).
- **3.17.0 Play release notes:** not written (no `android-3.17.0.md` on any branch).
- **3.17.0 in-app "What's new"** (DRAFT, uncommitted, `r875-n7/SB/app/src/main/res/values/strings_whats_new.xml`): "The Feed —
  See the birds the community shares, and share your own." · "Your Journal — Your sightings and your bird list, together in
  one place." · "Each bird's catalog — Photos, videos and sounds the community shared of every bird." · "XP for medals — Each
  medal an editor gives your posts earns 50 XP." (es/fr files present).

---

## Flags for the listing writer
1. Don't claim community photos/videos on the bird page for 3.16.0; that is 3.17.0's catalog.
2. Don't claim backup/sync on Android until it's confirmed (contradiction above).
3. Don't claim Report (off by default) or live camera ID.
4. Perch is install-time on Android, against AGENTS.md's "fast-follow" rule (owner's r709 decision). Update the standing rule.
5. The Lifetime product id is marked "TODO(owner): confirm created in Play Console". Check Play before naming Lifetime.
6. Old "membership"/"Premium" strings are still in the app; the listing should say "Smart Bird ID+".
