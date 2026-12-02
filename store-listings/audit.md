# Store listings audit: App Store (4) and Google Play (3)

**Store, 2026-12-02.** Sources:
- the public store pages and public Apple lookup/review feeds only (no console sign-in);
- the iOS and Android code at the commits named below.

Raw notes, verbatim descriptions and every screenshot are in `raw/`:
- `raw/appstore/*.md` and `raw/play/*.md`: listings;
- `raw/ios-features.md` and `raw/android-features.md`: what the code does;
- `raw/screens/`: screenshots.

Code read:
- iOS: 5.7.0 tag `ios-5.7.0-751`; 5.9.0 = origin/main `0b50a514b1`; 5.10.0 = the feature branches.
- Android: 3.16.0 = origin/main `f55f849cc`; 3.17.0 = the feature branches.

## 1. In one minute

- **Every listing sells an older app.** None of them mentions:
  - dark mode, the new welcome, XP and levels, Birding Journey or Year in Birds (all in 5.9.0 / 3.16.0);
  - the bird catalog, medal and featured XP, or "What's new" (coming in 5.10.0 / 3.17.0).
- **Some text is wrong today:**
  - It calls the paid tier "Pro" or "Plus". The UI and the purchases say **Smart Bird ID+**.
  - It sells the "complete global bird catalogue" as a paid perk. **All birds are free.**
  - It says the app "works offline". Photo ID needs the internet; offline gives only a labelled best guess.
  - **Play promises cloud backup**, which Android doesn't have yet.
  - **AU and IN promise "ornithologists"**, which the owner banned.
  - AU and IN still point to old privacy/terms links (`smart-bird-id.firebaseapp.com`, `websitepolicies.com`).
- **NA is written for North America**, and the same text name-drops the UK, Australia and India. The owner now wants it written for
  the world.
- **Screenshots:**
  - NA iPhone/iPad (English) is half new, half plain.
  - EU iPhone is current; EU iPad is the old set.
  - **AU, IN and NA-Mexico (App Store) and AU (Play) are the 2020–23 set:** old UI, face photos with first names, and English
    labels on the Spanish set.
  - Play AU also has a Canberra street map and the typo "10,0000 birds".
  - Several sets show **contributors' names on photos and real neighbourhoods** (Raleigh NC, Manhattan, London). The owner's rule
    is no members' names, posts or places, so these go.
- **Ratings:**
  - App Store is strong: NA 4.7 (16,857 US), EU 4.6 (7,945 GB), AU 4.7 (2,621), IN 4.9 (104).
  - Play is lower: NA 4.3 (207), EU 4.3 (136), AU 4.5 (249), 10,000+ installs each. Reviews praise ease, Sound ID
  and the quizzes. Complaints are mostly old (ads and paywall before 2025) plus a few misidentifications.
