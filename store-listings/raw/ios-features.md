# Smart Bird ID iOS: fact sheet for store listings (read-only audit, 2026-12-02)

Repo: `~/Developer/Sobremesa/SmartBirdID/smart_bird_id_ios` (called IOS below). The main checkout is 410 commits behind
origin, so everything was read from git refs:
- **5.7.0 (live)** = tag `ios-5.7.0-751` (946091b824, 2026-11-23)
- **5.9.0 (in review, build 770)** = `origin/main` = `0b50a514b1`. Paths with no ref are at origin/main.
- **5.10.0 (in progress)** = local branches `feature/journal-readback`, `feature/n1`–`n5`. They all sit on 244f0d3ec7 (r883), which is not on main.

There are no 5.7.1, 5.8.0 or 5.9.0 tags. 5.7.1 and 5.8.0 never shipped: "OWNER DECISION: skip iOS 5.8.0 … Everything
ships in 5.9.0" (ORCH `HANDOFF.md:1262`; IOS `_orchestrator/5.9.0-whats-new.md:5-6`). So everything below marked "new in
5.9.0" is new for store users since 5.7.0.

Every Remote Config (RC) value is the **in-app default**: the `remoteConfigDefaults` dictionary at
`Common/AppDelegate.swift:1368-1411`. Live console values were not checked. Each edition has its own Firebase project,
so each edition's RC is set separately (`Core/DataProvider/FirebaseCloud/FirebaseEnvironment.swift:122`). Code paths are
relative to `SmartBirdID/SmartBirdID/`.

---

## 1. Features as the user sees them

The tab bar is the same in 5.7 and 5.9: **Feed** (or "Nearby" when the feed switch is off) | **Journal** | **Identify** | **Academy** | **Profile**
(`Common/UI/Main/View/ProTabBarController.swift:92-116`).

