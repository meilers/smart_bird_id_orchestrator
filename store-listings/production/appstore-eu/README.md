# Smart Bird ID (UK & Europe): submitting 5.10.0 (772), step by step

Store, 2026-12-07, for the owner ("guide me step by step to submit the iOS EU version"). **You do every step; Store never signs
in.** Each step ends with a ✅ line: what you should see. If you see something else, stop and send Store the step number.

- **The build part** (archive, upload, store checker) is the iOS agent's guide: iOS repo
  `_orchestrator/5.10.0-submit-steps.md` (branch `docs/5.10.0-decision-audit`), §0–§4. This guide covers EU only and refers
  to it.
- **The App Store Connect part** (version page, words, screenshots, submit) is below, with every text ready to paste.

## Before you start (2 checks)

1. **The final iOS head is pushed.**
   - ✅ `origin/release/5.10.0` is `0fcc95ed90` (pushed 2026-12-07 10:45). The iOS steps call it `FINAL`.
2. **Shot 8's stickers.** The puffin, kingfisher and barn owl drawings are still in BirdMedia's review pile (letter to the
   orchestrator, 2026-12-07).
   - If BirdMedia changes them, Store re-renders shot 8 only. Your other uploads stay.
   - Either wait for BirdMedia's answer, or upload now and replace shot 8 later. Changing a screenshot needs a new version.

## A. Build and upload (the iOS agent's guide)

1. Follow the iOS guide §2 (preview worktree at `FINAL`), if you haven't already for NA.
   - ✅ The preview shows `FINAL`, the app code is clean, and the Sound ID check matches.
2. Follow §3 for **`SmartBirdID-EU`**, on **Any iOS Device (arm64)**, then **Product → Archive**.
   - ✅ The build log shows `Firebase: SmartBirdID-EU Release → smart-bird-id-eu`.
   - ✅ The Organizer shows **5.10.0 (772)**.
3. Run the store checker (§3 step 3).
   - ✅ `ok   edition EU (com.sobremesa.SmartBirdID.europe), version 5.10.0 (772)` and `0 failure(s)`.
4. Upload (§4): **Distribute App → App Store Connect → Upload**.
   - ✅ "Upload Successful".
   - ✅ A few minutes later, App Store Connect → Smart Bird ID (EU) → TestFlight shows **772**.

## B. The version page

1. **App Store Connect → Smart Bird ID (EU) → + Version** (iOS), type **5.10.0**.
   - ✅ "5.10.0, Prepare for Submission".
2. **Build → +** → choose **772**.
   - ✅ The page shows 5.10.0 (772).
3. **Add the three new languages** (language menu, top right → **Add**): **Polish**, **Czech** and **Norwegian**.
   - ✅ The menu lists 11 languages: English (U.K.), German, French, Spanish (Spain), Italian, Dutch, Swedish,
     Portuguese (Portugal), Polish, Czech, Norwegian, plus the older Spanish (Mexico) (12 in all).

## C. Each language: words and screenshots

Do these steps once per language, starting with **English (U.K.)**. Pick the language in the menu (top right) first.

| App Store Connect language | Listing text (name, subtitle, promotional text, keywords, description) | What's New (in `store-listings/appstore-whats-new-5.10.0.md`) | Screenshots folder |
|---|---|---|---|
| English (U.K.) (primary) | `store-listings/drafts/appstore-eu.md` | "EU en-GB (primary)" | `en-GB` |
| German | `drafts/localized/appstore-eu.de.md` | "EU de" | `de` |
| French | `drafts/localized/appstore-eu.fr-FR.md` | "EU fr-FR" | `fr-FR` |
| Spanish (Spain) | `drafts/localized/appstore-eu.es-ES.md` | "EU es-ES" | `es-ES` |
| Spanish (Mexico) (older listing, already there) | same as Spanish (Spain) | "EU es-ES" | `es-ES` |
| Italian | `drafts/localized/appstore-eu.it.md` | "EU it" | `it` |
| Dutch | `drafts/localized/appstore-eu.nl.md` | "EU nl" | `nl` |
| Swedish | `drafts/localized/appstore-eu.sv.md` | "EU sv" | `sv` |
| Portuguese (Portugal) | `drafts/localized/appstore-eu.pt-PT.md` | "EU pt-PT" | `pt-PT` |
| Polish | `drafts/localized/appstore-eu.pl.md` | "EU pl" | `pl` |
| Czech | `drafts/localized/appstore-eu.cs.md` | "EU cs" | `cs` |
| Norwegian | `drafts/localized/appstore-eu.nb.md` | "EU nb" | `nb` |

