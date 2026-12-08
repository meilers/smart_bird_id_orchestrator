# Smart Bird ID (Australia): submitting 5.10.0 (772), step by step

Store, 2026-12-08, for the owner ("Yes, write it"), in the same form as the EU guide (`production/appstore-eu/README.md`).
**You do every step; Store never signs in.** Each step ends with a ✅ line: what you should see. If you see something else,
stop and send Store the step number.

- **The build part** (archive, upload, store checker) is the iOS agent's guide: iOS repo
  `_orchestrator/5.10.0-submit-steps.md` (branch `docs/5.10.0-decision-audit`), §2–§4. This guide covers AU only and refers
  to it.
- **The App Store Connect part** (version page, words, screenshots, header video, submit) is below.
- AU has **one language: English (Australia)**. No translations.

## Before you start (1 check)

1. **The final iOS head is pushed.**
   - ✅ `origin/release/5.10.0` is `0fcc95ed90` (pushed 2026-12-07, the same head as NA and EU). The iOS steps call it `FINAL`.

## A. Build and upload (the iOS agent's guide)

Skip a step you already did for AU when you built NA and EU.

1. iOS guide §2: the preview worktree at `FINAL`.
   - ✅ The preview shows `FINAL`, the app code is clean, and the Sound ID check matches.
2. iOS guide §3 for **`SmartBirdID-AU`**, on **Any iOS Device (arm64)**, then **Product → Archive**.
   - ✅ The build log shows `Firebase: SmartBirdID-AU Release → smart-bird-id-au`.
   - ✅ The Organizer shows **5.10.0 (772)**.
3. Run the store checker (§3 step 3).
   - ✅ `ok   edition AU (com.sobremesa.SmartBirdID.au), version 5.10.0 (772)` and `0 failure(s)`.
4. Upload (§4): **Distribute App → App Store Connect → Upload**.
   - ✅ "Upload Successful".
   - ✅ A few minutes later, App Store Connect → Smart Bird ID (AU) → TestFlight shows **772**.

## B. The version page

1. **App Store Connect → Smart Bird ID (AU) → + Version** (iOS), type **5.10.0**.
   - ✅ "5.10.0, Prepare for Submission".
2. **Build → +** → choose **772**.
   - ✅ The page shows 5.10.0 (772).
3. **Languages:** open the language menu (top right).
   - ✅ English (Australia) is there. No language needs adding.
   - If other languages appear, leave them as they are and tell Store.

## C. Words, screenshots and header video (English (Australia))

Texts, all ready to paste:

| Field | Where |
|---|---|
| Name, subtitle, promotional text, keywords, description | `store-listings/drafts/appstore-au.md` |
| What's New | `store-listings/appstore-whats-new-5.10.0.md`, block **"AU en-AU"** |

1. **What's New in This Version:** paste the "AU en-AU" block (the text between the ``` lines).
   - ✅ The box is filled (907 characters, limit 4,000).
2. **Promotional Text:** paste "Promotional text (until Jan 15)". On Jan 15, swap it for "from Jan 15": it can change at any
   time without a new version.
   - ✅ 131 characters (limit 170).
3. **Description:** paste the text block under "Description".
   - ✅ 2,211 characters (limit 4,000).
4. **Keywords:** paste the "Keywords" row.
   - ✅ Accepted (97 of 100 bytes).
5. **Name and Subtitle:** in **App Information** (left menu, under General). They change only with a new version, so do it now.
   - Name **"Smart Bird ID: Identify Birds"**: the AU app should have it already (it shares the colon form with NA and EU).
   - Subtitle **"Bird Song & Photo Identifier"** (28 / 30).
   - ✅ Saved with no "name already in use" message. If a name or subtitle is refused, stop and send Store the message.
6. **Screenshots:** in each tab below, delete the old screenshots, then drag in the 10 files from
   `store-listings/production/appstore-au/upload/en-AU/<device>/` in number order (01 to 10).

   | App Store Connect tab | Device folder | Upload |
   |---|---|---|
   | iPhone with Dynamic Island (medium display) | `iphone-6.3in-1206x2622` | **required** |
   | iPad 13" display | `ipad-13in-2064x2752` | **required** |
   | iPhone Duo | `iphone-duo-inner-2007x2853` | yes (`iphone-duo-outer-1398x2034` only if the inner size is refused) |
   | iPhone with Dynamic Island (large display) | `iphone-6.9in-1320x2868` | only if that tab appears |

   - ✅ Each tab shows 10 shots, in this order: 01 magpie (Photo ID), 02 fairywren (Sound ID), 03 lorikeet (bird page),
     04 kite (quiz), 05 rosella ("Who's in your backyard?"), 06 kookaburra (life list), 07 Birding Journey, 08 stickers,
     09 lorikeet catalog, 10 swallow (level).