| Feature | Status | Evidence / notes |
|---|---|---|
| **Photo ID** | Live 5.7 | `Common/UI/Identify/View/PhotoIdViewController.swift:8-10`. The ID is done by a **cloud multi-model** pipeline (`Common/Core/MultiModelPhotoID/*`). The bundled on-device Core ML model is used only as a labelled "Best guess" when the cloud can't answer. **Offline gives a best guess, not the full result.** |
| Photo ID daily cap | 5.9 paywall line | Free 10 a day, Smart Bird ID+ 50 a day (`SubscriptionStoreView.swift:1597-1599`, RC `paywall_photo_ids_free`=10 / `_plus`=50). The server enforces it. Per `_orchestrator/paywall-v2-plan.md:11` it was not enforced yet ("everyone gets 50 today"), with enforcement planned in the Dec 4–7 Cloud deploy (`:615-616`). UNVERIFIED whether that is live. |
| Photo ID worldwide | Switch, off | RC `photo_id_world_enabled`=false (`Common/Core/Managers/WorldCoverage.swift:19-21`) |
| Visual Intelligence (camera / on-screen search) | Switch, off | RC `visual_intelligence_enabled`=false (`Common/AppIntents/VisualIntelligenceGate.swift:17-19`) |
| **Sound ID v1** (legacy, on-device) | Live 5.7 | 3 Core ML models per edition, `SmartBirdID-{ED}/Resources/{ED}BirdsSoundClassifier{10001500,15002000,20002500}.mlmodel`. Used on iOS < 26 (`Common/Core/SoundIDv2/SoundIDv2Coordinator.swift:292`). |
| **Sound ID v2 "Perch 2"** | Live 5.7, iOS 26+ | RC `bird_sound_id_perch_enabled`=true and `bird_sound_id_perch_v2_head`=true at both refs (AppDelegate 5.9 :1369-1370, 5.7 :1359-1360). The model is **not in the binary**. It arrives as a Background Assets pack, with a foreground download as fallback, then runs on-device (`Common/Core/SoundIDv2/PerchModelStore.swift:1-22`). Input is a **live recording** only; file import is debug-only (`SoundIDv2DebugPanel.swift:121`). |
| Sound ID worldwide | Switch, off | RC `sound_id_world_enabled`=false (`WorldCoverage.swift:20`) |
| "Better Sound ID: clearer results, example recordings to compare" | New 5.9 | `_orchestrator/5.9.0-whats-new.md:17`. Compare sounds started in 5.7.0 (`5.7.0-release-steps.md:157-163`). |
| Sound ID: unlimited | Live 5.7 | String "Hearing it sing? Sound ID still works, with no limit." (`LocalizableNew.xcstrings:41623`) |
| **Field guide / bird pages** (photos, songs/calls, range map, seasons) | Live 5.7 | Hosted catalog photos: RC `catalog_images_enabled`=true (`Common/Core/Managers/CatalogImages.swift:26-27`). Some catalog images are **AI-generated and labelled as such** (`CatalogImages.swift:13`). Range map card: `Common/UI/Bird/View/BirdViewController.swift:203`. |
| Field guide on every BirdCore species | Switch, off | RC `birdcore_field_guide_enabled`=false (`Common/Core/Managers/FieldGuide.swift:22-23`) |
| Nearby / Backyard / Regional lists by location | Live 5.7 | Only in 90 countries with mapped ranges (`Common/Core/Constants/SBIConstants.swift:48`; list in §2) |
| All birds free, unlimited saves | Live 5.7 | RC `all_birds_free_enabled`=true (`Common/Core/Helpers/FeatureHelper+PaywallRule.swift:5-19`) |
| **Journal** (sightings, Life list / Yard list / Year) | Live 5.7 | `Common/UI/Profile/View/ProfileSectionHeaderView.swift:26-34`. EU says "Garden list" (:30). |
| Birding Journey (profile) | New 5.9 | `Common/UI/Profile/View/BirdingJourney.swift` (not in 5.7) |
| **XP / levels / milestones (Profile v3)**, "Deeper stats" for Smart Bird ID+ | New 5.9, **switch off by default** | RC `profile_v3_enabled_ios`=false (`Common/UI/Profile/View/ProfileV3.swift:18-19`). Turned on in the console on release day (`_orchestrator/5.9.0-release-steps.md:56,323`). XP rules: `ProfileV3Rules.swift:16-40` (e.g. 100 XP for a new species). |
| **Year in Birds** (5 cards, until Jan 15) | New 5.9, **switch off by default** | RC `year_in_birds_enabled_ios`=false (`Common/UI/Journal/YearInBirds.swift:22-23`). Turned on on release day (release-steps :55,323). |
| **Dark mode** (follows the phone) | New 5.9 | `Common/AppAppearance.swift:13-15`. RC `dark_mode_enabled_ios`=true is a kill switch. Merged from `r855-dark`; branch `plan/dark-mode` is plan-only and not merged. |
| New onboarding ("a bird from your region") | New 5.9 | `Common/UI/Onboarding/View/Onboarding58.swift`, used at AppDelegate.swift:1320 |
| New subscription screen | New 5.9 | `SubscriptionStoreView.swift` (see §3) |
| **Community feed** (For You / Following / Nearby; post photos, videos, sounds, stories) | Live 5.7 | RC `community_feed_v2_enabled`=true (`Common/UI/Feed/View/CommunityFeedGate.swift:13-14`) |
| Full-screen Community videos with sound | New 5.9 | `Common/UI/Feed/View/CommunityVideoViewer.swift` (not in 5.7) |
| Block a user | Live 5.7 | RC `block_enabled_ios`=true (`CommunitySafety.swift:26-28`) |
| Report a post | Switch, **off** by default | RC `report_enabled_ios`=false (`CommunitySafety.swift:25,27`) |
| **Medals** ("Outstanding Photo, Video, Sound Recording and Exceptional ID") | Live: given by the team | Medals are set from Debug tools (`Common/UI/Feed/View/MediaMedalWrite.swift:5`). Paywall line at `SubscriptionStoreView.swift:343`. |
| "Get featured" (in the bird library) | Live: wording only | Paywall row (`xcstrings:65723/65603`) |
| Academy (quizzes, games, courses) | Live 5.7 | Academy tab; its extra content is Smart Bird ID+ |
| **Widgets** | Live 5.7 | Identify home-screen widget (systemMedium, accessoryCircular) plus Control Center controls for Sound ID and Photo ID (`SmartBirdID/SmartBirdID-Widget/Shared/IdentifyWidget.swift:46-57,67,84`) |
| **Siri / Shortcuts / Spotlight** | Live 5.7 | 4 App Shortcuts: Photo ID, Sound ID, Describe a bird, Search birds (`Common/AppIntents/SmartBirdIDShortcuts.swift:12`) |
| iMessage stickers | Live 5.7 | `SmartBirdID-Stickers` target. Old paid packs only for existing buyers (`FeatureHelper.swift:24-25`). |
| Rich notifications | Live 5.7 (NA/EU/AU); IN added for 5.9 | `SmartBirdID-Notif-{ED}` targets. The India note is from 5.8.0-whats-new.md and was not re-verified in build phases. |
| Sign in with Apple / Google (anonymous by default) | Live 5.7 | `Common/UI/Member/View/MemberLinkAccountViewController.swift`. **No email sign-in.** A Settings → Account row is new in 5.9. |
| Backup and sync of the journal | Live 5.7, **Smart Bird ID+ only** | Firestore sync (`Common/Core/Operations/SyncSightings.swift`; `ProTabBarController.swift:39`) |
| Account deletion | Live 5.7 | `Common/Core/Helpers/AccountDeletion.swift:120` |
| Bird Platform account move / Community on platform | Switch, off | RC `platform_switch_enabled`=false (`PlatformSwitch.swift:18-19`); `community_platform_enabled`=false (`PlatformCommunity.swift:32-33`) |
| Contest promo | Switch, on | RC `show_contest`=true (AppDelegate.swift:1371) |
| **iPad** | Runs on iPad, **portrait only** | TARGETED_DEVICE_FAMILY "1,2". UIRequiresFullScreen and portrait only (`SmartBirdID-NA/Info.plist:300-303`). |
| **Apple Watch** | **Not built** | No watchOS target in project.pbxproj |
| Live Activities | Not built | No ActivityKit |
| Ads | **None** | "the app has no ads" (`FeatureHelper+PaywallRule.swift:47`); no ad SDK in the code or pbxproj |

