# Coverage by country — Smart Bird ID bird data (2026-12-02)

Read-only research for the store "countries" decision. Nothing in any repo was edited, built or committed.
CSV: `store-listings/raw/coverage-by-country.csv` (245 country codes). Script: `store-listings/raw/coverage_by_country.py`
(it reads files extracted with `git show origin/main:<path>`; paths below). Re-run: extract the inputs, then `python3 -I coverage_by_country.py`.

## 1. How the app picks species for a location (verified in code)

**Data revisions read:** iOS `origin/main` 0b50a514b1, Android `origin/main` f55f849cc (both via `git show`, no branch switch).

Two layers, both bundled in every edition:

1. **Legacy catalog** `smartbirdid.sqlite3` (iOS `SmartBirdID/SmartBirdID/Common/Resources/smartbirdid.sqlite3`, blob 2d12e880; Android
   `SmartBirdID/database/src/main/assets/databases/smartbirdid.sqlite3`, blob 86de9a89). 2,467 species. Range = `$`-separated place tokens
   (country `MX`, or subdivision `US-TX`, `BR-SP`, `IN-KA`, `AU-QLD`, `CA-ON`) in the four season columns `summer/fall/winter/spring`.
   The country/region set on iOS and Android is identical for every species (script check `legacy_same = true`).
   - iOS: `Species.isRegional(isoCountryCode:isoAreaCode:)` — `Common/Core/Models/Species+SmartBirdID.swift:209`; only for countries in
     `SBIConstants.rangeAddedCountries` (`Common/Core/Constants/SBIConstants.swift:48`, 82 codes: Americas, 17 European, AU/NZ/PG, IN, JP,
     ZA NA BW MG MZ ZM AO TZ KE MA); others return nil = "not mapped". Lists: `BirdManager.allowsLocalization` (`BirdManager.swift:698`),
     scope chosen in `effectiveScope` (`:1420`). The `na/eu/au/asia` flags only feed the "continental vs international" split
     (`Species+SmartBirdID.swift:375`, `#if NA → na`, `EU → eu`, `AU → au`, `IN → asia`).
   - Android: `RANGE_ADDED_COUNTRIES` (`app/src/main/java/com/smartbirdid/app/constants/SBIBaseConstants.kt:26`); `BirdTypeExt.kt:25`
     shows local lists when `fieldGuide || country in RANGE_ADDED_COUNTRIES`.
2. **BirdCore** (catalog 2026.12, 10,984 species; `_data/birdcore_split/*` → bundled split) plus the **BirdCore range pack**
   `birdcore_range_pack_2026.9.bin` (format 2, 10,978 species, 836 H3 res-1 tiles, 381 place codes = 245 countries + 136 subdivisions of
   AU/BR/CA/IN/US). Same blob 7bed2a44 on both platforms (iOS `_data/birdcore_range_pack/`, bundled by name in `FieldGuide.swift:296`;
   Android asset `range_pack/birdcore_range_pack_2026.9.bin`, `RangePackStore.kt:23`).
   - "Birds found around here": `FieldGuidePlaces.aroundHereListed` (`FieldGuide.swift:337`): phone's H3 cell + month, else region code
     (subdivision, else country), else A–Z.
   - Photo ID first pass = the pack's list for the photo's state/country, any month (`MultiModelCandidateBuilder.swift:65`).
   - Sound ID mask = today's mask ∪ pack list (`SoundIDv2Coordinator.swift:852`, `SoundIDWorldMask` in `WorldCoverage.swift`); iOS only:
     away from North America the whole pack list is added and the continent comes from a world table (`Continent.awayFromHome`,
     `Continent.swift:87`, r738, merged bb1a321336 on 2026-11-09). Empty legacy lists show "We don't have local lists for this area yet"
     (`SearchBirdViewController.swift:450`). Android: no r738 equivalent (grep `awayFromHome|noLocalLists` in `*.kt`: 0 hits).

**Remote Config "world" switches** (same names, same code defaults on both platforms and all editions):

| Key | Code default | Where |
|---|---|---|
| `birdcore_field_guide_enabled` | false | iOS `FieldGuide.swift:21-22`; Android `catalog/FieldGuide.kt:14`, `res/xml/remote_config_defaults.xml:64` |
| `photo_id_world_enabled` | false (needs field guide) | iOS `WorldCoverage.swift:19,21`, defaults `AppDelegate.swift:1393`; Android `WorldCoverage.kt:15`, xml `:69` |
| `sound_id_world_enabled` | false (needs field guide) | iOS `WorldCoverage.swift:20`, `AppDelegate.swift:1394`; Android `WorldCoverage.kt:16`, xml `:73` |

Production values (HANDOFF, not checked in the console): release-day plan "ADD true" all three in every project (HANDOFF.md:716);
owner ruling 2026-11-05 "turn on Sound ID everywhere" (:692); EU's three and IN's field guide added and working 2026-11-07 (:777-778, :796).
So all four regions are taken as **world on**.

## 2. Method (per country)

- **Species (n)** = BirdCore species with a non-vagrant range-pack group in any res-4 cell of the country's `code_cells` entry, any month,
  any status (GBIF-placed groups included, as "around here" allows). Vagrants change almost nothing (US 845 vs 846 with vagrants).
  Reader written from `BirdCore/birdcore/docs/BirdCore_Range_Pack_Format.md` (key → tile/codes per §4; no h3 library needed).
- **Sound ID label** = species code in the Perch v2b head (`head_classes_v2b.json`, 10,298 classes, identical on iOS `_perch/` and
  Android `app/src/main/assets/perch/` blob 6c31d48a) after `head_code_alias.csv` bridges.
- **Catalog photo** = `catalog_display_image.image_id` not null in `birdcore_media_app.sqlite` (7,894 species; blobs are 32-byte hashes →
  hosted photos via `catalog_images` switch, not bundled).
- **Photo ID**: with `photo_id_world_enabled` the cloud model's candidates are the pack list, so every pack species is a candidate
  (100 % by construction; accuracy outside NA was never measured — HANDOFF.md:601). On-device NA classifier labels (iOS
  `SmartBirdID-NA/Resources/NABirdsImageClassifier.mlmodel`, 388 species by `strings`) are in CSV column `clf_na` only.
- **Coverage % ("Photo ID + Sound ID + photo")** = share of n with a Perch label AND a catalog photo.
- **Full SBID page %** = share of n that is one of the 2,467 legacy species (curated page, bundled photos — 3,364 imagesets across
  `Assets/Birds/*.xcassets` —, legacy songs or `Resources/Songs` (1,539 species) or BirdCore samples (197 species)).
- **Recordings %** = legacy `songs` non-empty or bundled `Songs/` folder or BirdCore `media_assets.role='canonical_sample'`.
- **Names in lang %** = species with a BirdCore name (`birdcore_names_<loc>.sqlite`, `species_common_name`) or a legacy `comName*`
  in the locale the app would use (BirdCore `name_locale_fallback`, e.g. BR → pt_BR, MX → es_MX). Blank = no app name locale.