7. **Header video (iOS 27):** in the same place as EU's: `store-listings/production/appstore-au/header/header-video-en-AU.mp4`
   (3840 × 1646, 30 fps, 12 s, muted, loops). If a still frame is asked for, use `header-poster-en-AU.png` there.
   - ✅ The video plays: the magpie flies in and gets its card, then the fairywren sings.
8. **Save** (top right).
   - ✅ "Saved".

## D. Two AU console checks (`console-steps.md` §3)

These sit outside the version page and can't block the review. Do them now while you're in the AU app.

1. **Age rating:** App Information → Age Rating.
   - ✅ It reads **13+**, like NA and EU. If it reads anything else (an audit saw 16+ on AU), answer the questionnaire the
     same as NA's.
2. **App Privacy and Accessibility:** they should match NA's. If AU's differ, make them match NA.

## E. Submit

1. **App Store Version Release:** choose **"Manually release this version"**, as for EU.
   - ✅ The page shows manual release.
2. **Phased Release for Automatic Updates:** your call, as for NA and EU.
3. Check once more: What's New, promotional text, description, keywords, name and subtitle, 10 screenshots per required tab,
   and the header video.
4. **Submit for Review** (top right). Answer export compliance as for NA and EU if asked.
   - ✅ The status reads **"Waiting for Review"**.

## F. After approval

1. ✅ The status reaches **"Pending Developer Release"**.
2. **Release after Tue 12-08**, with the other apps (iOS guide §7): version page → **Release This Version**.
   - ✅ "Ready for Distribution".
3. **AU's countries don't change.** Only NA adds the 27 (`console-steps.md` §2). In AU → Pricing and Availability, just check
   that the list is the same as before.

## Status

- **2026-12-08: submitted.** 5.10.0 (772), "Waiting for Review", manual release. Next: F. after approval (release after
  Tue 12-08, with the other apps).
- Done in the console that day:
  - English (Australia) only;
  - What's New, promotional text, description, keywords, name and subtitle;
  - 10 screenshots per tab and the header video.
  - The build first wouldn't stay on the version page; it worked after a retry.
- **Age rating:** 13+ in 171 countries, 16+ in 2, A16 Brazil, 15+ Korea: **the same as NA** (Apple's per-country scales), so
  nothing changed. The audit's "16+ on AU" was one of these country cards.
- **App Privacy:** AU had Purchases partly "Not Linked to You". It now matches NA: seven types, all linked, published
  2026-12-08 (owner: "Yes, match NA").
- Accessibility: not compared (it doesn't affect the review).

## Facts behind this guide

- **Build:** 5.10.0 (772), `SmartBirdID-AU`, bundle id `com.sobremesa.SmartBirdID.au`, Firebase `smart-bird-id-au`
  (iOS guide §1).
- **Texts:**
  - What's New "AU en-AU": the same lines as en-GB and IN.
  - Listing: `drafts/appstore-au.md`. It says "backyard" and "favourites", as AU English does.
  - Name rules: `console-steps.md` §1.
- **Screenshots:** `tools/render_au.py` + `tools/make_au_assets.py` (en-AU × 5 sizes, 50 files, 2026-12-08). Every photo is
  the owner's own:
  - magpie, fairywren, kookaburra, lorikeet (5 photos), rosella, swallow, kite.
  - Bird names: the app's `comNameEnAu` (smartbirdid.sqlite3, release/5.10.0).
  - Card words: the app's en-AU strings ("Garden birds near you", "Adult male", "Song", …).
  - Shot 5's headline says "backyard" (owner 2026-12-08). Australians say "backyard": BirdLife Australia's Aussie Backyard
    Bird Count and Birds in Backyards. The card keeps the app's "Garden birds near you".
  - Shot 3's Sounds tile: the app's bundled lorikeet recording "Calls #3".
  - Shot 8's stickers: BirdMedia's **final** stickers (Galah, Sulphur-crested Cockatoo, Tawny Frogmouth), so no wait on a
    review pile (unlike EU).
- **Header video:** `tools/render_header_video_au.py` (the EU design; a wider viewfinder for the long magpie).
- `_check/` and `header/_check/` hold overviews for checking only. **Don't upload them.**
