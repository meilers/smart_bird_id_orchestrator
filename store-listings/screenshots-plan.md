# Screenshots plan: App Store and Google Play, 5.10.0 / 3.17.0

**Store, 2026-12-02. Plan for the shoot on Mon Dec 7. The owner uploads with the submissions, Dec 8–9.**

## 1. Rules for the shoot (owner)

- **Simulator and emulator only.** Never the owner's phone, and not the Pixel "N0" either. The Android layout harness
  (`LayoutR855DeviceTest`) runs on N0, and its seed step uploads to the signed-in account, so it is **not used**.
- **Use only the test accounts' own data, or made-up data shipped in Debug builds.** Never members' posts, names or places.
  - iOS `-R786SamplePosts` and Android `sbi_debug_community_posts_samples` are made up, but their photos are drawn
    placeholders ("Sample N"), not real bird photos. Good for checking layout, not for a store page.
- **No real neighbourhoods on maps** and no "Regional picks · <city>" header naming a real person's area. A city name used
  only as a generic place is fine: the Simulator location is set to the city centre.
- **Photos used in a shot:** the owner's four onboarding hero photos (the owner's own) and the app's bundled bird photos.
- **Heavy runs take turns.** Every build and every capture run goes inside the lock:
  ```bash
  until mkdir ~/Library/Developer/sbid-heavy.lock 2>/dev/null; do sleep 60; done; echo "Store $(date)" > ~/Library/Developer/sbid-heavy.lock/who; <run>; rm -rf ~/Library/Developer/sbid-heavy.lock
  ```
- **Builds:**
  - Debug builds of the 5.10.0 / 3.17.0 release commits. The capture launch arguments are Debug-only; Debug points at the dev
    project (iOS r737, Android r724).
  - Simulator with **no Apple Account** signed in (HANDOFF 2026-11-30, Keychain risk).
  - No purchases.
  - Smart Bird ID+ screens use the debug "owned" switch (iOS `-SBIDebugNoPro` off / Android `sbi_debug_owned`).
- **Clean status bar:**
  - iOS: `xcrun simctl status_bar <udid> override --time 9:41 --batteryState charged --batteryLevel 100 --cellularBars 4 --wifiBars 3`
  - Android: demo mode (`adb shell settings put global sysui_demo_allowed 1` plus the `demo` broadcasts).

## 2. Sizes required

| Store | Slot | Device used | Raw capture | Upload size |
|---|---|---|---|---|
| App Store | iPhone 6.9" (required) | iPhone 17 Pro Max Simulator | 1320×2868 | 1320×2868 |
| App Store | iPad 13" (required: the app runs on iPad) | iPad Pro 13-inch (M5) Simulator, portrait (the app is portrait-only on iPad) | 2064×2752 | 2064×2752 |
| Google Play | Phone (2–8 shots) | `r645_api35` (Pixel 6, API 35) | 1080×2400 | **1080×1920** captioned frame |
| Google Play | 7" tablet | `r585_api36_tablet` | 1600×2560 | 1600×2560 (same set as 10") |
| Google Play | 10" tablet | `r585_api36_tablet` | 1600×2560 | 1600×2560 |
| Google Play | Feature graphic (required) | — | — | 1024×500 |

- **Smaller iPhone and iPad sizes:** App Store Connect scales them down from 6.9" and 13". AU and IN currently show only old 5.5"
  sets; delete those so the scaled 6.9" set shows.
- **Play phone frame:** Play refuses a screenshot whose long side is more than twice the short side, and 1080×2400 is 2.22:1.
  So the phone capture goes, scaled, into a 1080×1920 (9:16) frame with the caption above it.
- **Captions on every store:** a caption band on top, the app screen below. They are composed by a small script
  (`tools/compose_shots.py`, written before Monday) from the raw captures, the caption text below and the brand colours in
  `_orchestrator/brand/`.

## 3. Shot list (the same story on every store)

The order follows the listing text and what reviewers praise: ease, Photo ID + Sound ID, learning. ✱ = new in 5.9.0 or 5.10.0.

| # | Screen | How to get it (Debug) | Caption (en-US) | Caption (en-GB/AU/IN, if different) |
|---|---|---|---|---|
| 1 | **Photo ID result**: the edition's hero bird, species + sex/age | Photo ID on the edition's owner hero photo (imported into the Simulator Photos / emulator gallery) | Identify birds by photo | — |
| 2 | **Sound ID result**, with example recordings | Sound ID result from a bundled reference recording (see §5, open item A) | Know who's singing | — |
| 3 | **Bird page**: photos, songs and calls, range map | open the hero bird's page | Every bird, free | — |
| 4 | **Birds around you** (Nearby / Backyard list, most common first) | Simulator location = edition city centre; field guide | See the birds around you | — |
| 5 | **Journal**: life list with a few sightings | `-SBIDebugJournalStore synthetic -SBIDebugJournalSeed 40` (iOS); Android synthetic seed, see §5 item B | Your birding journal | — |
| 6 | ✱ **Your level**: XP, level, milestones | `-SBIProfileV3 YES -SBIProfileV3Demo` / `sbi_debug_profile_v3_demo` | Earn XP and level up | — |
| 7 | ✱ **Bird catalog** on a bird page (5.10.0) | `-R884Catalog photos` (iOS), Android n5 equivalent. **Needs §5 item C** | The community's best, on every bird | — |
| 8 | **Academy quiz** | `-R812QuizShot` / `sbi_debug_quiz_seed` | Learn as you play | — |
| 9 | **Stickers** collected | the synthetic journal's sticker page | Collect a sticker for every bird | — |
| 10 | ✱ **Dark mode**: shot 3 or 4 in dark | `-SBIDarkMode YES` / system dark | Dark mode for early mornings | — |