### Coming in 5.10.0 (branches only; none of this is on main)

| Item | Branch / sha | Gate |
|---|---|---|
| Journal read back from Bird Platform; Hide location / In yard privacy fixes | `feature/journal-readback` 6af50351b4 | Only for moved accounts, so behind RC `platform_switch_enabled`=false; also needs Smart Bird ID+ |
| Medals earn XP (50 each); the level never goes down; Medals / Featured rows on the level page | `feature/n2-medal-xp` 16aa06875c | Inside Profile v3 (`profile_v3_enabled_ios`) |
| One quiet Smart Bird ID+ invitation after a level-up | `feature/n3-pro-invite` f167c0087e | RC `pro_invitation_after_level_up_ios`=false (`ProfileV3Delight.swift:1098-1099` on that branch) |
| iPad turns to all 4 orientations | `feature/n4-ipad-landscape` e20a98234a | No switch. The commit says "Not ready alone for January" (steps 2-5 of `_orchestrator/ipad-landscape-plan.md` remain). |
| **Bird catalog**: each bird page gets "From the community" photos, videos and sounds with form chips; the post chip "Featured" is renamed **"Medal"**; push texts say "catalog" | `feature/n5-bird-catalog` 8235b9755e | No RC key. Editor actions are Debug-only (`-R884Catalog`, `CommunityCuration.swift:995`). |
| Rive bird models | `feature/n1-rive-models` efd4f735cb | Docs only; nothing for users |
| N6 iPhone Duo / resizability | **Not started** (no branch or commits) | ORCH HANDOFF.md:1379-1380 |
| N7 "What's new" screen | **Design draft only** (`~/Library/Developer/r68x-work/r884/n7-whats-new-draft.md`, untracked) | — |

### Per-edition differences (compile flags NA/EU/AU/IN)