- **Store-page issues outside the text** (owner's console, §6):
  - AU rated 16+ against 13+ elsewhere;
  - the EU pages say Yellow Cardinal is **not a declared trader**;
  - Academy Pass still listed, and priced above the yearly subscription in India and Mexico;
  - no Lifetime on EU iOS.

## 2. What each listing says today (App Store)

| | NA (1271449623) | EU (1437744799) | AU (1511436707) | IN (6463662801) |
|---|---|---|---|---|
| Name | Smart Bird ID: Identify Birds | Smart Bird ID: Identify Birds | Smart Bird ID: Identify Birds | Smart Bird ID **-** Identify Birds (hyphen) |
| Subtitle | Advanced Bird Photo & Sound ID | same | same | same |
| Version on store | 5.9.0 (Dec 1–2) | 5.9.0 | 5.9.0 | 5.9.0 |
| Rating | 4.70 / 16,857 (US); 4.65 / 2,496 (CA) | 4.62 / 7,945 (GB); FR 4.59 / 1,036 | 4.66 / 2,621 (AU); 4.69 / 71 (NZ) | 4.89 / 104 |
| Localized store text | fr-CA ("Quel oiseau?"), es-MX ("¿Qué ave es?") | de, fr, es, it, nl, sv, pt. **pl, cs, nb fall back to English** although the app ships them | English | English |
| Description | 2025 copy, 3,999/4,000 chars | same copy as NA (UK words) | older copy: "PLUS", leaderboards, 360° Look Around, **"ornithologists"**, old links | same as AU |
| Screenshots | iPhone 6.5" + iPad 13". 3 new "hero" shots, 7 plain 2026 screens. Mexico: old 5.5" set | iPhone current 2026 (one typo, "Recognize birds sounds", US words on UK store); iPad: old set | old 5.5" set only | old 5.5" set only |
| Storefronts | 16 | 45 | 3 | 34 |

- The brand appears as "SmartBirdID" (no spaces) in the EU fr, it, sv and pt names. It should be "Smart Bird ID".
- Promotional text isn't visible on public pages, so I can't audit it. The drafts include new text for every listing.

Google Play is in §3.

## 3. What each listing says today (Google Play)

| | NA (`com.smartbirdid.na`) | EU (`com.smartbirdid.eu`) | AU (`com.smartbirdid.au`) |
|---|---|---|---|
| Title | Identify Birds – Smart Bird ID | Identify Birds – Smart Bird ID (fr: "Smart Bird ID (Europe)") | Smart Bird ID: Identify Birds |
| Short description | Identify birds in seconds by photo or sound. Collect and learn every bird. (74) | same (74) | Advanced bird photo & sound ID. Identify birds instantly & build your life list. (80) |
| Version on store | 3.16.0 (Dec 1) | 3.16.0 | 3.16.0 (now live; it showed 3.14.0 on Dec 1) |
| Rating | 4.29 / 207 | 4.30 / 136 (FR view 4.6) | 4.53 / 249 |
| Installs | 10,000+ | 10,000+ | 10,000+ |
| Localized store text | **fr only.** es, de, it, nl and pt-BR are Google's auto-translation of the short text; the full text is English | fr only | English |
| Description | same 2025 copy as iOS NA, plus "cloud backup" | same | same |
| Screenshots | iOS captures (iPad-like tablet shots) in older plain style; #7 shows a profile "Olivia" | older style, typo "Recognize birds sounds"; **tablet slots hold phone-size images** | **old blue-frame set**: real-looking face photos ("Charlotte", "James", "Olivia"), a Canberra street map, typo "Discover 10,0000 birds worldwide", US "Gray" on an AU listing |
| Countries (public probe) | 11: US CA MX GT SV HN NI CU DO HT PR | 45: Europe incl. NC and PF (French territories) | 5: AU NZ FJ PG WS (console says 7, adding SB and VU) |

- **Review themes** (Play shows few, old "most relevant" reviews, mostly 2021–2024):
  - Praise: ease, responsive support, Sound ID (one AU review in Nov 2026: 43 songs in 10 minutes).
  - Complaints: the old ads and paywall, and a few ID misses.
  - Requests (AU): trim a recording, and let free users edit records.
- Sources:
  - `raw/play/{na,eu,au}.md` and `countries-*.csv`.
  - Probe signal: the Install button. It was checked against a UK-only control app. Confidence is high for "available" and
    medium-high for "not available".

## 4. What the apps do now (from the code), and what the listings miss

**Status key:**
- ✅ live today
- 🆕 new in 5.9.0 / 3.16.0 (live this week)
- 🔜 coming in 5.10.0 / 3.17.0 (branches; submit ~Dec 9)
- ⏸ built but switched off by default

| Feature | iOS | Android | In any listing today? |
|---|---|---|---|
| Photo ID (cloud, any bird in the range data; offline: labelled best guess from a smaller on-device model) | ✅ | ✅ | yes, but "works offline" overstates it |
| Sound ID v2 (on-device, works offline; clearer results and example recordings in 5.9.0) | ✅ (iOS 26+) 🆕 | ✅ | yes (older wording) |
| Every bird free: field guide, range maps, Nearby / Backyard (Garden in EU) lists | ✅ | ✅ | **no; text sells the catalogue as paid** |
| Journal: life / year / yard lists, photos, sounds, videos | ✅ | ✅ | yes |
| Stickers (collect as you find birds), iMessage stickers | ✅ / iOS only | ✅ / — | yes |
| Community feed, likes, comments, follows, full-screen videos, Block | ✅ 🆕 videos | ✅ | yes |
| Medals for great photos, videos and sounds | ✅ | ✅ | yes, but "featured" wording (see §5) |
| Dark mode, whole app | 🆕 | ✅ | **no** |
| New welcome with a bird from your region | 🆕 | ✅ | **no** |
| XP, levels, milestones (Profile v3) | 🆕 ⏸ `profile_v3_enabled_ios` (release steps turn it on) | ⏸ `profile_v3_enabled_android` (on at go-live) | **no** |
| Year in Birds (Dec 1 – Jan 15) | 🆕 ⏸ | ⏸ | **no** (seasonal: promo text only) |
| Bird catalog per species (community photos; free sees a few, Smart Bird ID+ all) | 🔜 | 🔜 (free: 3 per bird, RC) | **no** |
| Medal XP 50, featured XP 100 | 🔜 | 🔜 | **no** |
| Smart Bird ID+ invitation after a level-up | 🔜 ⏸ | 🔜 ⏸ | not for a listing |
| "What's new" screen | 🔜 (design only on Dec 2) | 🔜 (draft) | not for a listing |
| Academy: quizzes, lessons, videos (creator agreements with Chirp Nook and The Nature Educator exist) | ✅ | ✅ | yes |
| Widget, Control Center, Siri Shortcuts | ✅ | 1 widget, 4 shortcuts | yes (Siri) |
| Backup and sync | Smart Bird ID+ only | **not real yet** (`allowBackup=false`; backup after the Bird Platform move) | yes; **wrong for Android** |
| iPad | portrait only (landscape 🔜 N4, not ready) | — | — |
| No ads | ✅ | ✅ | yes |

**Numbers a listing may use** (measured; sources in `raw/*-features.md`):
- **2,467 species with a full bird page**, the same in every edition (`smartbirdid.sqlite3`).
- **Sound ID v2 knows 9,700+ species**: the app's own wording; Android measured 9,706 labels against 10,298 model classes.
  Owner rule (r760 addendum): no "worldwide" wording until the platform source is on. **Recommended: don't print this number**;
  see the drafts.
- **iOS: 19 languages** (cs, de, en ×4, es ×3, fr ×2, it, nb, nl, pl, pt ×2, sv, zh-Hans). **Android: 3** (en, es, fr).
- The on-device Photo ID fallback covers NA 426, EU 239, AU 356, IN 293 species (iOS). Don't quote these; they're the offline
  fallback, not Photo ID.
- **Don't print** the free Photo ID cap (10/day): it isn't enforced on the server yet, and the owner's plan says no fixed numbers.

**Paid tier as the apps sell it:**
- The name is **Smart Bird ID+**.
- Products:
  - iOS: Monthly, Yearly, Family Monthly/Yearly (up to 6), Lifetime.
  - Android: Monthly, Yearly, Lifetime (no Family).
- What it adds:
  - community posting, comments and follows;
  - "Get featured & earn medals";
  - the full Academy;
  - your stats (only when XP is on);
  - backup & sync (iOS) or bird alerts;
  - more Photo IDs a day (only when the limit is on).
- Free: every bird, Photo ID, Sound ID, Journal, XP and levels.

## 5. Outdated, wrong or missing: per listing

### All App Store listings
1. **Paid tier name:** "SMART BIRD ID PRO" (NA, EU) and "PLUS" (AU, IN) → **Smart Bird ID+**.
2. **"Access the complete global bird catalogue"** listed as paid (NA, EU) → wrong: all birds are free (5.5.0 notes, code).
3. **"Works offline"** (all four, twice) → only Sound ID works fully offline. Photo ID offline is a best guess. Reword.
4. **"Get your media featured on bird species pages"** (NA, EU) / "featured on species pages seen by thousands" (AU, IN) →
   - owner wording is "may feature favorites";
   - "seen by thousands" is an unverified number;
   - from 5.10.0 a catalog item is never called "featured".
5. **"Synced across devices"** (life/year/yard lists) → only with Smart Bird ID+ on iOS. Say so.
6. **Missing from all four:** dark mode, XP and levels, Birding Journey, Year in Birds (promo text), the new Sound ID results, and
   from 5.10.0 the bird catalog and medal XP.
7. **"Expert photos, videos, recordings"** → the catalog has community and hosted photos, some AI-generated and labelled. "Expert"
   overstates it; drop it.
8. **Unverified claims** I couldn't tie to a current screen:
   - "thousands of animated bird stickers";
   - "real-time quizzes and seasonal bird counts";
   - "interactive map".
   - Event leaderboards and Look Around do exist in code.
   - Kept out of the drafts unless the owner confirms.

### NA
- Ends with "discover the birds of North America", and lists the US, Canada, UK, Australia and India. **Wrong audience** now that NA
  is the worldwide app and opens in about 49 more countries.
- **Mexico (es) screenshots:**
  - the old 5.5" set;
  - a stock face photo with names;
  - English map labels;
  - a mixed caption, "Discover aves cercanas";
  - mixed tú/usted;
  - "Descubre 10,000 aves en todo el mundo", a number no current code or data backs (2,467 full pages; Sound ID 9,700+).
- **English screenshots:**
  - #08 shows "Regional picks · Raleigh, NC";
  - #09 shows contributors' names on community photos;
  - #10 shows a map of Raleigh with real landmarks (iPad: Manhattan).
  - Replace all of these.
- The description is at 3,999 of 4,000 characters. The new one is shorter.

### EU
- **pl, cs and nb listings are English** though the app speaks those languages. Add them, AI-translated.
- "SmartBirdID" without spaces in fr, it, sv and pt names.
- iPhone caption typo "Recognize birds sounds", and US spelling and "Yard" on the UK store. EU says "Garden" in the app.
- The iPad set is the old set with stock faces.

### AU and IN
- **"ornithologists"** in the description: banned by the owner. Remove.
- "Check your rank on leaderboards" and "360° Look Around views": old features, not part of today's story. Drop them.
- Privacy/terms links: old hosts → `https://smartbirdid.com/privacy` and `/terms` (as NA/EU).
- Screenshots: the whole set is old. Full redo.
- IN name uses a hyphen. Make it a colon, like the others.

### Google Play (all three)
- **"Cloud backup"** is in the Smart Bird ID PRO paragraph. **Wrong on Android**: `allowBackup="false"`, and there is no backup
  until the Bird Platform move.
- The same "PRO", "complete global bird catalogue", "works offline for many features", "expert-led" and "get featured" problems as
  iOS.
- **Only French is really localized.** es, de, it, nl and pt-BR show Google's machine translation of the short text over an English
  full text.
  - Android ships en, es and fr. Recommended: real es-ES / es-419 and fr listings.
  - No de, it or nl listings, because the Android app is English in those languages.
- **The French Play listing (NA and EU) is stale.** It has the old title, an old ~1,100-character description ("Plus de 1000 espèces"),
  and old screenshots with face photos and real maps of Montréal and the Paris suburbs. Only its What's New is current.
- **EU feature graphic** says "Identify UK's amazing birds" on a Europe-wide app.
- **Title order:** "Identify Birds – Smart Bird ID" (NA, EU) against "Smart Bird ID: Identify Birds" (AU, iOS). Make them one form.
- **Screenshots:**
  - NA and EU reuse iOS-looking captures.
  - EU's tablet slots hold phone-size images.
  - AU is the old set, with face photos, a Canberra street map and a typo.
- No Play tablet set made on Android.

## 6. Store-page issues outside the listing text (owner's console; not in the drafts)

| Issue | Where | Recommendation |
|---|---|---|
| Age rating **16+** on AU (others 13+) | AU App Store | Re-check the AU age questionnaire. The same app should rate the same. |
| "Not declared as a trader": EU consumer-law notice | EU App Store (DE, FR pages) | Owner/legal decision. A subscription business is normally a trader under the DSA. |
| **Academy Pass** still shown in the purchases list (US $24.99, CA $29.99, MX$299 = 3× yearly, ₹499 > yearly ₹399) | all 4 iOS | Owner decided Nov 2 to stop selling one-time purchases except Lifetime. If it's no longer sold in the app, remove it from sale in App Store Connect. |
| No Lifetime | EU App Store | Check whether this is intended. NA/AU/IN have it. |
| MX price tiers (Lifetime MX$3,999 ≈ 40× yearly) | NA App Store, Mexico | Review the Mexico prices. |
| AU privacy label differs (extra "Data Not Linked to You"); AU declares no accessibility | AU App Store | Align with NA/EU/IN. Same code. |
| German purchase names in English | EU App Store | Localize the IAP display names (de). |
| One 2026 Canadian 5★ review reads as if written by the app's builder | NA App Store | Owner to check. Developer self-reviews break App Review rules. |

## 7. Review themes (no names)

- **NA** (300 recent US+CA reviews in the feed):
  - praise for ease and beginners (most), Sound ID for backyard songs, photo ID, quizzes, kids/classroom use, and fast support;
  - complaints: Sound ID "not hearing" (6–10, mostly 2025 to mid-2026), crashes on 5.0.12 (Apr 2026), old ads and paywall
    complaints (pre-2025);
  - one Nov 2026 review says paying didn't unlock sharing.
- **EU** (218, GB/FR/DE; none newer than Sep 26 in the feed):
  - garden birdsong and walks; stickers ("Pokémon for birdwatchers");
  - misses on common UK calls; a request to identify from existing recordings.
- **AU** (163): ease and local calls; Aussie Bird Count week; koel and butcherbird calls read as currawong; wish to report a wrong
  ID.
- **IN:** 1 written review. Not enough for themes.
- **For the drafts:** lead with ease, Photo ID + Sound ID together, and learning (Academy). These are what reviewers already value.
  Don't quote reviews; Apple and Google forbid invented ones and we have no permission to quote.

## 8. Decisions for the owner (from this audit)

1. **Screenshots with real places and contributors' names.** Recommended: replace them all on Dec 7. In the meantime, nothing to do;
   they are live today.
2. **EU "trader" status, AU age rating, Academy Pass still listed, EU Lifetime.** Recommended: check all four in the consoles this
   week. They are not part of the listing text.
3. **The "9,700+ species" Sound ID number.** Recommended: keep it out of store text until the "no worldwide wording" rule is lifted.
4. **Add store localizations for pl, cs, nb (EU)**, and for the NA app's new markets: es-419 is covered by es-MX; add pt-BR for when
   Brazil opens. Recommended yes; AI-translated.
