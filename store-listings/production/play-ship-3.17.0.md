# Google Play: shipping 3.17.0 (384) for NA, EU and AU, step by step

Store, 2026-12-08, for the owner ("can we park that and ship android NA, EU, AU first?"). India's App Store screenshots are
parked until this is done. **You do every step; Store never signs in.** Each step ends with a ✅ line. If you see something
else, stop and send Store the step number.

- **The release itself** (upload, the Pixel N0 check, Production at 20 %, tag) is the Android agent's guide: Android repo
  `_orchestrator/3.17.0-release-steps.md` on `origin/merge/release-3.17.0` (801daf866), §7 NA, §8 Production, §9 EU then
  AU, §9b tag. Part A below is that order in short; where they differ, the agent's guide wins.
- **The store listing** (words, screenshots, feature graphic) is part B, per app.
- The three signed bundles are built (NOW.md, 2026-12-08): `app-na-release-384-signed.aab`, `app-eu-…`, `app-au-…`.

## A. The release, per app: NA, then EU, then AU

1. **Remote Config** (agent guide 3.17.0 §1), in that app's Firebase project, Client tab. Change nothing.
   - ✅ `platform_switch_enabled_android` and `community_platform_enabled_android` absent or `false`;
     `profile_v3_enabled_android` and `year_in_birds_enabled_android` `true`.
2. **Managed publishing** is on (Publishing overview).
   - ✅ "Managed publishing is turned on".
3. **Internal testing → Create new release → Upload** the app's `-384-signed.aab`. Release name `384 (3.17.0)`.
   - ✅ The bundle row says **384 (3.17.0)**.
4. **Release notes:** paste the whole of `production/play-notes-3.17.0-na.txt` (NA) or
   `production/play-notes-3.17.0-eu-au.txt` (EU and AU): the approved blocks of `play-whats-new-3.17.0.md`, with
   the character-count comments taken out. If Play refuses a language tag, delete that block and save again.
   - ✅ No block over 500 (the largest is 500, NA es-ES and es-419).
5. **Next → Save → Start rollout to Internal testing.**
   - ✅ "Available to internal testers".
6. **The check on your Pixel** (agent guide 3.16.0 §6a for NA, §6c for EU and AU). Store doesn't run it.
   - ✅ All its checks pass and the logcat check prints nothing.
7. **Promote release → Production, rollout 20 % → Send changes for review.**
   - ✅ "In review", then "Changes ready to publish".
8. **Publish changes** when you choose (with managed publishing, Play waits for you).
   - ✅ "Staged rollout, 20 %". After a day or two with no new crash in 384: 50 %, then 100 %.

After all three are in Production: **tag** `android-3.17.0-384` (agent guide §7, with 384).

## B. The store listing, per app

Play doesn't tie a listing to a version: once approved, every visitor sees it. Shot 07 shows the community catalog, which
3.16.0 (383, f677db5b8) doesn't have (XP, levels and the Journey are in both), so
**send the listing once 3.17.0 is at 100 %** (as in `play-na/README.md`). With managed publishing, it waits under "Changes
ready to publish" with anything else approved: read that list before you press Publish.

Where: Play Console → the app → **Grow users → Store presence → Main store listing**. In each language: delete the old
phone, 7-inch and 10-inch screenshots and the feature graphic, then upload the new ones, in number order (01 to 08).

| App | Language | Words | Images (`store-listings/production/…`) |
|---|---|---|---|
| NA | English (United States), default | `drafts/play-na.md` | `play-na/upload/en-US/` |
| NA | Spanish (Latin America), es-419: **add it** if missing | `drafts/localized/play-na.es-419.md` | `play-na/upload/es-419/` |
| NA | French (Canada), fr-CA: **replaces** the old French | `drafts/localized/play-na.fr-CA.md` | `play-na/upload/fr-CA/` |
| EU | English (United Kingdom), default | `drafts/play-eu.md` | `play-eu/upload/en-GB/` |
| EU | French (France), fr-FR: **replaces** the old French | `drafts/localized/play-eu.fr-FR.md` | `play-eu/upload/fr-FR/` |
| EU | Spanish (Spain), es-ES: **add it** if missing | `drafts/localized/play-eu.es-ES.md` | `play-eu/upload/es-ES/` |
| AU | English (Australia), default | `drafts/play-au.md` | `play-au/upload/en-AU/` |

In each images folder:
- `phone-1080x1920/`: the 8 **Phone screenshots**.
- `tablet-1600x2560/`: the same 8 files go in **both** the 7-inch and the 10-inch tablet slots.
- `feature-graphic-1024x500.png`: the **Feature graphic**.
- `foldable/`: the 5 **Foldable screenshots** (01 square, 02 4:3, 03 outer 10:16, 04 and 05 4:3), in number order.

Then **Save**.
- ✅ Each language shows 8 phone, 8 + 8 tablet screenshots and the feature graphic; order 01 Photo ID, 02 Sound ID,
  03 bird page, 04 quiz, 05 near you, 06 life list, 07 community catalog, 08 level.

**Countries** (`console-steps.md` §2): NA opens its 36 new countries once 3.17.0 is at 100 %. EU and AU don't change.

## Facts behind this guide

- **Images:** NA `tools/render_play.py` (2026-12-06); EU and AU `tools/render_play_regions.py` (2026-12-08). Same birds,
  words and layout as each edition's App Store set, with Android's quiz words ("Question 3", "What bird is this?"; es
  "Pregunta 3", "¿Qué ave es esta?"; fr "Quel est cet oiseau?": Android 3.17.0 strings) and 8 shots (Play's limit), so the
  Birding Journey and stickers stay out. The PNGs are not in git (licensed photos).
- Play's phone frame is shorter than the iPhone's, so two birds are a little smaller there (AU rosella, EU blackbird), so the
  map pin and the song waves stay clear of the headline. Checked 2026-12-08: all 7 languages, phone, tablet and feature graphic.
- **Feature graphic:** each edition's App Store header-video poster, cropped to 1024 × 500 (EU: the robin; AU: the magpie).
- **Listing languages:** NA en-US, es-419, fr-CA; EU en-GB, fr-FR, es-ES; AU en-AU (`README.md`).