All four editions have the same features. The only differences:
- Each edition bundles its own ML models (§2) and has its own home continent (`Species+SmartBirdID.swift:375-386`).
- EU says "Garden list" where the others say "Yard list" (`ProfileSectionHeaderView.swift:30`).
- Community filter: NA/EU have "Gamebirds", AU/IN have "Parrots" (`CommunityFilters.swift:159`).
- Sound ID scope default: AU shows all birds, the others show songbirds (`Core/Main/AppSettings.swift:149`).
- NA uses imperial units for en-US (`AppSettings.swift:115`).
- NA only: Bird of the Day "away from home" banners (`BirdType.swift:877`).
- Each edition has its own bird-group browse list (`Common/Core/Models/BirdType.swift:151-176`).
- AU 5.9 What's New has an extra line (§7).

---

## 2. Numbers (measured)

**Bird list (bundled `Common/Resources/smartbirdid.sqlite3`, the same file in all editions, unchanged in species count since 5.7.0)**

```
git show origin/main:SmartBirdID/SmartBirdID/Common/Resources/smartbirdid.sqlite3 > main.sqlite3
sqlite3 main.sqlite3 'select count(*), sum(na>0),sum(eu>0),sum(au>0),sum(asia>0),sum(sa>0),sum(af>0) from Species'
-> 2467 | 928 | 464 | 783 | 626 | 390 | 387        (Characteristics rows = bird forms: 3114)
```

How the app limits species:
- Every edition loads all 2,467 species. The loader has `#if NA || EU || AU || IN // keep all` (`Common/Core/Managers/BirdManager.swift:1343-1347`).
- The **edition** only sets the "home continent" scope: `isContinental` is `na` for NA, `eu` for EU, `au` for AU and `asia` for IN (`Species+SmartBirdID.swift:375-386`). Everything else is "international" (:388).
- **Location** sets the regional and country lists, via `isRegional(isoCountryCode:isoAreaCode:)` (`BirdManager.swift:698-713`). These lists exist only in the **90 countries** in `SBIConstants.rangeAddedCountries` (`SBIConstants.swift:48`). Outside them, the regional list falls back to "international" (`BirdManager.swift:701`).
- Home-continent counts per edition: NA 928, EU 464, AU 783, IN 626 (asia flag). **Regional counts depend on the user's location.** Per-country coverage is in `raw/coverage-by-country.csv`.
- Usable claim: "2,400+ species" is in the data. "928 North American" etc. are home-continent counts.

The 90 mapped countries: AD AG AI AO AR AT AU AW AX BB BE BL BO BQ BR BS BW BZ CA CH CL CO CR CU CW DE DK DM DO EC ES FK FR GB
GD GF GP GR GT GY HN HT IE IN IT JM JP KE KN KY LC LI LU MA MC MF MG MQ MS MX MZ NA NI NL NO NZ PA PE PG PL PR PT PY RO SE SR
SV SX TC TT TZ UA US UY VC VE VG VI ZA ZM.

**On-device ML models** (origin/main; byte-identical to 5.7.0 for the image models). Method: the class-label string vector was read from each
.mlmodel protobuf with a small Python walker (scratchpad `pb.py`); species = label with "(male)" etc. removed.

| Edition | Photo ID fallback model: classes / species | Sound ID v1 models (3): species (union) |
|---|---|---|
| NA | 583 / 426 | 68 (68/68/67) |
| EU | 320 / 239 | 43 |
| AU | 418 / 356 | 59 (56/59/58) |
| IN | 373 / 293 | 41 |

- These are the **offline / fallback** models only. The cloud Photo ID species count is not in the client, so it was NOT measured.
- **Sound ID v2 (Perch)**:
  - The app itself displays "🌍 9,700+ species worldwide": `soundid.ux.why_species`, `Common/UI/SoundClassifier/View/SoundIDv2View.swift:894`.
  - Its source is Android's measured count, "9,706 distinct entries in the SHIPPED `head_classes_v2.json`". The owner kept "9,700+ species" (`_orchestrator/sound-id-stopped-actions-spec.md:1032-1038`). That file also warns "never claim" the raw 14,796, which includes non-bird sounds.
  - iOS downloads the model, so this was **not re-measured on iOS**.
  - What the user is offered is masked by region: e.g. "NA region mask (782 of 1,975 head classes)" for the older head (`_orchestrator/sound-id-signal-quality.md:610`). Worldwide Sound ID is off (above).