Spanish (Mexico) was already on the EU app. The owner chose to fill it with the Spanish (Spain) material (2026-12-07), so the
menu shows 12 languages. If any other language appears, leave it as it is and tell Store.

For each language:

1. **What's New in This Version:** paste that language's block (the text between the ``` lines).
   - ✅ The box is filled; the counter is far under 4,000.
2. **Promotional Text:** paste "Promotional text (until Jan 15)" from the listing file. (On Jan 15, swap it for "from Jan 15":
   it can change at any time without a new version.)
3. **Description:** paste the text block under "Description".
4. **Keywords:** paste the "Keywords" row.
   - ✅ App Store Connect accepts it: each is under 100 bytes.
5. **Name and Subtitle:** in **App Information** (left menu, under General), with the same language picked. They change only
   with a new version, so do it now.
   - ✅ Saved with no "name already in use" message.
   - **French:** the name is "Smart Bird ID: Quel oiseau ?" (with a space before "?"). If App Store Connect says it's taken,
     use **"Smart Bird ID: Guide d'oiseaux"** instead.
   - If any other name is refused, stop and send Store the message.
6. **Screenshots:** in each tab below, delete the old screenshots, then drag in the 10 files from
   `store-listings/production/appstore-eu/upload/<folder>/<device>/` in number order (01 to 10).

   | App Store Connect tab | Device folder | Upload |
   |---|---|---|
   | iPhone with Dynamic Island (medium display) | `iphone-6.3in-1206x2622` | **required** |
   | iPad 13" display | `ipad-13in-2064x2752` | **required** |
   | iPhone Duo | `iphone-duo-inner-2007x2853` | yes (`iphone-duo-outer-1398x2034` only if the inner size is refused) |
   | iPhone with Dynamic Island (large display) | `iphone-6.9in-1320x2868` | only if that tab appears |

   - ✅ Each tab shows 10 shots, in order, with that language's headlines.
7. **Save** (top right).
   - ✅ "Saved". Move on to the next language.

## D. Submit

1. **App Store Version Release:** choose **"Manually release this version"**.
   - ✅ The page shows manual release.
2. **Phased Release for Automatic Updates:** on, as for 5.9.0 (your call).
3. Check once more: all 12 languages have What's New, the new name and subtitle, and 10 screenshots per required tab.
4. **Submit for Review** (top right). Answer export compliance as for 770 if asked.
   - ✅ The status reads **"Waiting for Review"**.

## E. After approval

1. ✅ The status reaches **"Pending Developer Release"**.
2. **Release after Tue 12-08**, as for NA (iOS guide §7): version page → **Release This Version**.
   - ✅ "Ready for Distribution".
3. **EU's countries don't change.** Only NA adds the 27 (`console-steps.md` §2). In EU → Pricing and Availability, just
   check that the list is the same as before.

## Status

- **2026-12-07: submitted.** 5.10.0 (772), "Waiting for Review", manual release (owner: "Keep manual"). Next: E. after
  approval (release after Tue 12-08, with the other apps).
- Done in the console that day: 12 languages (with the older Spanish (Mexico), filled with Spanish (Spain)); names and
  subtitles; the French name is **"Smart Bird ID: Guide d'oiseaux"** (App Store Connect refused "Quel oiseau ?" as NA's name);
  text, screenshots and a **header video** per language (`header/header-video-<lang>.mp4`, `tools/render_header_video_eu.py`).
- Shorter headlines in de, fr-FR, pl and nl (commit e69fa11), so their headline size is 86-94% (was 71-73%).

## Facts behind this guide

- **Build:** 5.10.0 (772), `SmartBirdID-EU`, bundle id `com.sobremesa.SmartBirdID.europe`, Firebase `smart-bird-id-eu`
  (iOS guide §1).
- **Texts:**
  - What's New: approved by the owner 2026-12-07, with the iPad line.
  - Listings: English master approved 2026-12-02; the 10 translations are AI (`tools/build_localized.py`).
  - Name rules: `console-steps.md` §1.2.
- **Screenshots:** `tools/render_eu.py` (11 languages × 5 sizes, 550 files, 2026-12-07). Bird names and app words are the
  app's own. Robin and blackbird: the owner's own photos. Stickers (shot 8): BirdMedia's review pile, see the check above.
- **Known app issue, not blocking:** the Journey screen (shot 7) shows "od kwiecień 2023" in Polish and "od duben 2023" in
  Czech, as the app does today. The fix is with the orchestrator; Store re-renders those two shots when it ships.
- `_check/` holds overviews for checking only. **Don't upload it.**
