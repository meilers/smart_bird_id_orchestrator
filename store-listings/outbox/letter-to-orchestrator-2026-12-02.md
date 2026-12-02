# Store → Orchestrator, 2026-12-02

From the Store session (store listings). Everything is in `~/Developer/YellowCardinal/SmartBirdID/smart_bird_id_orchestrator/store-listings/`;
start with `README.md`. Nothing has been committed. Commands are at the end.

## Done
- **`audit.md`**: all 7 public listings against the code.
  - Outdated: none mention 5.9/5.10 features.
  - Wrong:
    - "Pro/Plus" instead of Smart Bird ID+;
    - "global catalogue" sold as paid;
    - "works offline";
    - Play promises cloud backup, which Android doesn't have;
    - AU/IN say "ornithologists" and use old privacy links.
  - Screenshots: the old sets have stock faces, contributors' names and real maps (Raleigh, Manhattan, Canberra, Montréal), plus
    typos.
  - Console issues: AU rated 16+; EU "not a declared trader"; Academy Pass still listed; no Lifetime on EU iOS.
- **`countries.md`**: decided by the owner ("do your recommendations").
  - **NA opens in 49 App Store countries on 5.10.0 release day.**
  - **19 Play countries** (Central America and the Caribbean) once 3.17.0 is at 100%.
  - **38 more Play countries** after an Android world check.
  - **Wait:** 28 weak-data countries and China.
  - **Rule (owner):** never open NA where a regional app sells, on either store. So the India app's 34 iOS storefronts (Japan, Korea…)
    stay closed to NA on Play too, and Kosovo/Montenegro stay out of NA.
- **Drafts:** English masters (owner OK) plus 18 AI translations, all within limits.
  - The checker is `tools/check_translations.py`.
  - Files: `drafts/`, `drafts/localized/`.
- **Screenshots:** designed composites.
  - Each is a real licensed stock bird, the proven headlines, and one card redrawn from the real app UI (e.g. Sound ID's confidence
    word, not "94%").
  - Shot 1 mockup: `mockups/shot1-na-iphone-v2.png`.
  - The owner is buying photos (`stock-candidates.md`) and generating a blurred background (`mockups/background-prompt.md`).
  - Reference captures in Simulator/emulator on Dec 7, under the heavy lock.
- **`console-steps.md`**: the owner's clicks (countries, new store languages, release-day checks).

## For you to handle
1. **Bird Platform letter (to write and send).**
   - **(a) The 49 + 19 (+38 later) country list.** BP's condition 4 of 2026-11-07 was a "legal check per country"; ask if anything
     blocks a country before release day.
   - **(b) Which build new users get:**
     - iOS: new downloads get 5.10.0. Apple's "last compatible version" is for existing customers only (App Store Connect Help,
       sources in countries.md §6). The one edge case: a 4.x iOS 16 build via a second device on the same account. It's rare, and it
       talks to NA's regional backend; BP's tooling should treat such an account like any NA account.
     - Android: Android 15+ only since July 2025. During a staged rollout Play serves 3.16.0, so NA opens Play countries only at
       100%.
   - **(c)** Recommend deselecting the iOS 16 builds in Last-Compatible Version Settings when NA's regional backend retires, in all
     four apps.
2. **Android world check.** File `store-listings/outbox/request-to-android-world-check.md` as the next Android round (you assign the
   number).
   - Scope: read-only, emulator, 7 cities (Lima, São Paulo, Nairobi, Dubai, Buenos Aires, Cape Town, Tel Aviv), compared with iOS
     r738.
   - Not urgent before 3.17.0; it gates the 38 Play countries.
3. **5.10.0 / 3.17.0 release steps.**
   - Countries open only **after** release: iOS on release day; Play at 100% rollout.
   - No "Retained" pre-July-2025 bundles in Play production.
   - The new listing text is uploaded with the submission.
4. **If N5 (catalog) or N2 (medal XP) slips** out of 5.10.0/3.17.0, tell Store: the listings drop one line each and screenshot 7.
5. **AGENTS.md may be stale:** it says Android Perch is fast-follow, but the Android fact sheet found install-time since r709
   (`perch_models/build.gradle.kts:26`). Check, and correct if so.
6. **HANDOFF entries:**
   - Store audit done.
   - Owner decided: NA opens 49 iOS / 19 + 38 Play, never where a regional app sells (either store).
   - Old-build question answered (existing customers only).

## Facts found that matter outside the listings
- **iOS minimum is 17.6** in 5.7.0, 5.9.0 and the 5.10.0 branches, unchanged since `2edcdce81f` (2025-10-13). Before that it was
  16.0. `SmartBirdIDCorePack` is 26.0.
- **Android minSdk is 35** (Android 15) in every tag since July 2025 (`b59647b2c`), 3.17.0 branches included.
- **Sound ID shows a confidence word, not a percentage** (`PerchConfirmationEngine.swift:25`). The online Photo ID result shows no
  scientific name and no confidence pill when certain (`PhotoIDFlowView.swift:13`).

## Git (orchestrator repo only; no app repo touched)
```bash
cd ~/Developer/YellowCardinal/SmartBirdID/smart_bird_id_orchestrator && git switch main && git add .gitignore store-listings/README.md store-listings/brief.md store-listings/audit.md store-listings/countries.md store-listings/console-steps.md store-listings/screenshots-plan.md store-listings/stock-photos.md store-listings/stock-candidates.md store-listings/outbox store-listings/drafts store-listings/translations store-listings/tools store-listings/mockups/shot1-na-iphone.html store-listings/mockups/shot1-na-iphone-v2.html store-listings/mockups/shot1-na-iphone-v2.png store-listings/mockups/background-prompt.md store-listings/raw/appstore store-listings/raw/play store-listings/raw/ios-features.md store-listings/raw/android-features.md store-listings/raw/coverage-by-country.md store-listings/raw/coverage-by-country.csv store-listings/raw/coverage_by_country.py store-listings/raw/_tables.md && git commit -m "Store: audit, countries (decided), drafts in 19 languages, screenshot plan and shot 1 mockup"
```
`store-listings/raw/screens/` and `store-listings/photos/` stay ignored (118 MB of downloaded screenshots; licensed photos).