- Regional bird packs: `Common/Resources/BirdPacks/*.zip`, e.g. CanadaEast, AustraliaNorth, Brazil…; also `SmartBirdID/AssetPacks/`. How they are gated was not verified.

**Bundled media** (repo counts at origin/main; which files land in which edition's binary was NOT verified):
- `git ls-tree -r origin/main SmartBirdID/SmartBirdID/Common/Resources | grep -E '\.(mp3|m4a|wav|aac|caf)$'` gives **5,214 song/call files for 1,537 species** under `Common/Resources/Songs/`. The DB has 1,536 species with a `songs` value.
- Bird photo asset catalogs (imagesets): ALL 3,352, Extras 4,021, NA 1,014, AU 671, OR 627, EU 526, AF 353, SA 245.

**Languages**:
- 19 app locales in every edition: cs, de, en, en-AU, en-GB, en-IN, es, es-419, es-US, fr, fr-CA, it, nb, nl, pl, pt-BR, pt-PT, sv, zh-Hans.
- Sources:
  - pbxproj `knownRegions` (adds Base);
  - `Common/{locale}.lproj/Localizable.strings` ×19;
  - `SmartBirdID-{NA,EU,AU,IN}/{locale}.lproj/InfoPlist.strings` ×19 each;
  - `LocalizableNew.xcstrings` (785 keys, 784–785 per locale).
- Species common names: the DB has `comName` columns for 26 language variants. That is more than the UI languages, so **do not equate the two**.

---

## 3. Monetization (origin/main)

- **The brand is only "Smart Bird ID+".**
  - Paywall title `sub.header.title` = "Smart Bird ID+" (`Common/Resources/en.lproj/Localizable.strings:1820`).
  - Tagline "Take your birding further." (`xcstrings:68363`).
  - "Pro" and "Plus" appear only in product IDs and code.
- **Products** (`Common/Core/StoreKit2/Catalog.swift:143-194`): Monthly, Yearly, Monthly Family, Yearly Family, Lifetime, for each edition.
  - NA example: `com.sobremesa.SmartBirdID.proMonth`, `.pro`, `.pro.month.family`, `.pro.year.family`, `.pro.lifetime`.
  - Family plans cover up to 6 people (`SubscriptionStoreView.swift:220`).
  - Lifetime has a TODO: "confirm created in App Store Connect … placeholder IDs" (`Catalog.swift:150`). That is UNVERIFIED.
  - Old one-time products can be restored but are not sold (`Catalog.swift:115-139`).
- **Trial**:
  - The wording comes from each product's intro offer: "%lld-day free trial" / "%lld-month free trial" (`sub.trial.daysFree`, `xcstrings:96410`; logic at `SubscriptionStoreView.swift:1533-1564`).
  - The local .storekit test files have 2 weeks on yearly and 1 week on monthly. The real App Store Connect lengths were not verified.
  - Lifetime: "One-time purchase. No free trial."
  - Rule: "Never promise a trial to an ineligible user." (`_orchestrator/owner-specs/subscription-screen-redesign.md:93`)
- **Paywall rows, English, exact** (`SubscriptionStoreView.swift:1625-1636`):
  1. "%lld Photo IDs a day" / "Free: %lld a day". Shown only when RC `paywall_photo_id_line_enabled_ios` is on (default true).
  2. "Share your discoveries with the community" / "Post your photos, videos, sounds & stories."
  3. "Share Smart Bird ID+ with your family" / "Up to %d family members."
  4. "Get featured & earn medals" / "Your best contributions can appear in our bird library."
  5. "The Academy: extra quizzes, games & courses" / "Learn more about the birds you discover."
  6. "Deeper stats" / "Year over year, species by month and first-of-season dates." Shown only with Profile v3 on.
  7. "Back up & sync your sightings" / "Your journal safe on all your devices, plus nearby bird alerts." When RC `paywall_backup_benefit_ios` is off, this becomes "Nearby bird alerts".
  - Also on the paywall: "Cancel anytime."; "Shared sightings can earn rewards: Outstanding Photo, Video, Sound Recording and Exceptional ID."
  - Lifetime copy: "Pay once. Enjoy Smart Bird ID+ Personal forever."
- **Free tier**:
  - Every bird and all bird info (photos, sounds, videos), unlimited saves, and Sound ID with no limit (owner rule 2026-11-02, `FeatureHelper+PaywallRule.swift:5-11`).
  - Photo ID: 10 a day (the server cap, see §1).
  - Smart Bird ID+ adds community posting, the Academy extras, backup/sync, bird alerts, the 50/day Photo ID cap, and stats (Profile v3).
  - Contradiction: the plan says reading and liking the community is free (`paywall-v2-plan.md:13`), but `_orchestrator/paywall-rule/README.md:~22-33` says likes, comments and follows are "gated as today". Check before claiming free likes.
- **5.7.0 paywall** differed: it had community, featured, Academy and backup rows, with the family row only on the Family tab. There were no Photo ID, stats or alerts rows. Trial text read "%d-week free trial".

---

## 4. Wording rules (quoted)

From ORCH `store-listings/brief.md` (2026-12-02):
- "Never promise "ornithologists" or "experts always there", in any language." (:71)
- "Don't claim "deeper stats" unless the code shows them." (:72). They exist only with `profile_v3_enabled_ios` on.
- "Keep "Get featured & earn medals" and "may feature favorites". Never call a catalog item "featured"." (:73)
- "Translations are AI-written; never ask for translators." (:74)
- No members' names, posts, photos or places (:75-76).
- "No invented numbers" (:77).
- Never write "one app", "sunset", "surviving listing" (:17-18).

Other sources:
- ORCH `r760-design-addendum-2026-11-13.md:59`: "No "worldwide" wording anywhere (strings, empty states, onboarding, store text) until the platform source is on." This conflicts with the in-app string "9,700+ species worldwide".
- IOS `_orchestrator/5.9.0-whats-new.md:8-10`: no promise of experts, ornithologists, free limits or dates other than Year in Birds' window; "Smart Bird ID+" is never translated.
- IOS `_orchestrator/paywall-v2-plan.md:35,49`: no "field trips", no "ornithologists"; "Every line is something a person can do the day they subscribe. No "coming soon", no fixed numbers in text."
- IOS `_orchestrator/r868-report.md:35`, `r870-report.md:32-33`, `r871-report.md:50-55`:
  - The ornithologist promise was removed in every language and is enforced by the test `noOrnithologistInAnyLanguage`.
  - Support is "Questions? Email our support team."
  - The medal line is "Smart Bird ID awards medals to exceptional shared posts."
- ORCH `push_plan_2026-11-21.md:14`: no Pro wording in pushes unless the person opted in.
- 5.10 (N5): the post chip "Featured" is renamed "Medal"; the catalog is "From the community". So: medal ≠ featured ≠ catalog.
- No rule was found on "accuracy", "offline", "#1", "AI" or "free".

---

## 5. Localizations

The 19 locales in §2 ship in all four editions, identically. Store-text locales are set in App Store Connect and are not in the repo.

---

## 6. Store assets and capture harness

**Assets in the repo**
- There is no fastlane, Snapfile or metadata text in the repo.
- `_appStore/screenshots/{NA,EU,AU,IN}/{5.5,6.5,6.7,12.9}[/es|fr]/`: about 10 per folder. Files are dated mostly 2024-07; the last git change is 5fa7ee36aa (2024-07-14).
- `_appStore/appPreviews/SBI - {ED} - {size} - {lang}.mp4`: 2024.
- `_screenshots/screenshots/{na,eu,au,in}/{iphone,ipad}/{lang}/`: files dated 2026-07.
- `_screenshots/screenshots-png/*-stickers-*.png`: 2026-02.
- `_screenshots/SmartBirdIDScreenshots` and `AppPreview1`: Xcode projects from 2019.
- All of these show the **old UI**. None show dark mode, Profile v3, Year in Birds or the new paywall.

**Debug launch arguments for capturing screens** (Debug builds only):
- `-SBIProfileV3 YES` (`ProfileV3.swift:20`)
- `-SBIProfileV3Demo` (`ProfileV3Delight.swift:846`): the level page with a made-up birder, then a level-up
- `-SBIYearInBirds` / `-SBIYearInBirdsDecember` / `-SBIYearInBirdsJanuary` (`YearInBirds.swift:24,61`)
- `-SBIDarkMode YES` (`AppAppearance.swift:21`)
- `-R853JourneyPreview` (`BirdingJourney.swift:247`)
- `-R852OnboardingFresh` (`Onboarding58.swift:144`)
- `-R872Demo` / `-R872Filled` (XP on add-sighting, `CommunityCuration.swift:991`)
- `-R786SamplePosts` (sample community posts, `CommunityRealAppSamples.swift:24`). Note that brief.md forbids real members' content.
- `-R812QuizShot` (`PhotoIDQuizFlow.swift:1439`)
- `-SBIDebugNoPro`
- `-SBIDebugJournalStore synthetic` + `-SBIDebugJournalSeed N`: a synthetic journal with real bundled photos, a separate store, never synced (`Common/Core/Debug/JournalSyntheticJournal.swift:13-18`)
- 5.10: `-R884Catalog` (`feature/n5-bird-catalog:…/CommunityCuration.swift:995`), `-R884Landscape` (n4)
- UI tests: `SmartBirdID/CommunityUITests/` (14 files, e.g. `R852OnboardingRunUITests.swift`). There is no dedicated store-screenshot UI test.

**Test accounts**: sandbox and test-account steps are described (credentials not printed) in IOS `_orchestrator/r741-proofs/owner-sandbox-steps.md`, `move-test-steps.md`, `5.7.0-preview-steps.md` and `5.8.0-au-rehearsal*-steps.md`. Local StoreKit configs: `SmartBirdID-{ED}/{ED}StoreKitConfiguration.storekit` (AU's has Lifetime only).

---

## 7. What's New texts

- **5.9.0** (owner-approved, IOS `_orchestrator/5.9.0-whats-new.md:17`):
  - "• Dark mode: the whole app, easy on the eyes at night."
  - "• A new welcome for new birders, with a bird from your region."
  - "• Better Sound ID: clearer results and example recordings to compare."
  - "• Year in Birds: your year in five cards, until Jan 15."
  - "• Your birding level: earn XP for new species, sounds and photos, and unlock milestones. Smart Bird ID+ adds your stats."
  - "• A clearer subscription screen."
  - AU only (:42-44): "• More birds recognised in Australia and New Zealand." Data commit 864576065b: range fix for 27 species. The AU model is unchanged.
  - Cut the Year in Birds line if release slips past Jan 15.
- **5.10.0**: no text written. The N7 draft lists four points: Feed, Journal, bird catalog, medals earn XP (`~/Library/Developer/r68x-work/r884/n7-whats-new-draft.md`, untracked). brief.md:26 says submit by Dec 9.
- 5.8.0 and 5.7.1 What's New files exist as drafts that never shipped.

---

## Contradictions / traps for a listing

1. The XP/levels, stats and Year in Birds code ships in 5.9.0, but the **RC defaults are off**; it is visible only once the console switch is on, per edition. Year in Birds ends Jan 15.
2. **Photo ID is not fully offline**: the cloud does the ID, and offline gives a labelled best guess from a smaller model. **Sound ID v2** is on-device once downloaded, iOS 26+ only.
3. The "9,700+ species" Sound ID claim was measured on Android, not iOS. It also contradicts the "no worldwide wording" rule, and worldwide Sound ID is off by default.
4. The free 10/day Photo ID cap may not be enforced yet. Don't claim a number (paywall-v2-plan: "no fixed numbers in text").
5. Report-a-post is off by default; only Block is on.
6. iPad is portrait-only until N4. There is no Apple Watch, no Live Activities and no email sign-in.
7. The existing screenshots are 2024/2026-07 and predate dark mode, the new paywall and Profile v3.
8. Lifetime's product IDs are marked "placeholder" in code.
9. "Featured" vs "Medal" vs "catalog" changes in 5.10 (N5).
10. AI-generated catalog images exist (labelled). Don't claim that all photos are real.