- **App Store:** all 10 shots, on iPhone and iPad.
- **Play:** 8 shots, #1–8. Phone and tablet. Android has no iMessage or Siri, so nothing iOS-only is shown.
- **Year in Birds is left out of screenshots.** It ends Jan 15, and screenshots can only change with a new version. It goes in
  the promotional text (App Store) and What's New instead.
- **If N5 (catalog) slips out of 5.10.0 / 3.17.0:** drop #7, and the listing drops its catalog lines.

**Hero bird and city per edition** (the bird must match the owner's hero photo; confirm in §5 item D):

| Edition | Hero bird | City for "around you" |
|---|---|---|
| NA (worldwide) | the NA onboarding hero bird | a neutral city. For the world audience, shot #4 can use a second, non-US city (e.g. Buenos Aires or Cape Town) to show the app works beyond North America |
| EU | the EU onboarding hero bird | London |
| AU | the AU onboarding hero bird | Sydney |
| IN | the IN onboarding hero bird | Delhi or Bengaluru |

**Feature graphic (Play, 1024×500):**
- Content: the app icon, "Smart Bird ID", and "Identify birds by photo and song" on the brand green, with the hero bird.
- One graphic per edition, using its hero bird.
- No screenshot inside it, no rating or award badge.

## 4. Captions per language

- **Translated captions are drafted together with the listing translations, after the English OK.**
- Every caption must fit 2 lines at the caption size: 28 characters or fewer per line.
- Each screen is captured in its own UI language (`-AppleLanguages (xx) -AppleLocale xx_YY` on iOS; per-app language on Android 13+).

| Store / app | Screenshot languages (Tier 1, Dec 7) | Others |
|---|---|---|
| App Store NA | en-US, es-MX, fr-CA | other locales fall back to en-US |
| App Store EU | en-GB, de, fr, es, it, nl | sv, pt-PT, pl, cs, nb: Tier 2 (later) or fall back to en-GB |
| App Store AU | en-AU | — |
| App Store IN | en-GB | — |
| Play NA | en-US, es-419, fr-CA | — |
| Play EU | en-GB, fr-FR, es-ES | — |
| Play AU | en-AU | — |

**Tier 1 count:**
- App Store: 10 shots × 2 devices × (3 + 6 + 1 + 1) languages = **220 images**.
- Play: 8 × 2 × (3 + 3 + 1) = **112 images**, plus 3 feature graphics.

## 5. Decisions and open items (owner "do your recommendations", 2026-12-02)

- **A. Sound ID shot without a microphone: SOLVED.** Both apps have a Debug-only switch that feeds a bundled recording into
  Sound ID's own capture loop. Release builds don't have it.
  - iOS: `-R823RecordFromFile <sample>`, for example `norcar/norcar_song.m4a` (`AddSightingView.swift:1227-1246`, used by
    `R816PushOpenUITests`).
  - Android: `adb shell settings put global sbi_debug_record_from_asset birdcore/media/sounds/samples/<code>/<file>.m4a`
    (`DebugRecordInput.kt`).
  - Each edition uses its hero bird's own sample.
  - Both feed the Record sheet. If the Sound ID tab doesn't take the file, shot #2 is the Record sheet's live Sound ID result.
- **B. Android journal: SOLVED.** `adb shell settings put global sbi_debug_journal_store 40`, then restart the app.
  - It builds a separate local database with sync blocked, so nothing is uploaded, and its photos come from the app's own
    catalogue images.
  - Turn it off with `settings delete` and a restart, which deletes everything it made (`DebugJournalStore.kt`).
  - The Journey seed that uploads is never used.
- **C. Catalog shot (#7): DECIDED, option (a).**
  - Setup: Debug builds on the dev project, the debug "owned" switch, no purchase, a Simulator with no Apple Account.
  - Posts: 6–8 sightings of the edition's hero bird, using the owner's hero photo and the app's own bundled photos of that bird.
  - The Debug editor action (iOS `-R884Catalog`, the Android n5 equivalent) marks them as catalog or medal on dev.
  - No member content.
  - If the 5.10.0 / 3.17.0 build doesn't let this run on dev, skip #7.
- **D. Hero photos: DECIDED, use them.** These are the four onboarding hero photos (the owner's own). The files are confirmed
  Monday from each repo's onboarding assets.
- **E.** iPad stays portrait. No iPhone Duo shots.