- **Legacy local lists** = country in `rangeAddedCountries` (Backyard/Regional lists from the legacy tokens).
- **Sound ID measured** = r738 shipped rule, set B (the pack's local birds), top-1 %, from
  `smart_bird_id_ios/_orchestrator/r738-proofs/sound/candidates_by_country.tsv` (origin/main). Small clip counts — indicative only.
- **Group**: strong = coverage ≥ 93 % AND full page ≥ 60 % AND legacy local lists; OK = coverage ≥ 88 % AND (full page ≥ 30 % OR
  legacy lists); weak = the rest. Thresholds are mine, chosen to separate the measured r736/r738 cases (Lima/São Paulo "OK with flaws",
  Nairobi/Dubai blocked before r738).

Key SQL (legacy tokens; same on Android's DB):
```sql
SELECT sciName, ebird_code, summer, fall, winter, spring, songs FROM Species;          -- 2,467 rows; token country = part before '-'
SELECT DISTINCT species_code FROM catalog_display_image WHERE image_id IS NOT NULL;     -- 7,894 (birdcore_media_app.sqlite)
SELECT DISTINCT species_id FROM media_assets WHERE role='canonical_sample';            -- 197
SELECT species_code FROM species_common_name WHERE common_name <> '';                  -- per birdcore_names_<loc>.sqlite
```
Name-file sizes (species): en 11,167, es/es_ES 11,150, es_MX 11,144, fr/fr_CA 11,167, de 10,999, nl 11,133, sv/no 11,128, pl 11,163,
cs 7,234, **pt_BR/pt_PT 3,063, zh_SIM 1,672, it 643, ar 570** (it/zh/pt fall back to legacy names for the 2,467 legacy species).

## 3. Results

**All 245 codes:** 48 strong, 124 OK, 73 weak (CSV). Data are the same in every edition (below), so the ranking is the NA app's.

**Strong (coverage ≥ 93 %, full pages ≥ 60 %, local lists):** Western/Northern Europe (AT BE PL CH DE DK NO FR RO GB NL GR IE UA IT SE PT
ES), North America (CA US MX), Central America (BZ SV GT), the Caribbean (AW BQ TC AI MF VG VI CW SX JM KY CU BS PR BL MS GP KN BB GD AG MQ
HT), Morocco (MA).

**OK (good ID data, thin "full" pages and/or no legacy local lists):** the rest of Europe and the Caucasus (e.g. CZ HU SK FI BG RS HR GE
AM AZ TR), the Middle East and North Africa (IL 96 %, AE 96 %, EG 97 %, JO LB KW QA BH OM SA IQ TN DZ LY), Central Asia, the southern cone
and Andes (AR 94, CL 93, UY 96, PY 97, EC 91, BO 91, CO 90, VE 88, GY/SR/GF), southern Africa (ZA 90, BW NA ZW LS SZ), Sahel/West Africa
(SN ML NE GM GW), South/East Asia (IN 89, LK, NP, BD, BT, JP 90, KR, TW, HK, MN), Australia (AU 89), Costa Rica/Honduras/Nicaragua/Panama
(no NA weakness: CR 98 % with full pages 47 %).

**Weak (coverage < 88 % or no lists + thin pages):** Brazil (84; full pages 17 %), Peru (87; 17 %), East/Central Africa (KE 83, TZ 81,
UG 80, ET 85, RW, BI, CD, CM, NG 78, GH 83), Madagascar 75, China 86, Malaysia 84, Philippines 64, Indonesia 56, New Guinea (PG 52),
Pacific islands (SB 54, FJ 70, VU 75, NC, WS), NZ 87. Main cause: **no catalog photo** (ID 58 %, PG 54 %, PH 68 %, BR 86 %, KE 86 %);
Sound ID labels stay 88–98 % everywhere.

**Measured Sound ID (r738, set B, top-1):** KE 100 (22 clips), NG 91.7 (24), TH 87.5 (16), ZA 95.8 (24), JP 80.7 (57), IN 79.6 (294),
GB 78.9 (369), BR 68.8 (32), EC 68.5, CO 67.4 (89), PE 67.3 (104), US 65.2 (1,708), MX 58.4 (329). South America ≈ the US level.

### Where the NA flagship would be strong if it opened (free zone = no app sells there on iOS)
- **Strong now:** the Caribbean outside NA's list — Antigua & Barbuda 95, Barbados 95, Grenada 95, St Kitts & Nevis 96, Haiti 93
  (all strong); Dominican Republic 92.6, St Vincent 92, St Lucia 90, Trinidad & Tobago 97 (full pages 46 %) are OK. (PR/VI/AW/CW
  score strong but sell under the US/NL storefronts or have none.)
- **Strong-ish (OK; English/Spanish UI; legacy local lists except ZW):** Argentina, Chile, Uruguay, Paraguay, Colombia, Ecuador, Bolivia, Venezuela,
  Guyana, Suriname, South Africa, Namibia, Botswana, Zimbabwe — good ID data, but few full pages (17–44 %).
- **OK data, no UI language:** Israel (he), UAE/Saudi/Qatar/Kuwait/Bahrain/Oman/Jordan/Lebanon/Egypt/Tunisia/Algeria (ar), Georgia (ka).
  Coverage 92–98 % and full pages 66–89 % (Palearctic birds; SD/SO/YE/MR lower), but no Arabic/Hebrew/Georgian UI, Arabic names only
  570 species (+ legacy), and no legacy local lists except MA (Garden/Regional show the "no local lists" message on iOS).
- **Weak:** Brazil (pt-BR UI exists; data weakest of the big markets: 86 % photos, 17 % full pages), Peru, Kenya, Tanzania, Uganda,
  Nigeria, Ghana, Ethiopia, Madagascar.

### UI languages
iOS: cs, de, en(+AU/GB/IN), es(+419/US), fr(+CA), it, nb, nl, pl, pt-BR, pt-PT, sv, zh-Hans. Android: en, es, fr.
- iOS free-zone countries without a UI language (strong/OK data): all Arabic countries, IL, GE, (FO/GL da, AD ca, KP ko — not real markets).
- Android NA: no Portuguese → Brazil (and Portugal/Angola/Mozambique) fall back to English.
- Sold today but no UI language: EU (fi, da, hu, ro, el, bg, hr, sk, sl, sr, et, lv, lt, tr, uk, ru, kk…), IN (hi + every Asian language
  except zh-Hans; no ja/ko/zh-Hant).

## 4. Per edition
- **Same data everywhere:** one `smartbirdid.sqlite3` per platform (iOS shared by the 4 targets; country tokens identical iOS vs Android),
  same range pack blob, same BirdCore catalog 2026.12 (`catalog_meta.seed_digest` 471c5d02… on both), same Perch v2b head. So EU/AU/IN can
  identify the same world species; the differences are the `continental` flag (`#if`), the legacy on-device image classifier (labels by
  `strings`: NA 388, EU 227, AU 348, IN 281 species), and iOS-only r738 "away from home" behaviour, which is compiled into NA only.
- **NA (16 iOS / 10 Play):** 11 strong, 5 OK (CR, HN, NI, PA: full pages 41–59 %; BM: no legacy local lists). Median coverage 97.5 %.
- **EU (45 iOS / 43 Play):** 18 strong, 27 OK (no legacy local lists in CZ HU SK FI EE LV LT SI HR BA RS ME AL MK BG MD BY CY IS LU KZ AM AZ
  TR RU XK; data still 93–99 %). Median coverage 98.3 %, full pages 97 %.
- **AU (3 iOS / 7 Play):** AU 89 OK, NZ 87 weak, PG 52 weak; FJ/SB/VU/WS (Play) 54–75 weak.
- **IN (33 iOS):** 22 OK (IN 89, JP 90, KR 94, TW/HK 96, LK, NP, central Asia), 11 weak (MY 84, PH 64, ID 56, BN, MV and Pacific islands).

## 5. Owner/orchestrator notes on countries (quoted)
- 2026-11-06, `HANDOFF.md:756`: "Owner: NA Smart Bird ID = worldwide flagship; EU/AU/IN stay in region" … "Owner decision open: when the
  flagship opens in new countries (BP §3.5)" (`HANDOFF.md:764-765`).
- 2026-11-07, `HANDOFF.md:779`: "owner ruled §3.5 — flagship opens early, only where no regional app sells." Letter
  `~/Developer/YellowCardinal/BirdPlatform/bird_platform/docs/migration/SmartBirdID_Flagship_Timing_2026-11-07.md`: "opens in new
  countries before North America moves, but only where no regional app sells. No date yet".
- 2026-11-07, `HANDOFF.md:782`: "Flagship free zone on iOS = S. America, rest of Caribbean, Africa, Middle East, Georgia."
- Territories: `~/Developer/Sobremesa/SmartBirdID/smart_bird_id_cloud/_orchestrator/territories-2026-11.md` (NA iOS 16, EU 45, AU 3,
  IN 35 → 34 after China removed; Play NA 10, EU 43, AU 7; "Flagship Wave 1 note": GF/GP/MQ sell under France on Play — leave out).
- 2026-11-07, `HANDOFF.md:794` (r736): "South America OK with flaws; Kenya/UAE blocked (continent table, no range data, Sound ID 9%)";
  fixed by r738 (merged 2026-11-09, `HANDOFF.md:825`): Nairobi Sound ID 9.1 → 100 %, Dubai gets the "no local lists" message.
  Bird Platform's 4 conditions for new-country users (`HANDOFF.md:784`), incl. "legal check per country".
- 2026-11-12, `HANDOFF.md:864`: roadmap "R3 Feb-Mar … NA flagship new countries".
- 2026-12-02, `HANDOFF.md:1382` and `store-listings/brief.md`: "Countries = owner decision after the audit".

## 6. Caveats
- Coverage measures **data presence**, not accuracy. Photo ID outside NA is unmeasured; Sound ID samples per country are small.
- Range pack cells include coastal water and border cells (a res-4 cell can belong to two countries), so counts lean high for small
  and coastal countries (e.g. microstates, islands).
- "Free zone" = not in any iOS list; some codes have no App Store storefront (e.g. CU, GP, MQ, RE, GF, many territories) — check the
  storefront list before using a row.
- Android NA lacks r738 (continent/season/no-lists handling) — opening Play countries outside the Americas would show North American
  defaults; Play free zone should start with the Americas.
- Production Remote Config values are from HANDOFF, not read from the console.
- Group thresholds are a judgement; the CSV has the raw counts for re-cutting.

### Table A. Flagship free zone: sold by no app on iOS today (148 codes)

| ISO | Country | Group | Species | Photo ID + Sound ID + photo % | Sound ID label % | Catalog photo % | Full SBID page % | Recordings % | Lang | UI iOS/Android | Names in lang % | Legacy local lists | Sound ID top-1 % measured (clips) |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|---:|---|---|
| AW | Aruba | strong | 339 | 98.5 | 98.8 | 99.7 | 63.7 | 47.5 | en | yes/yes | 100.0 | yes | — |
| BQ | Caribbean Netherlands | strong | 205 | 98.0 | 98.0 | 100.0 | 88.3 | 69.3 | en | yes/yes | 100.0 | yes | — |
| MF | St. Martin | strong | 79 | 97.5 | 97.5 | 100.0 | 96.2 | 84.8 | fr | yes/yes | 100.0 | yes | — |
| VG | British Virgin Islands | strong | 112 | 97.3 | 97.3 | 100.0 | 92.9 | 84.8 | en | yes/yes | 100.0 | yes | — |
| VI | U.S. Virgin Islands | strong | 110 | 97.3 | 97.3 | 100.0 | 92.7 | 84.5 | en | yes/yes | 100.0 | yes | — |
| SX | Sint Maarten | strong | 72 | 97.2 | 97.2 | 100.0 | 93.1 | 81.9 | en | yes/yes | 100.0 | yes | — |
| CW | Curaçao | strong | 143 | 97.2 | 97.2 | 100.0 | 91.6 | 79.7 | en | yes/yes | 100.0 | yes | — |
| MA | Morocco | strong | 356 | 97.2 | 98.6 | 98.6 | 81.5 | 75.8 | ar | no/no | 91.0 | yes | — |
| CU | Cuba | strong | 266 | 97.0 | 97.4 | 98.5 | 81.2 | 75.6 | es | yes/yes | 100.0 | yes | — |
| PR | Puerto Rico | strong | 204 | 96.6 | 97.1 | 99.0 | 87.3 | 72.5 | es | yes/yes | 100.0 | yes | — |
| BL | St. Barthélemy | strong | 56 | 96.4 | 96.4 | 100.0 | 98.2 | 83.9 | fr | yes/yes | 100.0 | yes | — |
| MS | Montserrat | strong | 119 | 95.8 | 96.6 | 99.2 | 90.8 | 77.3 | en | yes/yes | 100.0 | yes | — |
| KN | St. Kitts & Nevis | strong | 94 | 95.7 | 96.8 | 98.9 | 89.4 | 76.6 | en | yes/yes | 100.0 | yes | — |
| GP | Guadeloupe | strong | 138 | 95.7 | 96.4 | 98.6 | 84.8 | 73.2 | fr | yes/yes | 100.0 | yes | — |
| BB | Barbados | strong | 87 | 95.4 | 95.4 | 100.0 | 90.8 | 82.8 | en | yes/yes | 100.0 | yes | — |
| GD | Grenada | strong | 104 | 95.2 | 96.2 | 98.1 | 80.8 | 68.3 | en | yes/yes | 100.0 | yes | — |
| AG | Antigua & Barbuda | strong | 120 | 95.0 | 95.8 | 98.3 | 90.0 | 76.7 | en | yes/yes | 100.0 | yes | — |
| MQ | Martinique | strong | 97 | 93.8 | 96.9 | 95.9 | 80.4 | 67.0 | fr | yes/yes | 100.0 | yes | — |
| HT | Haiti | strong | 245 | 93.1 | 97.1 | 94.7 | 78.4 | 72.2 | fr | yes/yes | 100.0 | yes | — |
| FO | Faroe Islands | ok | 84 | 100.0 | 100.0 | 100.0 | 100.0 | 98.8 | da | no/no |  | no | — |
| PM | St. Pierre & Miquelon | ok | 122 | 99.2 | 99.2 | 100.0 | 96.7 | 95.9 | fr | yes/yes | 100.0 | no | — |
| JE | Jersey | ok | 228 | 98.7 | 98.7 | 100.0 | 100.0 | 98.2 | en | yes/yes | 100.0 | no | — |
| AX | Åland Islands | ok | 206 | 98.5 | 98.5 | 100.0 | 100.0 | 98.1 | sv | yes/no | 100.0 | no | — |
| GL | Greenland | ok | 66 | 98.5 | 98.5 | 100.0 | 98.5 | 97.0 | da | no/no |  | no | — |
| LI | Liechtenstein | ok | 232 | 98.3 | 98.3 | 100.0 | 98.7 | 95.7 | de | yes/no | 100.0 | no | — |
| GG | Guernsey | ok | 165 | 98.2 | 98.2 | 100.0 | 100.0 | 98.2 | en | yes/yes | 100.0 | no | — |
| IM | Isle of Man | ok | 209 | 98.1 | 98.1 | 100.0 | 99.5 | 97.6 | en | yes/yes | 100.0 | no | — |
| VA | Vatican City | ok | 212 | 98.1 | 98.1 | 100.0 | 97.6 | 95.8 | it | yes/no | 100.0 | no | — |
| AD | Andorra | ok | 206 | 98.1 | 98.1 | 100.0 | 96.6 | 94.7 | ca | no/no |  | no | — |
| LB | Lebanon | ok | 293 | 98.0 | 98.3 | 99.7 | 84.6 | 78.2 | ar | no/no | 99.3 | no | — |
| SM | San Marino | ok | 223 | 97.8 | 97.8 | 100.0 | 96.9 | 94.6 | it | yes/no | 100.0 | no | — |
| GI | Gibraltar | ok | 270 | 97.8 | 98.1 | 99.6 | 93.0 | 87.8 | en | yes/yes | 100.0 | no | — |
| MC | Monaco | ok | 260 | 97.7 | 97.7 | 100.0 | 96.2 | 93.5 | fr | yes/yes | 100.0 | no | — |
| GE | Georgia | ok | 307 | 97.7 | 98.0 | 99.7 | 88.9 | 83.7 | ka | no/no |  | no | — |
| TN | Tunisia | ok | 278 | 97.5 | 97.8 | 99.6 | 85.6 | 79.5 | ar | no/no | 94.2 | no | — |
| SY | Syria | ok | 345 | 97.4 | 98.3 | 99.1 | 82.3 | 75.1 | ar | no/no | 98.0 | no | — |
| KW | Kuwait | ok | 265 | 97.4 | 98.1 | 99.2 | 79.6 | 70.6 | ar | no/no | 96.6 | no | — |
| QA | Qatar | ok | 179 | 97.2 | 97.2 | 100.0 | 82.7 | 73.7 | ar | no/no | 98.9 | no | — |
| LY | Libya | ok | 211 | 97.2 | 97.6 | 99.5 | 78.2 | 72.0 | ar | no/no | 92.4 | no | — |
| EG | Egypt | ok | 359 | 97.2 | 97.8 | 99.4 | 74.1 | 65.5 | ar | no/no | 95.3 | no | — |
| IQ | Iraq | ok | 348 | 97.1 | 98.0 | 99.1 | 79.0 | 69.8 | ar | no/no | 96.0 | no | — |
| TT | Trinidad & Tobago | ok | 512 | 97.1 | 98.0 | 99.0 | 45.9 | 29.3 | en | yes/yes | 100.0 | yes | — |
| BH | Bahrain | ok | 169 | 97.0 | 97.0 | 100.0 | 82.8 | 74.6 | ar | no/no | 98.8 | no | — |
| PY | Paraguay | ok | 695 | 96.7 | 99.3 | 97.1 | 26.6 | 12.8 | es | yes/yes | 100.0 | yes | — |
| DZ | Algeria | ok | 325 | 96.6 | 97.5 | 98.8 | 81.2 | 73.5 | ar | no/no | 91.7 | no | — |
| PS | Palestinian Territories | ok | 319 | 96.6 | 97.5 | 99.1 | 78.4 | 72.1 | ar | no/no | 98.4 | no | — |
| IL | Israel | ok | 342 | 96.5 | 97.7 | 98.8 | 76.6 | 70.2 | he | no/no |  | no | — |
| JO | Jordan | ok | 344 | 96.2 | 97.4 | 98.8 | 76.5 | 69.8 | ar | no/no | 98.5 | no | — |
| RE | Réunion | ok | 52 | 96.2 | 98.1 | 96.2 | 57.7 | 48.1 | fr | yes/yes | 100.0 | no | — |
| UY | Uruguay | ok | 448 | 96.0 | 97.8 | 97.8 | 39.3 | 23.4 | es | yes/yes | 100.0 | yes | — |
| AE | United Arab Emirates | ok | 259 | 95.8 | 96.5 | 99.2 | 76.8 | 64.9 | ar | no/no | 95.0 | no | — |
| IR | Iran | ok | 466 | 95.1 | 97.2 | 97.9 | 74.7 | 64.6 | fa | no/no |  | no | — |
| LS | Lesotho | ok | 443 | 94.8 | 97.1 | 97.5 | 44.5 | 18.3 | en | yes/yes | 100.0 | no | — |
| SZ | Eswatini | ok | 550 | 94.5 | 96.5 | 97.6 | 43.5 | 17.3 | en | yes/yes | 100.0 | no | — |
| AR | Argentina | ok | 1000 | 94.5 | 98.4 | 95.7 | 24.1 | 12.4 | es | yes/yes | 100.0 | yes | — |
| FK | Falkland Islands | ok | 89 | 94.4 | 94.4 | 100.0 | 37.1 | 24.7 | en | yes/yes | 100.0 | yes | — |
| GF | French Guiana | ok | 676 | 94.1 | 97.9 | 95.9 | 30.2 | 17.0 | fr | yes/yes | 100.0 | yes | — |
| EH | Western Sahara | ok | 179 | 93.9 | 96.6 | 96.6 | 77.1 | 70.4 | ar | no/no | 89.9 | no | — |
| KP | North Korea | ok | 325 | 93.8 | 95.7 | 97.8 | 73.5 | 56.6 | ko | no/no |  | no | — |
| BD | Bangladesh | ok | 778 | 93.6 | 97.2 | 95.5 | 44.1 | 26.0 | bn | no/no |  | no | — |
| SR | Suriname | ok | 702 | 93.6 | 98.0 | 95.3 | 29.8 | 17.0 | nl | yes/no | 100.0 | yes | — |
| OM | Oman | ok | 313 | 93.3 | 95.8 | 97.4 | 70.0 | 58.1 | ar | no/no | 89.5 | no | — |
| MR | Mauritania | ok | 497 | 92.8 | 96.4 | 96.0 | 54.9 | 37.4 | ar | no/no | 64.0 | no | — |
| DM | Dominica | ok | 121 | 92.6 | 95.0 | 95.0 | 81.8 | 69.4 | en | yes/yes | 100.0 | yes | — |
| DO | Dominican Republic | ok | 217 | 92.6 | 97.2 | 94.5 | 76.5 | 69.6 | es | yes/yes | 100.0 | yes | — |
| CL | Chile | ok | 445 | 92.6 | 95.5 | 96.2 | 32.8 | 23.4 | es | yes/yes | 100.0 | yes | — |
| DJ | Djibouti | ok | 400 | 92.5 | 96.8 | 95.8 | 58.0 | 38.0 | fr | yes/yes | 100.0 | no | — |
| BW | Botswana | ok | 599 | 92.5 | 96.8 | 95.5 | 41.4 | 15.0 | en | yes/yes | 100.0 | yes | — |
| VC | St. Vincent & Grenadines | ok | 104 | 92.3 | 96.2 | 94.2 | 73.1 | 60.6 | en | yes/yes | 100.0 | yes | — |
| SA | Saudi Arabia | ok | 410 | 91.7 | 96.8 | 94.9 | 66.3 | 56.3 | ar | no/no | 86.8 | no | — |
| EC | Ecuador | ok | 1640 | 91.3 | 97.4 | 93.0 | 20.5 | 11.4 | es | yes/yes | 99.9 | yes | 68.5 (54) |
| BO | Bolivia | ok | 1483 | 90.9 | 98.7 | 91.7 | 17.5 | 8.0 | es | yes/yes | 100.0 | yes | — |
| GM | Gambia | ok | 523 | 90.4 | 95.6 | 94.5 | 46.3 | 30.2 | en | yes/yes | 100.0 | no | — |
| ER | Eritrea | ok | 573 | 90.4 | 95.6 | 94.1 | 45.9 | 27.9 | en | yes/yes | 100.0 | no | — |
| NA | Namibia | ok | 649 | 90.3 | 95.4 | 94.6 | 42.4 | 17.7 | en | yes/yes | 100.0 | yes | — |
| ZA | South Africa | ok | 771 | 90.1 | 94.7 | 94.8 | 39.0 | 17.0 | en | yes/yes | 100.0 | yes | 95.8 (24) |
| CO | Colombia | ok | 1934 | 90.1 | 97.6 | 91.6 | 19.9 | 11.6 | es | yes/yes | 99.9 | yes | 67.4 (89) |
| AQ | Antarctica | ok | 40 | 90.0 | 90.0 | 100.0 | 45.0 | 27.5 | - | no/no |  | no | — |
| ZW | Zimbabwe | ok | 657 | 90.0 | 96.3 | 93.3 | 38.5 | 13.9 | en | yes/yes | 100.0 | no | — |
| SD | Sudan | ok | 664 | 89.6 | 94.9 | 93.1 | 43.2 | 26.5 | ar | no/no | 54.1 | no | — |
| LC | St. Lucia | ok | 114 | 89.5 | 94.7 | 91.2 | 71.1 | 58.8 | en | yes/yes | 100.0 | yes | — |
| NF | Norfolk Island | ok | 57 | 89.5 | 93.0 | 94.7 | 59.6 | 52.6 | en | yes/yes | 100.0 | no | — |
| GW | Guinea-Bissau | ok | 511 | 89.4 | 95.3 | 93.7 | 46.4 | 29.9 | pt | yes/no | 77.1 | no | — |
| NE | Niger | ok | 514 | 89.3 | 95.7 | 92.8 | 44.6 | 26.5 | fr | yes/yes | 100.0 | no | — |
| GY | Guyana | ok | 849 | 89.3 | 97.8 | 90.8 | 27.3 | 16.0 | en | yes/yes | 100.0 | yes | — |
| SN | Senegal | ok | 601 | 89.0 | 95.5 | 93.0 | 45.3 | 30.0 | fr | yes/yes | 100.0 | no | — |
| ML | Mali | ok | 556 | 88.8 | 95.1 | 92.6 | 42.6 | 25.5 | fr | yes/yes | 100.0 | no | — |
| VE | Venezuela | ok | 1430 | 88.0 | 96.9 | 89.3 | 23.8 | 14.3 | es | yes/yes | 100.0 | yes | — |
| PE | Peru | weak | 1914 | 87.3 | 97.9 | 88.5 | 17.0 | 9.1 | es | yes/yes | 100.0 | yes | 67.3 (104) |
| SO | Somalia | weak | 566 | 87.1 | 95.1 | 90.8 | 43.8 | 25.3 | ar | no/no | 51.1 | no | — |
| BF | Burkina Faso | weak | 549 | 86.9 | 95.1 | 91.1 | 41.3 | 24.4 | fr | yes/yes | 100.0 | no | — |
| MZ | Mozambique | weak | 760 | 86.8 | 95.9 | 90.4 | 37.8 | 16.4 | pt | yes/no | 52.8 | yes | — |
| GS | So. Georgia & So. Sandwich Isl. | weak | 45 | 86.7 | 86.7 | 100.0 | 35.6 | 20.0 | en | yes/yes | 100.0 | no | — |
| TG | Togo | weak | 633 | 86.6 | 95.1 | 91.0 | 35.1 | 21.0 | fr | yes/yes | 100.0 | no | — |
| CV | Cape Verde | weak | 59 | 86.4 | 93.2 | 91.5 | 71.2 | 67.8 | pt | yes/no | 100.0 | no | — |
| YE | Yemen | weak | 349 | 86.2 | 95.7 | 90.3 | 60.2 | 44.7 | ar | no/no | 76.8 | no | — |
| BJ | Benin | weak | 653 | 86.2 | 94.9 | 90.8 | 35.1 | 20.8 | fr | yes/yes | 100.0 | no | — |
| CN | China mainland | weak | 1382 | 86.1 | 96.7 | 88.6 | 41.0 | 27.4 | zh-Hans | yes/no | 98.5 | no | 79.2 (106) |
| TD | Chad | weak | 611 | 85.8 | 95.1 | 89.0 | 38.8 | 22.3 | fr | yes/yes | 100.0 | no | — |
| SS | South Sudan | weak | 916 | 85.8 | 95.0 | 89.1 | 30.3 | 15.9 | en | yes/yes | 100.0 | no | — |
| AS | American Samoa | weak | 55 | 85.5 | 89.1 | 92.7 | 47.3 | 43.6 | en | yes/yes | 100.0 | no | — |
| MH | Marshall Islands | weak | 48 | 85.4 | 89.6 | 91.7 | 62.5 | 54.2 | en | yes/yes | 100.0 | no | — |
| MU | Mauritius | weak | 60 | 85.0 | 98.3 | 86.7 | 58.3 | 46.7 | fr | yes/yes | 100.0 | no | — |
| TV | Tuvalu | weak | 46 | 84.8 | 89.1 | 91.3 | 56.5 | 52.2 | en | yes/yes | 100.0 | no | — |
| ET | Ethiopia | weak | 843 | 84.7 | 95.4 | 87.8 | 35.8 | 20.0 | am | no/no |  | no | — |
| MW | Malawi | weak | 674 | 84.6 | 96.0 | 88.0 | 34.3 | 13.8 | en | yes/yes | 100.0 | no | — |
| BR | Brazil | weak | 1809 | 84.1 | 97.6 | 85.5 | 17.4 | 9.3 | pt | yes/no | 98.9 | yes | 68.8 (32) |
| ZM | Zambia | weak | 784 | 83.8 | 95.8 | 87.1 | 32.5 | 12.2 | en | yes/yes | 100.0 | yes | — |
| BI | Burundi | weak | 804 | 83.8 | 94.2 | 87.3 | 26.7 | 12.1 | fr | yes/yes | 100.0 | no | — |
| RW | Rwanda | weak | 821 | 83.7 | 94.0 | 87.2 | 26.2 | 12.3 | fr | yes/yes | 100.0 | no | — |
| MP | Northern Mariana Islands | weak | 61 | 83.6 | 88.5 | 93.4 | 63.9 | 49.2 | en | yes/yes | 100.0 | no | — |
| GU | Guam | weak | 60 | 83.3 | 86.7 | 91.7 | 66.7 | 51.7 | en | yes/yes | 100.0 | no | — |
| YT | Mayotte | weak | 66 | 83.3 | 95.5 | 87.9 | 59.1 | 54.5 | fr | yes/yes | 100.0 | no | — |
| NU | Niue | weak | 47 | 83.0 | 89.4 | 89.4 | 48.9 | 44.7 | en | yes/yes | 100.0 | no | — |
| KE | Kenya | weak | 1131 | 83.0 | 95.6 | 86.2 | 27.7 | 14.1 | en | yes/yes | 100.0 | yes | 100.0 (22) |
| GH | Ghana | weak | 708 | 82.6 | 94.8 | 86.7 | 32.6 | 19.6 | en | yes/yes | 100.0 | no | — |
| SL | Sierra Leone | weak | 632 | 82.6 | 95.1 | 86.2 | 31.6 | 20.3 | en | yes/yes | 100.0 | no | — |
| LR | Liberia | weak | 586 | 82.3 | 94.7 | 86.2 | 30.5 | 20.0 | en | yes/yes | 100.0 | no | — |
| GN | Guinea | weak | 721 | 82.1 | 94.9 | 86.1 | 33.4 | 20.7 | fr | yes/yes | 100.0 | no | — |
| CI | Côte d’Ivoire | weak | 703 | 81.8 | 94.9 | 85.8 | 31.6 | 18.8 | fr | yes/yes | 100.0 | no | — |
| TZ | Tanzania | weak | 1155 | 81.0 | 95.9 | 83.9 | 26.3 | 12.5 | en | yes/yes | 100.0 | yes | — |
| WF | Wallis & Futuna | weak | 57 | 80.7 | 87.7 | 86.0 | 45.6 | 42.1 | fr | yes/yes | 100.0 | no | — |
| UG | Uganda | weak | 1094 | 80.3 | 94.1 | 83.6 | 23.9 | 11.2 | en | yes/yes | 100.0 | no | — |
| IO | Chagos Archipelago | weak | 24 | 79.2 | 83.3 | 91.7 | 62.5 | 54.2 | en | yes/yes | 100.0 | no | — |
| CF | Central African Republic | weak | 760 | 79.1 | 94.7 | 82.2 | 28.0 | 14.9 | fr | yes/yes | 100.0 | no | — |
| AO | Angola | weak | 981 | 79.0 | 95.0 | 82.3 | 27.8 | 11.5 | pt | yes/no | 41.7 | yes | — |
| NG | Nigeria | weak | 924 | 78.0 | 94.5 | 81.5 | 28.9 | 17.1 | en | yes/yes | 100.0 | no | 91.7 (24) |
| TL | Timor-Leste | weak | 281 | 77.9 | 91.5 | 82.6 | 56.9 | 47.7 | pt | yes/no | 82.2 | no | — |
| UM | U.S. Outlying Islands | weak | 36 | 77.8 | 83.3 | 88.9 | 61.1 | 50.0 | en | yes/yes | 100.0 | no | — |
| KI | Kiribati | weak | 57 | 77.2 | 84.2 | 84.2 | 54.4 | 47.4 | en | yes/yes | 100.0 | no | — |
| GA | Gabon | weak | 614 | 76.9 | 94.1 | 80.1 | 25.6 | 14.2 | fr | yes/yes | 100.0 | no | — |
| HM | Heard & McDonald Islands | weak | 43 | 76.7 | 79.1 | 95.3 | 32.6 | 18.6 | en | yes/yes | 100.0 | no | — |
| CK | Cook Islands | weak | 47 | 76.6 | 87.2 | 85.1 | 51.1 | 46.8 | en | yes/yes | 100.0 | no | — |
| CM | Cameroon | weak | 938 | 76.2 | 94.5 | 79.1 | 27.9 | 16.2 | fr | yes/yes | 100.0 | no | — |
| NC | New Caledonia | weak | 137 | 75.9 | 89.8 | 79.6 | 56.9 | 53.3 | fr | yes/yes | 100.0 | no | — |
| CG | Congo - Brazzaville | weak | 702 | 75.9 | 94.2 | 79.1 | 25.8 | 13.7 | fr | yes/yes | 100.0 | no | — |
| MG | Madagascar | weak | 247 | 75.3 | 93.5 | 79.8 | 31.2 | 23.5 | fr | yes/yes | 100.0 | yes | — |
| CD | Congo - Kinshasa | weak | 1194 | 75.2 | 93.4 | 78.2 | 24.1 | 11.6 | fr | yes/yes | 100.0 | no | — |
| SC | Seychelles | weak | 55 | 74.5 | 92.7 | 80.0 | 50.9 | 45.5 | fr | yes/yes | 100.0 | no | — |
| GQ | Equatorial Guinea | weak | 564 | 73.6 | 94.0 | 76.8 | 24.3 | 16.1 | es | yes/yes | 100.0 | no | — |
| TF | French Southern Territories | weak | 48 | 72.9 | 79.2 | 91.7 | 31.2 | 18.8 | fr | yes/yes | 100.0 | no | — |
| PN | Pitcairn Islands | weak | 42 | 71.4 | 83.3 | 83.3 | 47.6 | 40.5 | en | yes/yes | 100.0 | no | — |
| WS | Samoa | weak | 75 | 70.7 | 88.0 | 76.0 | 40.0 | 36.0 | en | yes/yes | 100.0 | no | — |
| FJ | Fiji | weak | 124 | 70.2 | 87.9 | 74.2 | 41.9 | 37.1 | en | yes/yes | 100.0 | no | — |
| KM | Comoros | weak | 95 | 68.4 | 90.5 | 73.7 | 43.2 | 40.0 | fr | yes/yes | 100.0 | no | — |
| ST | São Tomé & Príncipe | weak | 84 | 66.7 | 96.4 | 70.2 | 41.7 | 28.6 | pt | yes/no | 54.8 | no | — |
| SH | St. Helena | weak | 69 | 65.2 | 75.4 | 82.6 | 49.3 | 37.7 | en | yes/yes | 100.0 | no | — |
| PF | French Polynesia | weak | 89 | 57.3 | 82.0 | 65.2 | 44.9 | 37.1 | fr | yes/yes | 100.0 | no | — |

### Table B. Sold today on iOS by an app (97 codes); last column = store records

| ISO | Country | Group | Species | Photo ID + Sound ID + photo % | Sound ID label % | Catalog photo % | Full SBID page % | Recordings % | Lang | UI iOS/Android | Names in lang % | Legacy local lists | Sound ID top-1 % measured (clips) | Sold by |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|---:|---|---|---|
| TC | Turks & Caicos Islands | strong | 111 | 98.2 | 98.2 | 100.0 | 97.3 | 90.1 | en | yes/yes | 100.0 | yes | — | NA-iOS |
| BZ | Belize | strong | 555 | 98.2 | 98.9 | 99.3 | 66.7 | 52.3 | en | yes/yes | 100.0 | yes | — | NA-iOS |
| CA | Canada | strong | 487 | 97.9 | 97.9 | 100.0 | 97.7 | 96.5 | en | yes/yes | 100.0 | yes | 68.3 (851) | NA-iOS NA-Play |
| SV | El Salvador | strong | 521 | 97.7 | 97.9 | 99.4 | 69.9 | 56.8 | es | yes/yes | 100.0 | yes | — | NA-iOS NA-Play |
| AI | Anguilla | strong | 79 | 97.5 | 97.5 | 100.0 | 96.2 | 84.8 | en | yes/yes | 100.0 | yes | — | NA-iOS |
| GT | Guatemala | strong | 721 | 97.5 | 98.2 | 99.0 | 61.9 | 48.5 | es | yes/yes | 100.0 | yes | — | NA-iOS NA-Play |
| KY | Cayman Islands | strong | 138 | 97.1 | 97.1 | 100.0 | 93.5 | 88.4 | en | yes/yes | 100.0 | yes | — | NA-iOS |
| JM | Jamaica | strong | 208 | 97.1 | 97.6 | 99.5 | 77.4 | 72.1 | en | yes/yes | 100.0 | yes | — | NA-iOS |
| BS | Bahamas | strong | 239 | 96.7 | 97.9 | 98.3 | 93.3 | 88.3 | en | yes/yes | 100.0 | yes | — | NA-iOS |
| MX | Mexico | strong | 1062 | 95.4 | 97.5 | 97.3 | 66.9 | 56.1 | es | yes/yes | 100.0 | yes | 58.4 (329) | NA-iOS NA-Play |
| US | United States | strong | 845 | 95.1 | 96.3 | 98.1 | 94.1 | 87.5 | en | yes/yes | 100.0 | yes | 65.2 (1708) | NA-iOS NA-Play |
| HN | Honduras | ok | 736 | 98.2 | 98.5 | 99.6 | 58.7 | 44.7 | es | yes/yes | 100.0 | yes | — | NA-iOS NA-Play |
| NI | Nicaragua | ok | 743 | 97.8 | 98.3 | 99.5 | 56.1 | 41.6 | es | yes/yes | 100.0 | yes | — | NA-iOS NA-Play |
| CR | Costa Rica | ok | 813 | 97.8 | 98.3 | 99.5 | 47.1 | 32.8 | es | yes/yes | 100.0 | yes | — | NA-iOS |
| BM | Bermuda | ok | 65 | 96.9 | 96.9 | 98.5 | 92.3 | 89.2 | en | yes/yes | 100.0 | no | — | NA-iOS |
| PA | Panama | ok | 907 | 94.8 | 98.0 | 96.6 | 41.0 | 28.0 | es | yes/yes | 99.9 | yes | — | NA-iOS |
| BE | Belgium | strong | 282 | 98.6 | 98.6 | 100.0 | 100.0 | 96.5 | fr | yes/yes | 100.0 | yes | — | EU-iOS EU-Play |
| PL | Poland | strong | 290 | 98.6 | 98.6 | 100.0 | 98.6 | 95.5 | pl | yes/no | 100.0 | yes | — | EU-iOS EU-Play |
| AT | Austria | strong | 287 | 98.6 | 98.6 | 100.0 | 97.6 | 94.4 | de | yes/no | 100.0 | yes | 78.2 (119) | EU-iOS EU-Play |
| DK | Denmark | strong | 274 | 98.5 | 98.5 | 100.0 | 99.6 | 97.1 | da | no/no |  | yes | — | EU-iOS EU-Play |
| NO | Norway | strong | 271 | 98.5 | 98.5 | 100.0 | 99.6 | 97.0 | nb | yes/no | 100.0 | yes | — | EU-iOS EU-Play |
| DE | Germany | strong | 324 | 98.5 | 98.5 | 100.0 | 98.5 | 93.2 | de | yes/no | 100.0 | yes | — | EU-iOS EU-Play |
| CH | Switzerland | strong | 272 | 98.5 | 98.5 | 100.0 | 98.2 | 94.5 | fr | yes/yes | 100.0 | yes | — | EU-iOS EU-Play |
| RO | Romania | strong | 307 | 98.4 | 98.4 | 100.0 | 95.1 | 90.2 | ro | no/no | 100.0 | yes | — | EU-iOS EU-Play |
| FR | France | strong | 370 | 98.4 | 98.4 | 100.0 | 94.9 | 89.7 | fr | yes/yes | 100.0 | yes | — | EU-iOS EU-Play |
| GB | United Kingdom | strong | 286 | 98.3 | 98.3 | 100.0 | 99.7 | 97.2 | en | yes/yes | 100.0 | yes | 78.9 (369) | EU-iOS EU-Play |
| NL | Netherlands | strong | 286 | 98.3 | 98.3 | 100.0 | 99.7 | 96.5 | nl | yes/no | 100.0 | yes | 76.9 (121) | EU-iOS EU-Play |
| GR | Greece | strong | 335 | 98.2 | 98.2 | 100.0 | 93.4 | 88.4 | el | no/no |  | yes | 78.6 (117) | EU-iOS EU-Play |
| IE | Ireland | strong | 213 | 98.1 | 98.1 | 100.0 | 99.1 | 96.7 | en | yes/yes | 100.0 | yes | — | EU-iOS EU-Play |
| UA | Ukraine | strong | 313 | 98.1 | 98.4 | 99.7 | 95.8 | 89.8 | uk | no/no | 100.0 | yes | — | EU-iOS EU-Play |
| SE | Sweden | strong | 300 | 98.0 | 98.0 | 100.0 | 99.3 | 96.3 | sv | yes/no | 100.0 | yes | 77.8 (117) | EU-iOS EU-Play |
| IT | Italy | strong | 351 | 98.0 | 98.0 | 100.0 | 94.9 | 89.5 | it | yes/no | 100.0 | yes | — | EU-iOS EU-Play |
| PT | Portugal | strong | 331 | 97.3 | 97.6 | 99.4 | 91.5 | 86.4 | pt | yes/no | 100.0 | yes | 78.1 (114) | EU-iOS EU-Play |
| ES | Spain | strong | 392 | 96.9 | 97.7 | 99.0 | 88.0 | 80.9 | es | yes/yes | 100.0 | yes | 76.9 (121) | EU-iOS EU-Play |
| IS | Iceland | ok | 92 | 98.9 | 98.9 | 100.0 | 100.0 | 97.8 | is | no/no |  | no | 72.0 (25) | EU-iOS EU-Play |
| SI | Slovenia | ok | 290 | 98.6 | 98.6 | 100.0 | 95.9 | 92.1 | sl | no/no |  | no | — | EU-iOS EU-Play |
| RS | Serbia | ok | 291 | 98.6 | 98.6 | 100.0 | 95.5 | 91.4 | sr | no/no |  | no | — | EU-iOS EU-Play |
| CZ | Czechia | ok | 262 | 98.5 | 98.5 | 100.0 | 98.5 | 95.0 | cs | yes/no | 100.0 | no | — | EU-iOS EU-Play |
| HU | Hungary | ok | 271 | 98.5 | 98.5 | 100.0 | 98.2 | 94.5 | hu | no/no |  | no | — | EU-iOS EU-Play |
| SK | Slovakia | ok | 261 | 98.5 | 98.5 | 100.0 | 98.1 | 94.3 | sk | no/no | 100.0 | no | — | EU-iOS EU-Play |
| BG | Bulgaria | ok | 327 | 98.5 | 98.5 | 100.0 | 93.9 | 89.0 | bg | no/no |  | no | — | EU-iOS EU-Play |
| EE | Estonia | ok | 250 | 98.4 | 98.4 | 100.0 | 99.2 | 95.2 | et | no/no |  | no | — | EU-iOS EU-Play |
| XK | Kosovo | ok | 255 | 98.4 | 98.4 | 100.0 | 96.5 | 92.5 | sq | no/no |  | no | — | EU-iOS |
| BA | Bosnia & Herzegovina | ok | 298 | 98.3 | 98.3 | 100.0 | 96.0 | 91.9 | bs | no/no |  | no | — | EU-iOS EU-Play |
| MK | North Macedonia | ok | 297 | 98.3 | 98.3 | 100.0 | 94.9 | 90.2 | mk | no/no |  | no | — | EU-iOS EU-Play |
| CY | Cyprus | ok | 239 | 98.3 | 98.3 | 100.0 | 92.5 | 88.7 | en | yes/yes | 100.0 | no | — | EU-iOS EU-Play |
| LU | Luxembourg | ok | 225 | 98.2 | 98.2 | 100.0 | 100.0 | 96.9 | fr | yes/yes | 100.0 | no | — | EU-iOS EU-Play |
| FI | Finland | ok | 271 | 98.2 | 98.2 | 100.0 | 99.3 | 95.6 | fi | no/no |  | no | — | EU-iOS EU-Play |
| MT | Malta | ok | 164 | 98.2 | 98.2 | 100.0 | 98.8 | 96.3 | en | yes/yes | 100.0 | no | — | EU-iOS EU-Play |
| ME | Montenegro | ok | 272 | 98.2 | 98.2 | 100.0 | 96.3 | 92.3 | sr | no/no |  | no | — | EU-iOS |
| HR | Croatia | ok | 319 | 98.1 | 98.1 | 100.0 | 95.6 | 91.2 | hr | no/no |  | no | — | EU-iOS EU-Play |
| BY | Belarus | ok | 254 | 98.0 | 98.0 | 100.0 | 98.8 | 94.5 | be | no/no |  | no | — | EU-iOS EU-Play |
| LT | Lithuania | ok | 249 | 98.0 | 98.0 | 100.0 | 98.8 | 95.6 | lt | no/no |  | no | — | EU-iOS EU-Play |
| LV | Latvia | ok | 251 | 98.0 | 98.0 | 100.0 | 98.8 | 94.8 | lv | no/no |  | no | — | EU-iOS EU-Play |
| AL | Albania | ok | 297 | 98.0 | 98.0 | 100.0 | 94.9 | 90.2 | sq | no/no |  | no | — | EU-iOS EU-Play |
| AM | Armenia | ok | 295 | 98.0 | 98.3 | 99.7 | 87.1 | 81.0 | hy | no/no |  | no | — | EU-iOS EU-Play |
| AZ | Azerbaijan | ok | 320 | 97.8 | 98.4 | 99.4 | 86.2 | 80.3 | az | no/no |  | no | — | EU-iOS EU-Play |
| MD | Moldova | ok | 266 | 97.7 | 98.1 | 99.6 | 97.0 | 92.1 | ro | no/no | 100.0 | no | — | EU-iOS EU-Play |
| TR | Türkiye | ok | 388 | 97.7 | 98.2 | 99.5 | 86.1 | 79.1 | tr | no/no | 100.0 | no | — | EU-iOS EU-Play |
| KZ | Kazakhstan | ok | 425 | 95.3 | 97.6 | 97.6 | 76.0 | 67.5 | ru | no/no | 99.8 | no | 79.8 (114) | EU-iOS EU-Play |
| RU | Russia | ok | 692 | 93.2 | 96.4 | 96.4 | 76.0 | 64.2 | ru | no/no | 99.7 | no | 78.7 (127) | EU-iOS EU-Play |
| AU | Australia | ok | 816 | 88.6 | 95.5 | 92.0 | 71.7 | 56.1 | en | yes/yes | 100.0 | yes | 77.9 (747) | AU-iOS AU-Play |
| NZ | New Zealand | weak | 220 | 87.3 | 92.7 | 92.3 | 74.1 | 64.5 | en | yes/yes | 100.0 | yes | 77.6 (58) | AU-iOS AU-Play |
| PG | Papua New Guinea | weak | 791 | 52.3 | 88.1 | 54.2 | 32.9 | 25.8 | en | yes/yes | 100.0 | yes | — | AU-iOS AU-Play |
| LK | Sri Lanka | ok | 375 | 96.8 | 98.1 | 98.7 | 65.1 | 40.3 | si | no/no |  | no | — | IN-iOS |
| MO | Macao | ok | 408 | 96.1 | 96.8 | 99.3 | 60.5 | 41.4 | zh-Hant | no/no | 91.9 | no | — | IN-iOS |
| HK | Hong Kong | ok | 415 | 95.9 | 96.9 | 99.0 | 60.5 | 41.2 | zh-Hant | no/no | 92.0 | no | — | IN-iOS |
| TW | Taiwan | ok | 511 | 95.7 | 96.5 | 99.0 | 57.7 | 41.3 | zh-Hant | no/no | 94.7 | no | — | IN-iOS |
| KG | Kyrgyzstan | ok | 338 | 95.6 | 97.9 | 97.6 | 72.8 | 64.8 | ru | no/no | 99.7 | no | — | IN-iOS |
| TM | Turkmenistan | ok | 348 | 95.4 | 97.1 | 97.7 | 77.9 | 69.0 | tk | no/no |  | no | — | IN-iOS |
| UZ | Uzbekistan | ok | 339 | 95.3 | 97.6 | 97.3 | 72.9 | 64.6 | uz | no/no |  | no | — | IN-iOS |
| AF | Afghanistan | ok | 480 | 94.8 | 98.1 | 96.5 | 63.1 | 47.7 | fa | no/no |  | no | — | IN-iOS |
| PK | Pakistan | ok | 659 | 94.7 | 97.6 | 97.0 | 58.6 | 39.9 | ur | no/no |  | no | — | IN-iOS |
| TJ | Tajikistan | ok | 341 | 94.4 | 97.4 | 97.1 | 67.4 | 58.4 | tg | no/no |  | no | — | IN-iOS |
| KR | South Korea | ok | 306 | 94.1 | 95.8 | 98.4 | 74.2 | 55.9 | ko | no/no |  | no | — | IN-iOS |
| MN | Mongolia | ok | 401 | 94.0 | 97.3 | 96.8 | 75.3 | 63.3 | mn | no/no |  | no | — | IN-iOS |
| NP | Nepal | ok | 833 | 93.5 | 98.1 | 95.3 | 42.1 | 24.4 | ne | no/no |  | no | 80.9 (47) | IN-iOS |
| KH | Cambodia | ok | 602 | 92.4 | 97.0 | 95.2 | 40.0 | 23.4 | km | no/no |  | no | — | IN-iOS |
| BT | Bhutan | ok | 779 | 92.3 | 97.8 | 94.1 | 38.5 | 22.1 | dz | no/no |  | no | — | IN-iOS |
| SG | Singapore | ok | 458 | 91.9 | 96.1 | 94.8 | 38.6 | 25.3 | en | yes/yes | 100.0 | no | — | IN-iOS |
| JP | Japan | ok | 399 | 90.5 | 95.0 | 94.2 | 73.2 | 56.6 | ja | no/no | 100.0 | yes | 80.7 (57) | IN-iOS |
| LA | Laos | ok | 787 | 89.8 | 96.2 | 92.8 | 35.6 | 20.5 | lo | no/no |  | no | — | IN-iOS |
| TH | Thailand | ok | 971 | 89.3 | 95.7 | 92.4 | 31.4 | 18.6 | th | no/no |  | no | 87.5 (16) | IN-iOS |
| VN | Vietnam | ok | 853 | 89.2 | 96.1 | 92.0 | 35.9 | 20.9 | vi | no/no |  | no | — | IN-iOS |
| IN | India | ok | 1267 | 89.0 | 96.8 | 91.0 | 37.3 | 22.3 | en | yes/yes | 100.0 | yes | 79.6 (294) | IN-iOS |
| MM | Myanmar (Burma) | ok | 1138 | 88.7 | 96.3 | 91.2 | 31.6 | 19.3 | my | no/no |  | no | — | IN-iOS |
| MV | Maldives | weak | 41 | 87.8 | 90.2 | 95.1 | 68.3 | 61.0 | dv | no/no |  | no | — | IN-iOS |
| PW | Palau | weak | 73 | 87.7 | 93.2 | 90.4 | 72.6 | 54.8 | en | yes/yes | 100.0 | no | — | IN-iOS |
| BN | Brunei | weak | 499 | 86.4 | 95.0 | 89.2 | 30.9 | 21.8 | ms | no/no |  | no | — | IN-iOS |
| MY | Malaysia | weak | 794 | 83.5 | 94.1 | 86.3 | 29.5 | 19.5 | ms | no/no |  | no | — | IN-iOS |
| NR | Nauru | weak | 42 | 83.3 | 90.5 | 88.1 | 54.8 | 47.6 | en | yes/yes | 100.0 | no | — | IN-iOS |
| TO | Tonga | weak | 65 | 81.5 | 89.2 | 87.7 | 44.6 | 41.5 | en | yes/yes | 100.0 | no | — | IN-iOS |
| VU | Vanuatu | weak | 119 | 74.8 | 86.6 | 79.0 | 52.9 | 47.9 | en | yes/yes | 100.0 | no | — | IN-iOS AU-Play |
| FM | Micronesia | weak | 57 | 71.9 | 91.2 | 75.4 | 49.1 | 38.6 | en | yes/yes | 100.0 | no | — | IN-iOS |
| PH | Philippines | weak | 591 | 64.3 | 90.4 | 67.5 | 32.3 | 24.4 | en | yes/yes | 100.0 | no | — | IN-iOS |
| ID | Indonesia | weak | 1793 | 55.7 | 87.8 | 57.8 | 22.0 | 15.1 | id | no/no |  | no | — | IN-iOS |
| SB | Solomon Islands | weak | 267 | 53.9 | 88.8 | 55.8 | 35.2 | 32.6 | en | yes/yes | 100.0 | no | — | IN-iOS AU-Play |
