# Countries: where each app sells, and where Smart Bird ID (NA) opens

Store: 2026-12-02. Facts only; each with a source. **Owner decision (2026-12-02):** Smart Bird ID (NA) opens with 5.10.0 in
countries where no regional app (EU, AU, IN) sells; overlapping countries wait until after the Bird Platform migration.


## 0. DECIDED (owner, 2026-12-02: "do your recommendations")

- **App Store, Smart Bird ID (NA):** open the **49** countries in §3 on the day 5.10.0 is released (**subject to §7's data-law check: recommended 27 on Dec 8, 6 after a step, 16 wait. The owner decides**). They go live with the new
  worldwide listing. Steps are in `console-steps.md`.
- **Google Play, Smart Bird ID (NA):** open the **19** Central America and Caribbean countries on the day 3.17.0 is released.
- **Google Play, 38 more countries** (South America, Africa, the Middle East): wait for the Android world check
  (`outbox/request-to-android-world-check.md`). If it passes, they open the same way.
- **Rule (owner, 2026-12-02): never open NA where a regional app sells, on either store.** That excludes:
  - all 45 EU and 3 AU App Store storefronts;
  - all 34 storefronts of the India app on iOS (Japan, Korea, Taiwan, Hong Kong, Singapore, Thailand, India…). They stay closed
    to NA on Play too, though Play has no India app;
  - EU's and AU's Play countries (incl. the French overseas departments, New Caledonia, French Polynesia, Samoa).
- **Wait:** the 28 weak-data countries (Brazil, Peru and Kenya first, once BirdCore adds photos), and China mainland.
- **Kosovo and Montenegro:** excluded from NA (EU sells there on iOS). Adding them to EU's Play app is separate and optional.
- **Still open: Bird Platform's "legal check per country".** It is condition 4 of BP's 2026-11-07 conditions. BP should get the
  list before release day; see `console-steps.md` §1.

## 1. Where each app sells today

| App | App Store (storefronts) | Google Play (countries) |
|---|---|---|
| Smart Bird ID (NA) | **16**: US, CA, MX, BZ, CR, SV, GT, HN, NI, PA, JM, BS, BM, AI, KY, TC | **10**: US (+7 territories), CA, MX, SV, GT, HN, NI, CU, DO, HT |
| EU | **45**: AL AM AT AZ BA BE BG BY CH CY CZ DE DK EE ES FI FR GB GR HR HU IE IS IT KZ LT LU LV MD ME MK MT NL NO PL PT RO RS RU SE SI SK TR UA XK | **43**: as iOS minus Kosovo and Montenegro; France counts its overseas departments (GF, GP, MQ, RE) |
| AU | **3**: AU, NZ, PG | **7**: AU, NZ, PG, FJ, SB, VU, WS |
| IN | **34**: AF BN BT FJ FM HK ID IN JP KG KH KR LA LK MM MN MO MV MY NP NR PH PK PW SB SG TH TJ TM TO TW UZ VN VU | no Android app |

No country is sold by two apps in the same store.

Sources:
- App Store: public lookup API sweep of 176 storefronts, 2026-12-02 (`raw/appstore/countries-*.csv`, method in `raw/appstore/na.md`).
  This matches the owner's App Store Connect lists of 2026-11-07, after China mainland was removed from IN
  (`~/Developer/Sobremesa/SmartBirdID/smart_bird_id_cloud/_orchestrator/territories-2026-11.md`).
- Play: the owner's Play Console lists of 2026-11-07 (same file). Play doesn't publish country lists, so the console is the source.
  The public-page probe (`raw/play/countries-*.csv`, 142 countries, Install-button signal) agrees, with small differences:
  - NA: also PR (counted under the US in the console).
  - EU: also New Caledonia and French Polynesia (French territories).
  - AU: 5 seen against 7 in the console (SB and VU not seen).
  - The console wins.

## 2. How "covered well" is measured

The per-country data comes from `raw/coverage-by-country.md`, `.csv` and the script `raw/coverage_by_country.py`. It was read from
iOS origin/main 0b50a514b1 and Android origin/main f55f849cc. Every edition ships the same bird data, so these numbers are the NA
app's.

- **Species:** species with a non-vagrant range in the country (BirdCore range pack 2026.9).
- **Coverage %:** the share that has both a Sound ID label (Perch) and a catalog photo.
- **Photo %:** the share with a catalog photo.
- **Full pages %:** the share that is one of the app's 2,467 full-page birds, with bundled photos and songs.
- **Data groups:**
  - **Strong:** coverage ≥ 93 %, full pages ≥ 60 %, and local lists.
  - **OK:** coverage ≥ 88 %.
  - **Weak:** below that, mostly because of missing photos.
- **Sound ID measured:** top-1 accuracy on test recordings (r738). It is blank where none were tested. For comparison: US 65.2 %
  (1,708 clips), GB 78.9 %.
- **UI language fits:** the country's main language is one of the app's languages.
  - iOS has 19 locales: cs, de, en(+AU/GB/IN), es(+419/US), fr(+CA), it, nb, nl, pl, pt-BR, pt-PT, sv, zh-Hans.
  - Android has en, es, fr.
  - Where it doesn't fit, people get the English app and the English listing.

Limits:
- This measures what data exists, not ID accuracy. Photo ID outside North America has never been measured.
- Range cells that cross a border or a coast push counts up for small and island countries.

How the app behaves in a new country (iOS, verified):
- iOS r738 (merged bb1a321336, 2026-11-09) made the NA app world-ready: seasons by hemisphere, every country's continent, Sound
  ID preferring the range pack away from home, local headers and Bird of the Day.
- Countries with no local lists get a clear "no local lists for this area yet" message.
- Proofs from Lima, Nairobi and Dubai are in `smart_bird_id_ios/_orchestrator/r738-proofs/`.
- The three world switches (`birdcore_field_guide_enabled`, `photo_id_world_enabled`, `sound_id_world_enabled`) are on in production
  per HANDOFF; I did not check the console.

**Android has had no equivalent check.**
- What's there: "birds near you" comes from the range pack by place and month (`range/BirdsNearYou.kt:68`), and Sound ID has a
  country-to-continent mask (`LocationManager.kt:358`).
- What's missing: no one has run the Lima/Nairobi/Dubai check on the Android NA app, and the iOS "no local lists" message has no
  Android counterpart (searched; not found).

## 3. Recommendation in short

| | App Store (NA) | Google Play (NA) |
|---|---|---|
| Countries no regional app sells (on either store) | 78 | 85 |
| **Open with 5.10.0** | **49** (7 strong, 42 OK) | **19** (Central America and the Caribbean: same continent as today, nothing new to check) |
| Open once the Android world check passes | — | 38 (the strong/OK countries of the 49, minus the Caribbean ones already in the 19) |
| Wait (recommended): weak data | 28 | 28 |
| Wait: other reason | 1 (China mainland) | — |

- **App Store, open now (49):** LB GE TN KW VG EG LY MA QA IQ TT BH PY DZ IL JO UY AE MS KN BB GD AG AR SZ BD SR OM MR CL DM DO BW
  VC SA EC BO GM NA CO ZA ZW LC GW GY NE SN ML VE.
  - 18 of these have no UI language and get the English app: Arabic-speaking countries, Israel, Georgia, Bangladesh. The data is
    good there (coverage 92–98 %).
  - Only about 570 species have Arabic bird names (coverage .md §3).
- **Wait for weak data (iOS 28):** PE BF MZ CV BJ YE TD MU MW BR ZM RW KE GH SL LR CI TZ UG AO NG GA CM CG MG CD SC ST.
  - 12–22 % of local species have no photo, and full pages are thin.
  - Borderline:
    - **Brazil:** 1,809 species; 85.5 % have photos; 17 % full pages; iOS has pt-BR.
    - **Peru:** 88.5 % photos.
    - **Kenya:** 86 % photos, but Sound ID measured 100 % on 22 clips.
  - These three are the ones to open first once BirdCore adds photos, or now if you accept a missing photo on about 1 in 7 local
    birds.
- **China mainland:** wait. It needs an ICP filing, and Google/Firebase services are blocked there (territories-2026-11.md;
  suspected, not verified). Play doesn't sell there.
- **Bird Platform condition:** BP listed "legal check per country" as one of its 4 conditions for new-country users
  (HANDOFF 2026-11-07). Whether that check has been done for this list is not recorded.

## 4. App Store: countries no regional app sells (78)

| Code | Country | Data | Species | Coverage % | Photo % | Full pages % | UI language fits? | Sound ID measured top-1 % | Recommendation |
|---|---|---|---|---|---|---|---|---|---|
| LB | Lebanon | ok | 293 | 98.0 | 99.7 | 84.6 | no (ar; English UI) | – | open |
| GE | Georgia | ok | 307 | 97.7 | 99.7 | 88.9 | no (ka; English UI) | – | open |
| TN | Tunisia | ok | 278 | 97.5 | 99.6 | 85.6 | no (ar; English UI) | – | open |
| KW | Kuwait | ok | 265 | 97.4 | 99.2 | 79.6 | no (ar; English UI) | – | open |
| VG | British Virgin Islands | strong | 112 | 97.3 | 100.0 | 92.9 | yes (en) | – | open |
| EG | Egypt | ok | 359 | 97.2 | 99.4 | 74.1 | no (ar; English UI) | – | open |
| LY | Libya | ok | 211 | 97.2 | 99.5 | 78.2 | no (ar; English UI) | – | open |
| MA | Morocco | strong | 356 | 97.2 | 98.6 | 81.5 | no (ar; English UI) | – | open |
| QA | Qatar | ok | 179 | 97.2 | 100.0 | 82.7 | no (ar; English UI) | – | open |
| IQ | Iraq | ok | 348 | 97.1 | 99.1 | 79.0 | no (ar; English UI) | – | open |
| TT | Trinidad & Tobago | ok | 512 | 97.1 | 99.0 | 45.9 | yes (en) | – | open |
| BH | Bahrain | ok | 169 | 97.0 | 100.0 | 82.8 | no (ar; English UI) | – | open |
| PY | Paraguay | ok | 695 | 96.7 | 97.1 | 26.6 | yes (es) | – | open |
| DZ | Algeria | ok | 325 | 96.6 | 98.8 | 81.2 | no (ar; English UI) | – | open |
| IL | Israel | ok | 342 | 96.5 | 98.8 | 76.6 | no (he; English UI) | – | open |
| JO | Jordan | ok | 344 | 96.2 | 98.8 | 76.5 | no (ar; English UI) | – | open |
| UY | Uruguay | ok | 448 | 96.0 | 97.8 | 39.3 | yes (es) | – | open |
| AE | United Arab Emirates | ok | 259 | 95.8 | 99.2 | 76.8 | no (ar; English UI) | – | open |
| MS | Montserrat | strong | 119 | 95.8 | 99.2 | 90.8 | yes (en) | – | open |
| KN | St. Kitts & Nevis | strong | 94 | 95.7 | 98.9 | 89.4 | yes (en) | – | open |
| BB | Barbados | strong | 87 | 95.4 | 100.0 | 90.8 | yes (en) | – | open |
| GD | Grenada | strong | 104 | 95.2 | 98.1 | 80.8 | yes (en) | – | open |
| AG | Antigua & Barbuda | strong | 120 | 95.0 | 98.3 | 90.0 | yes (en) | – | open |
| AR | Argentina | ok | 1000 | 94.5 | 95.7 | 24.1 | yes (es) | – | open |
| SZ | Eswatini | ok | 550 | 94.5 | 97.6 | 43.5 | yes (en) | – | open |
| BD | Bangladesh | ok | 778 | 93.6 | 95.5 | 44.1 | no (bn; English UI) | – | open |
| SR | Suriname | ok | 702 | 93.6 | 95.3 | 29.8 | yes (nl) | – | open |
| OM | Oman | ok | 313 | 93.3 | 97.4 | 70.0 | no (ar; English UI) | – | open |
| MR | Mauritania | ok | 497 | 92.8 | 96.0 | 54.9 | no (ar; English UI) | – | open |
| CL | Chile | ok | 445 | 92.6 | 96.2 | 32.8 | yes (es) | – | open |
| DM | Dominica | ok | 121 | 92.6 | 95.0 | 81.8 | yes (en) | – | open |
| DO | Dominican Republic | ok | 217 | 92.6 | 94.5 | 76.5 | yes (es) | – | open |
| BW | Botswana | ok | 599 | 92.5 | 95.5 | 41.4 | yes (en) | – | open |
| VC | St. Vincent & Grenadines | ok | 104 | 92.3 | 94.2 | 73.1 | yes (en) | – | open |
| SA | Saudi Arabia | ok | 410 | 91.7 | 94.9 | 66.3 | no (ar; English UI) | – | open |
| EC | Ecuador | ok | 1640 | 91.3 | 93.0 | 20.5 | yes (es) | 68.5 | open |
| BO | Bolivia | ok | 1483 | 90.9 | 91.7 | 17.5 | yes (es) | – | open |
| GM | Gambia | ok | 523 | 90.4 | 94.5 | 46.3 | yes (en) | – | open |
| NA | Namibia | ok | 649 | 90.3 | 94.6 | 42.4 | yes (en) | – | open |
| CO | Colombia | ok | 1934 | 90.1 | 91.6 | 19.9 | yes (es) | 67.4 | open |
| ZA | South Africa | ok | 771 | 90.1 | 94.8 | 39.0 | yes (en) | 95.8 | open |
| ZW | Zimbabwe | ok | 657 | 90.0 | 93.3 | 38.5 | yes (en) | – | open |
| LC | St. Lucia | ok | 114 | 89.5 | 91.2 | 71.1 | yes (en) | – | open |
| GW | Guinea-Bissau | ok | 511 | 89.4 | 93.7 | 46.4 | yes (pt) | – | open |
| GY | Guyana | ok | 849 | 89.3 | 90.8 | 27.3 | yes (en) | – | open |
| NE | Niger | ok | 514 | 89.3 | 92.8 | 44.6 | yes (fr) | – | open |
| SN | Senegal | ok | 601 | 89.0 | 93.0 | 45.3 | yes (fr) | – | open |
| ML | Mali | ok | 556 | 88.8 | 92.6 | 42.6 | yes (fr) | – | open |
| VE | Venezuela | ok | 1430 | 88.0 | 89.3 | 23.8 | yes (es) | – | open |
| PE | Peru | weak | 1914 | 87.3 | 88.5 | 17.0 | yes (es) | 67.3 | WAIT (recommended): weak data, 12% of local species have no photo |
| BF | Burkina Faso | weak | 549 | 86.9 | 91.1 | 41.3 | yes (fr) | – | WAIT (recommended): weak data, 9% of local species have no photo |
| MZ | Mozambique | weak | 760 | 86.8 | 90.4 | 37.8 | yes (pt) | – | WAIT (recommended): weak data, 10% of local species have no photo |
| CV | Cape Verde | weak | 59 | 86.4 | 91.5 | 71.2 | yes (pt) | – | WAIT (recommended): weak data, 8% of local species have no photo |
| BJ | Benin | weak | 653 | 86.2 | 90.8 | 35.1 | yes (fr) | – | WAIT (recommended): weak data, 9% of local species have no photo |
| YE | Yemen | weak | 349 | 86.2 | 90.3 | 60.2 | no (ar; English UI) | – | WAIT (recommended): weak data, 10% of local species have no photo |
| CN | China mainland | weak | 1382 | 86.1 | 88.6 | 41.0 | yes (zh-Hans) | 79.2 | WAIT: China mainland: needs an ICP filing; Google/Firebase services are blocked there (territories-2026-11.md) |
| TD | Chad | weak | 611 | 85.8 | 89.0 | 38.8 | yes (fr) | – | WAIT (recommended): weak data, 11% of local species have no photo |
| MU | Mauritius | weak | 60 | 85.0 | 86.7 | 58.3 | yes (fr) | – | WAIT (recommended): weak data, 13% of local species have no photo |
| MW | Malawi | weak | 674 | 84.6 | 88.0 | 34.3 | yes (en) | – | WAIT (recommended): weak data, 12% of local species have no photo |
| BR | Brazil | weak | 1809 | 84.1 | 85.5 | 17.4 | yes (pt) | 68.8 | WAIT (recommended): weak data, 14% of local species have no photo |
| ZM | Zambia | weak | 784 | 83.8 | 87.1 | 32.5 | yes (en) | – | WAIT (recommended): weak data, 13% of local species have no photo |
| RW | Rwanda | weak | 821 | 83.7 | 87.2 | 26.2 | yes (fr) | – | WAIT (recommended): weak data, 13% of local species have no photo |
| KE | Kenya | weak | 1131 | 83.0 | 86.2 | 27.7 | yes (en) | 100.0 | WAIT (recommended): weak data, 14% of local species have no photo |
| GH | Ghana | weak | 708 | 82.6 | 86.7 | 32.6 | yes (en) | – | WAIT (recommended): weak data, 13% of local species have no photo |
| SL | Sierra Leone | weak | 632 | 82.6 | 86.2 | 31.6 | yes (en) | – | WAIT (recommended): weak data, 14% of local species have no photo |
| LR | Liberia | weak | 586 | 82.3 | 86.2 | 30.5 | yes (en) | – | WAIT (recommended): weak data, 14% of local species have no photo |
| CI | Côte d’Ivoire | weak | 703 | 81.8 | 85.8 | 31.6 | yes (fr) | – | WAIT (recommended): weak data, 14% of local species have no photo |
| TZ | Tanzania | weak | 1155 | 81.0 | 83.9 | 26.3 | yes (en) | – | WAIT (recommended): weak data, 16% of local species have no photo |
| UG | Uganda | weak | 1094 | 80.3 | 83.6 | 23.9 | yes (en) | – | WAIT (recommended): weak data, 16% of local species have no photo |
| AO | Angola | weak | 981 | 79.0 | 82.3 | 27.8 | yes (pt) | – | WAIT (recommended): weak data, 18% of local species have no photo |
| NG | Nigeria | weak | 924 | 78.0 | 81.5 | 28.9 | yes (en) | 91.7 | WAIT (recommended): weak data, 18% of local species have no photo |
| GA | Gabon | weak | 614 | 76.9 | 80.1 | 25.6 | yes (fr) | – | WAIT (recommended): weak data, 20% of local species have no photo |
| CM | Cameroon | weak | 938 | 76.2 | 79.1 | 27.9 | yes (fr) | – | WAIT (recommended): weak data, 21% of local species have no photo |
| CG | Congo - Brazzaville | weak | 702 | 75.9 | 79.1 | 25.8 | yes (fr) | – | WAIT (recommended): weak data, 21% of local species have no photo |
| MG | Madagascar | weak | 247 | 75.3 | 79.8 | 31.2 | yes (fr) | – | WAIT (recommended): weak data, 20% of local species have no photo |
| CD | Congo - Kinshasa | weak | 1194 | 75.2 | 78.2 | 24.1 | yes (fr) | – | WAIT (recommended): weak data, 22% of local species have no photo |
| SC | Seychelles | weak | 55 | 74.5 | 80.0 | 50.9 | yes (fr) | – | WAIT (recommended): weak data, 20% of local species have no photo |
| ST | São Tomé & Príncipe | weak | 84 | 66.7 | 70.2 | 41.7 | yes (pt) | – | WAIT (recommended): weak data, 30% of local species have no photo |

## 5. Google Play: countries no regional app sells (85)

Today's Play lists come from the owner's console (2026-11-07). Countries without a Play store (China mainland) are left out. Every country
a regional app sells in on either store is excluded:
- the IN app's 34 iOS storefronts;
- Kosovo and Montenegro (EU on iOS);
- the French overseas departments, New Caledonia and French Polynesia (EU on Play).

| Code | Country | Data | Species | Coverage % | Photo % | Full pages % | UI language fits? | Sound ID measured top-1 % | Recommendation |
|---|---|---|---|---|---|---|---|---|---|
| TC | Turks & Caicos Islands | strong | 111 | 98.2 | 100.0 | 97.3 | yes (en) | – | open (Wave 1: North/Central America & Caribbean) |
| BZ | Belize | strong | 555 | 98.2 | 99.3 | 66.7 | yes (en) | – | open (Wave 1: North/Central America & Caribbean) |
| LB | Lebanon | ok | 293 | 98.0 | 99.7 | 84.6 | no (ar; English UI) | – | open after the Android world check (not yet done on Android) |
| CR | Costa Rica | ok | 813 | 97.8 | 99.5 | 47.1 | yes (es) | – | open (Wave 1: North/Central America & Caribbean) |
| GE | Georgia | ok | 307 | 97.7 | 99.7 | 88.9 | no (ka; English UI) | – | open after the Android world check (not yet done on Android) |
| AI | Anguilla | strong | 79 | 97.5 | 100.0 | 96.2 | yes (en) | – | open (Wave 1: North/Central America & Caribbean) |
| TN | Tunisia | ok | 278 | 97.5 | 99.6 | 85.6 | no (ar; English UI) | – | open after the Android world check (not yet done on Android) |
| KW | Kuwait | ok | 265 | 97.4 | 99.2 | 79.6 | no (ar; English UI) | – | open after the Android world check (not yet done on Android) |
| VG | British Virgin Islands | strong | 112 | 97.3 | 100.0 | 92.9 | yes (en) | – | open (Wave 1: North/Central America & Caribbean) |
| LY | Libya | ok | 211 | 97.2 | 99.5 | 78.2 | no (ar; English UI) | – | open after the Android world check (not yet done on Android) |
| MA | Morocco | strong | 356 | 97.2 | 98.6 | 81.5 | no (ar; English UI) | – | open after the Android world check (not yet done on Android) |
| QA | Qatar | ok | 179 | 97.2 | 100.0 | 82.7 | no (ar; English UI) | – | open after the Android world check (not yet done on Android) |
| EG | Egypt | ok | 359 | 97.2 | 99.4 | 74.1 | no (ar; English UI) | – | open after the Android world check (not yet done on Android) |
| IQ | Iraq | ok | 348 | 97.1 | 99.1 | 79.0 | no (ar; English UI) | – | open after the Android world check (not yet done on Android) |
| JM | Jamaica | strong | 208 | 97.1 | 99.5 | 77.4 | yes (en) | – | open (Wave 1: North/Central America & Caribbean) |
| TT | Trinidad & Tobago | ok | 512 | 97.1 | 99.0 | 45.9 | yes (en) | – | open (Wave 1: North/Central America & Caribbean) |
| KY | Cayman Islands | strong | 138 | 97.1 | 100.0 | 93.5 | yes (en) | – | open (Wave 1: North/Central America & Caribbean) |
| BH | Bahrain | ok | 169 | 97.0 | 100.0 | 82.8 | no (ar; English UI) | – | open after the Android world check (not yet done on Android) |
| BM | Bermuda | ok | 65 | 96.9 | 98.5 | 92.3 | yes (en) | – | open (Wave 1: North/Central America & Caribbean) |
| BS | Bahamas | strong | 239 | 96.7 | 98.3 | 93.3 | yes (en) | – | open (Wave 1: North/Central America & Caribbean) |
| PY | Paraguay | ok | 695 | 96.7 | 97.1 | 26.6 | yes (es) | – | open after the Android world check (not yet done on Android) |
| DZ | Algeria | ok | 325 | 96.6 | 98.8 | 81.2 | no (ar; English UI) | – | open after the Android world check (not yet done on Android) |
| IL | Israel | ok | 342 | 96.5 | 98.8 | 76.6 | no (he; English UI) | – | open after the Android world check (not yet done on Android) |
| JO | Jordan | ok | 344 | 96.2 | 98.8 | 76.5 | no (ar; English UI) | – | open after the Android world check (not yet done on Android) |
| UY | Uruguay | ok | 448 | 96.0 | 97.8 | 39.3 | yes (es) | – | open after the Android world check (not yet done on Android) |
| AE | United Arab Emirates | ok | 259 | 95.8 | 99.2 | 76.8 | no (ar; English UI) | – | open after the Android world check (not yet done on Android) |
| MS | Montserrat | strong | 119 | 95.8 | 99.2 | 90.8 | yes (en) | – | open (Wave 1: North/Central America & Caribbean) |
| KN | St. Kitts & Nevis | strong | 94 | 95.7 | 98.9 | 89.4 | yes (en) | – | open (Wave 1: North/Central America & Caribbean) |
| BB | Barbados | strong | 87 | 95.4 | 100.0 | 90.8 | yes (en) | – | open (Wave 1: North/Central America & Caribbean) |
| GD | Grenada | strong | 104 | 95.2 | 98.1 | 80.8 | yes (en) | – | open (Wave 1: North/Central America & Caribbean) |
| AG | Antigua & Barbuda | strong | 120 | 95.0 | 98.3 | 90.0 | yes (en) | – | open (Wave 1: North/Central America & Caribbean) |
| PA | Panama | ok | 907 | 94.8 | 96.6 | 41.0 | yes (es) | – | open (Wave 1: North/Central America & Caribbean) |
| SZ | Eswatini | ok | 550 | 94.5 | 97.6 | 43.5 | yes (en) | – | open after the Android world check (not yet done on Android) |
| AR | Argentina | ok | 1000 | 94.5 | 95.7 | 24.1 | yes (es) | – | open after the Android world check (not yet done on Android) |
| SR | Suriname | ok | 702 | 93.6 | 95.3 | 29.8 | no (nl; English UI) | – | open after the Android world check (not yet done on Android) |
| BD | Bangladesh | ok | 778 | 93.6 | 95.5 | 44.1 | no (bn; English UI) | – | open after the Android world check (not yet done on Android) |
| OM | Oman | ok | 313 | 93.3 | 97.4 | 70.0 | no (ar; English UI) | – | open after the Android world check (not yet done on Android) |
| MR | Mauritania | ok | 497 | 92.8 | 96.0 | 54.9 | no (ar; English UI) | – | open after the Android world check (not yet done on Android) |
| CL | Chile | ok | 445 | 92.6 | 96.2 | 32.8 | yes (es) | – | open after the Android world check (not yet done on Android) |
| DM | Dominica | ok | 121 | 92.6 | 95.0 | 81.8 | yes (en) | – | open (Wave 1: North/Central America & Caribbean) |
| BW | Botswana | ok | 599 | 92.5 | 95.5 | 41.4 | yes (en) | – | open after the Android world check (not yet done on Android) |
| VC | St. Vincent & Grenadines | ok | 104 | 92.3 | 94.2 | 73.1 | yes (en) | – | open (Wave 1: North/Central America & Caribbean) |
| SA | Saudi Arabia | ok | 410 | 91.7 | 94.9 | 66.3 | no (ar; English UI) | – | open after the Android world check (not yet done on Android) |
| EC | Ecuador | ok | 1640 | 91.3 | 93.0 | 20.5 | yes (es) | 68.5 | open after the Android world check (not yet done on Android) |
| BO | Bolivia | ok | 1483 | 90.9 | 91.7 | 17.5 | yes (es) | – | open after the Android world check (not yet done on Android) |
| GM | Gambia | ok | 523 | 90.4 | 94.5 | 46.3 | yes (en) | – | open after the Android world check (not yet done on Android) |
| NA | Namibia | ok | 649 | 90.3 | 94.6 | 42.4 | yes (en) | – | open after the Android world check (not yet done on Android) |
| ZA | South Africa | ok | 771 | 90.1 | 94.8 | 39.0 | yes (en) | 95.8 | open after the Android world check (not yet done on Android) |
| CO | Colombia | ok | 1934 | 90.1 | 91.6 | 19.9 | yes (es) | 67.4 | open after the Android world check (not yet done on Android) |
| ZW | Zimbabwe | ok | 657 | 90.0 | 93.3 | 38.5 | yes (en) | – | open after the Android world check (not yet done on Android) |
| LC | St. Lucia | ok | 114 | 89.5 | 91.2 | 71.1 | yes (en) | – | open (Wave 1: North/Central America & Caribbean) |
| GW | Guinea-Bissau | ok | 511 | 89.4 | 93.7 | 46.4 | no (pt; English UI) | – | open after the Android world check (not yet done on Android) |
| NE | Niger | ok | 514 | 89.3 | 92.8 | 44.6 | yes (fr) | – | open after the Android world check (not yet done on Android) |
| GY | Guyana | ok | 849 | 89.3 | 90.8 | 27.3 | yes (en) | – | open after the Android world check (not yet done on Android) |
| SN | Senegal | ok | 601 | 89.0 | 93.0 | 45.3 | yes (fr) | – | open after the Android world check (not yet done on Android) |
| ML | Mali | ok | 556 | 88.8 | 92.6 | 42.6 | yes (fr) | – | open after the Android world check (not yet done on Android) |
| VE | Venezuela | ok | 1430 | 88.0 | 89.3 | 23.8 | yes (es) | – | open after the Android world check (not yet done on Android) |
| PE | Peru | weak | 1914 | 87.3 | 88.5 | 17.0 | yes (es) | 67.3 | WAIT (recommended): weak data, 12% of local species have no photo |
| BF | Burkina Faso | weak | 549 | 86.9 | 91.1 | 41.3 | yes (fr) | – | WAIT (recommended): weak data, 9% of local species have no photo |
| MZ | Mozambique | weak | 760 | 86.8 | 90.4 | 37.8 | no (pt; English UI) | – | WAIT (recommended): weak data, 10% of local species have no photo |
| CV | Cape Verde | weak | 59 | 86.4 | 91.5 | 71.2 | no (pt; English UI) | – | WAIT (recommended): weak data, 8% of local species have no photo |
| BJ | Benin | weak | 653 | 86.2 | 90.8 | 35.1 | yes (fr) | – | WAIT (recommended): weak data, 9% of local species have no photo |
| YE | Yemen | weak | 349 | 86.2 | 90.3 | 60.2 | no (ar; English UI) | – | WAIT (recommended): weak data, 10% of local species have no photo |
| TD | Chad | weak | 611 | 85.8 | 89.0 | 38.8 | yes (fr) | – | WAIT (recommended): weak data, 11% of local species have no photo |
| MU | Mauritius | weak | 60 | 85.0 | 86.7 | 58.3 | yes (fr) | – | WAIT (recommended): weak data, 13% of local species have no photo |
| MW | Malawi | weak | 674 | 84.6 | 88.0 | 34.3 | yes (en) | – | WAIT (recommended): weak data, 12% of local species have no photo |
| BR | Brazil | weak | 1809 | 84.1 | 85.5 | 17.4 | no (pt; English UI) | 68.8 | WAIT (recommended): weak data, 14% of local species have no photo |
| ZM | Zambia | weak | 784 | 83.8 | 87.1 | 32.5 | yes (en) | – | WAIT (recommended): weak data, 13% of local species have no photo |
| RW | Rwanda | weak | 821 | 83.7 | 87.2 | 26.2 | yes (fr) | – | WAIT (recommended): weak data, 13% of local species have no photo |
| KE | Kenya | weak | 1131 | 83.0 | 86.2 | 27.7 | yes (en) | 100.0 | WAIT (recommended): weak data, 14% of local species have no photo |
| SL | Sierra Leone | weak | 632 | 82.6 | 86.2 | 31.6 | yes (en) | – | WAIT (recommended): weak data, 14% of local species have no photo |
| GH | Ghana | weak | 708 | 82.6 | 86.7 | 32.6 | yes (en) | – | WAIT (recommended): weak data, 13% of local species have no photo |
| LR | Liberia | weak | 586 | 82.3 | 86.2 | 30.5 | yes (en) | – | WAIT (recommended): weak data, 14% of local species have no photo |
| CI | Côte d’Ivoire | weak | 703 | 81.8 | 85.8 | 31.6 | yes (fr) | – | WAIT (recommended): weak data, 14% of local species have no photo |
| TZ | Tanzania | weak | 1155 | 81.0 | 83.9 | 26.3 | yes (en) | – | WAIT (recommended): weak data, 16% of local species have no photo |
| UG | Uganda | weak | 1094 | 80.3 | 83.6 | 23.9 | yes (en) | – | WAIT (recommended): weak data, 16% of local species have no photo |
| AO | Angola | weak | 981 | 79.0 | 82.3 | 27.8 | no (pt; English UI) | – | WAIT (recommended): weak data, 18% of local species have no photo |
| NG | Nigeria | weak | 924 | 78.0 | 81.5 | 28.9 | yes (en) | 91.7 | WAIT (recommended): weak data, 18% of local species have no photo |
| GA | Gabon | weak | 614 | 76.9 | 80.1 | 25.6 | yes (fr) | – | WAIT (recommended): weak data, 20% of local species have no photo |
| CM | Cameroon | weak | 938 | 76.2 | 79.1 | 27.9 | yes (fr) | – | WAIT (recommended): weak data, 21% of local species have no photo |
| CG | Congo - Brazzaville | weak | 702 | 75.9 | 79.1 | 25.8 | yes (fr) | – | WAIT (recommended): weak data, 21% of local species have no photo |
| MG | Madagascar | weak | 247 | 75.3 | 79.8 | 31.2 | yes (fr) | – | WAIT (recommended): weak data, 20% of local species have no photo |
| CD | Congo - Kinshasa | weak | 1194 | 75.2 | 78.2 | 24.1 | yes (fr) | – | WAIT (recommended): weak data, 22% of local species have no photo |
| SC | Seychelles | weak | 55 | 74.5 | 80.0 | 50.9 | yes (fr) | – | WAIT (recommended): weak data, 20% of local species have no photo |
| ST | São Tomé & Príncipe | weak | 84 | 66.7 | 70.2 | 41.7 | no (pt; English UI) | – | WAIT (recommended): weak data, 30% of local species have no photo |

Notes:
- **Play NA today lacks nine countries that NA sells in on iOS:** BZ CR PA JM BS BM AI KY TC. Adding them brings Play in line with
  iOS. They are part of the 19.
- **Asia stays closed to NA on Play** (India, Japan, Korea, Taiwan and the rest of the India app's iOS storefronts), though Play
  has no India app (owner, 2026-12-02).

## 6. Can an old build reach a first-time user in a new country? (Apple)

**Apple's documentation: no.** The "last compatible version" is for **existing customers only**.
- App Store Connect Help, *App pricing and availability* reference:
  - Quote: "Last Compatible Version Settings: The versions of an app that are available for existing customers to download from
    iCloud."
  - Source: https://developer.apple.com/help/app-store-connect/reference/pricing-and-availability/app-pricing-and-availability/
    (read 2026-12-02).
- So someone whose **first** download of Smart Bird ID happens in a newly opened storefront is not an existing customer. They get
  the current version (5.10.0), or nothing if their device is below iOS 17.6.

**The documented controls:**
- App Store Connect Help, *Make a version unavailable for download*
  (https://developer.apple.com/help/app-store-connect/manage-your-apps-availability/make-a-version-unavailable-for-download/):
  Pricing and Availability → Last-Compatible Version Settings → deselect versions → Save.
- Apple frames this for "legal or usability issues".
- Only versions submitted to the App Store appear in the list.

**What Apple does not document:** whether "existing customer" is tied to the storefront.
- Community and forum reports describe the edge case only as account-based: download on a newer device first, then an old device
  on the same Apple Account can take the last compatible version.
  - https://discussions.apple.com/thread/255140107
  - https://developer.apple.com/forums/thread/747138
- In that case, an iPhone on iOS 16 would get the last build that ran on iOS 16. The minimum went from 16.0 to 17.6 in
  `2edcdce81f` (2025-10-13), so that's a pre-5.1.3, 4.x-era build. It talks to NA's regional backend.
- This needs a deliberate two-device step, so it isn't a first download. It's rare.

**Recommendation: no change now.**
- Deselecting the iOS 16 builds would also stop today's NA customers on iOS 16 from reinstalling.
- When NA's regional backend is retired after the Bird Platform move, those builds no longer work. That is a usability issue in
  Apple's sense. Deselect them then, in all four apps.
- Tell BP about the edge case (console-steps.md §2).

## 7. Data-protection check of the new countries (requested by the orchestrator, 2026-12-02)

**This is a fact summary, not legal advice.** Every country has its law, rules and sources (several per row) in `raw/legal/`:
`mena.md`, `africa.md`, `southamerica.md`, `caribbean.md`. The tables below show one key source each.

What was checked, for an app like ours:
- data that must stay in the country;
- rules on sending data abroad;
- registration or a licence with a regulator;
- a local representative or data protection officer;
- whether the law reaches a foreign app with no local presence.

Whether a store-distributed app counts as "using means in the country" (Morocco, Algeria, Bahrain, Senegal, South Africa,
Eswatini) is **not settled by any source**. Counsel should decide it.

**No country on the list requires data to be stored locally.** Saudi Arabia has a draft that would.

**Owner fact (2026-12-02): Yellow Cardinal Inc. is established in Canada.** Canada is EU-adequate, so Georgia needs no local representative: open.

### App Store: 49 countries → open 27 on Dec 8, 6 after a step, wait on 16

**A. Open on Dec 8 (27): no filing, no representative.** At most, the privacy policy must mention location data and storage in the
US.

| Code | Country | Why | Source |
|---|---|---|---|
| LB | Lebanon | No filing: consent at sign-up fits the declaration exception | [source](https://www.dataguidance.com/jurisdiction/lebanon) |
| KW | Kuwait | Rules target licensed telecoms; disclose transfers | [source](https://chambers.com/practice-guides/guides/data-protection-privacy-2026/kuwait/law-and-practice) |
| LY | Libya | No regulator, no filing | [source](https://lawsociety.ly/en/legislation/law-no-6-of-2022-concerning-electronic-transactions/?print=1) |
| QA | Qatar | No filing | [source](https://chambers.com/practice-guides/guides/data-protection-privacy-2026/qatar/law-and-practice) |
| IQ | Iraq | No data protection law | [source](https://www.dataguidance.com/notes/iraq-data-protection-overview) |
| AE | UAE | PDPL applies but no filing until Executive Regulations | [source](https://www.morganlewis.com/pubs/2026/06/uae-establishes-federal-authority-for-artificial-intelligence-and-data) |
| IL | Israel | No filing at our size; privacy notice must cover location and US storage | [source](https://www.loc.gov/item/global-legal-monitor/2025-11-17/israel-amendment-to-privacy-protection-law-goes-into-effect/) |
| GE | Georgia | Open: Yellow Cardinal Inc. is established in Canada (owner, 2026-12-02), which is EU-adequate, so no Georgian rep is needed | [source](https://matsne.gov.ge/en/document/view/5827307) |
| PY | Paraguay | New law starts ~Nov 2027 | [source](https://www.bacn.gov.py/leyes-paraguayas/12924/ley-n-7593-proteccion-de-datos-personales) |
| CL | Chile | Law 21.719 postponed to 15 Oct 2027 | [source](https://www.carey.cl/se-publica-ley-que-posterga-la-entrada-en-vigencia-de-la-ley-de-proteccion-de-datos-personales-al-15-de-octubre-de-2027-y-amplia-el-consejo-directivo-de-la-agencia) |
| SR | Suriname | No law | [source](https://www.dataguidance.com/jurisdiction/suriname) |
| BO | Bolivia | No comprehensive law | [source](https://www.dlapiperdataprotection.com/?c=BO&c2=GB&t=law) |
| GY | Guyana | 2023 Act never brought into force | [source](https://demerarawaves.com/2026/03/31/digital-identity-card-law-now-active-but-data-protection-act-still-not-operational/) |
| VE | Venezuela | No data law; US/Canadian sanctions target listed people, not users; Apple/Google handle sales | [source](https://www.dlapiperdataprotection.com/index.html?t=law&c=VE) |
| NA | Namibia | No law yet (bill pending) | [source](https://newsaf.cgtn.com/news/2026-01-27/Namibia-moves-to-fast-track-cybercrime-laws-amid-digital-expansion-1Kh6jgZapuo/p.html) |
| GW | Guinea-Bissau | No law found | [source](https://law.ungovr.org/ai/gw) |
| GM | Gambia | 2025 law, no start date; no filing; document the US-hosting assessment | [source](https://assembly.gm/bills/364) |
| VG | British Virgin Islands | Law applies only to local entities/equipment | [source](https://www.conyers.com/wp-content/uploads/2021/09/2021-09-BVI-Alert-Data-Protection.pdf) |
| TT | Trinidad & Tobago | Private-sector part not in force | [source](https://iapp.org/news/b/trinidad-and-tobago-minister-work-on-data-laws-ongoing-with-urgency) |
| MS | Montserrat | No law | [source](https://www.DataGuidance.com/jurisdiction/montserrat) |
| KN | St Kitts & Nevis | 2018 Act not in force | [source](https://hunton.com/privacy-and-information-security-law/st-kitts-nevis-pass-data-protection-bill-2018) |
| BB | Barbados | Applies, no filing yet; watch registration/representative sections | [source](https://barbadosdigital.com/article/data-protection) |
| GD | Grenada | 2023 Act not in force | [source](https://www.gazettes.gov.gd/publications/2023/act-no-1-of-2023-data-protection-2023) |
| AG | Antigua & Barbuda | No filing found | [source](https://www.dataguidance.com/taxonomy/term/82) |
| DM | Dominica | No law | [source](https://www.DataGuidance.com/jurisdiction/dominica) |
| VC | St Vincent & Grenadines | Public sector only | [source](https://uwi.edu/data-protection/pg-external_svg.php) |
| LC | St Lucia | Partly in force, no regulator found | [source](https://www.attorneygeneralchambers.com/laws-of-saint-lucia/data-protection-act/act) |

**B. Open once a step is done (6).** These need an in-app consent to the US transfer, a named data protection officer, or an online
filing. The in-app consent is an app change, so these open with the release after it. The other steps are the owner's.

| Code | Country | Requirement | Step | Source |
|---|---|---|---|---|
| DO | Dominican Republic | Express consent to the US transfer (Spanish) at sign-up | in-app consent | [source](https://www.ecija.com/en/news-and-insights/el-proyecto-de-ley-de-proteccion-de-datos-por-que-las-empresas-no-deberian-esperar-su-aprobacion-para-prepararse/) |
| CO | Colombia | Colombia-format privacy policy + prior express consent | privacy policy + in-app consent | [source](https://www.dlapiperdataprotection.com/index.html?t=law&c=CO) |
| AR | Argentina | AAIP model clauses with the cloud provider, or express consent | contract or in-app consent | [source](https://www.argentina.gob.ar/aaip/datospersonales/transferencias-internacionales) |
| UY | Uruguay | Online database registration with URCDP; transfer basis via Google DPF | online filing | [source](https://www.impo.com.uy/bases/decretos/64-2020) |
| OM | Oman | Explicit transfer consent + a named DPO | in-app consent + DPO | [source](https://cms.law/en/omn/legal-updates/oman-personal-data-protection-law-entering-the-enforcement-phase) |
| JO | Jordan | Explicit transfer consent + a named DPO (external allowed) | in-app consent + DPO | [source](https://www.modee.gov.jo/ebv4.0/root_storage/en/eb_list_page/dpo_standards.pdf) |

**C. Wait (16).** These need a local representative, a licence, a regulator's authorisation before data leaves the country, or are
unknown. They can't be ready by Dec 8.

| Code | Country | Why | Source |
|---|---|---|---|
| TN | Tunisia | Regulator authorisation for any transfer abroad; criminal sanctions; law being replaced | [source](https://globallawexperts.com/news/tunisia-moves-replace-its-twentyyearold-data) |
| EG | Egypt | Licence, transfer permit, DPO and local representative; fully enforced since 2026-10-31 | [source](https://www.bakermckenzie.com/en/insight/publications/2026/10/egypt-personal-data-protection-law-update) |
| MA | Morocco | CNDP declaration + transfer authorisation (~2 months) + Moroccan representative; cannot be ready by Dec 8 | [source](https://upsilon-consulting.com/en/law-09-08-foreign-companies-morocco/) |
| BH | Bahrain | Possible local representative + notification; counsel must decide the "means" test | [source](https://www.lloc.gov.bh/FullEn/K3018.docx) |
| DZ | Algeria | Declaration, transfer authorisation, DPO, local representative (law amended 2025) | [source](https://digitalpolicyalert.org/change/15708-law-law-no-25-11-amending-data-protection-law-no-18-07) |
| MR | Mauritania | Active authority, rules not found: unknown risk | [source](https://www.mofo.com/privacy-library/mauritania) |
| SA | Saudi Arabia | Overseas registration needs an authorised representative; draft amendment would require local storage | [source](https://www.clydeco.com/en/insights/2026/10/sdaia-opens-controller-registration-for-overseas-o) |
| EC | Ecuador | Resident "apoderado especial" registered with the regulator; transfers recorded | [source](https://www.gob.ec/regulaciones/ley-organica-proteccion-datos-personales-0) |
| ZW | Zimbabwe | POTRAZ licence + certified DPO before processing; unlicensed processing is a crime | [source](https://techzim.co.zw/wp-content/uploads/2024/11/S.I.-155-of-2024.-Cyber-and-Data-Protection-13sept2024.pdf) |
| SN | Senegal | Declaration receipt before processing; transfer authorisation; possible local rep | [source](https://www.wipo.int/wipolex/edocs/lexdocs/laws/fr/sn/sn009fr.pdf) |
| ML | Mali | Declaration; US transfer needs a regulator decision | [source](https://clinregs.niaid.nih.gov/sites/default/files/documents/mali/Mali-DPL_GoogleTranslation.pdf) |
| NE | Niger | Declaration, transfer authorisation, local representative | [source](https://legacy.dataguidance.com/jurisdiction/niger) |
| SZ | Eswatini | Registration with the regulator (foreign controllers included); small fee. Could become "after a step" once filed | [source](https://itlawco.com/focus-areas/data-protection-and-privacy/data-protection-act-5-of-2022-eswatini/) |
| BW | Botswana | A representative based in Botswana, in writing | [source](https://werksmans.com/further-into-africabotswana-enacts-a-new-data-protection-act-does-this-spell-a-new-dawn/) |
| ZA | South Africa | Information Officer registration with a person based in South Africa | [source](https://inforegulator.org.za/wp-content/uploads/2025/07/Guidance_Note_on_Information_Officers_.pdf) |
| BD | Bangladesh | Users under 18 need parental consent: the app has no age gate today | [source](https://bdadvocacy.com/guides/personal-data-protection-act-2026-compliance-bangladesh/) |

### Google Play: the 19 countries → open all 19

10 of the 19 are also in the App Store list (VG TT MS KN BB GD AG DM VC LC): all group A. The other 9 already have the iOS app, so
Android adds no new obligation.

| Code | Country | Finding | Source |
|---|---|---|---|
| BZ | Belize | Act passed 2021, not in force: open | [source](https://www.nationalassembly.gov.bz/wp-content/uploads/2021/12/Act-No-45-of-2021-Data-Protection-Act.pdf) |
| CR | Costa Rica | No PRODHAB registration (we don't sell data): open | [source](https://www.micitt.go.cr/sites/default/files/marco_juridico_legal/08.%20Ley%20n.%C2%B0%208968%20Ley%20de%20Protecci%C3%B3n%20de%20la%20Persona%20frente%20al%20tratamiento%20de%20sus%20datos%20personales..pdf) |
| PA | Panama | Applies, no filing; Spanish notice + consent: open | [source](https://www.antai.gob.pa/wp-content/uploads/2024/01/GUIA-SECTOR-PRIVADO-1.pdf) |
| JM | Jamaica | **Existing gap (iOS already sells here):** law requires a Jamaican representative and registration with the Information Commissioner (portal paused). Android adds nothing new. Open, and fix the gap | [source](https://japarliament.gov.jm/attachments/article/339/The%20Data%20Protection%20Act) |
| BS | Bahamas | 2025 Act not in force yet: open, watch | [source](https://gpg-pdf.chambers.com/Doing-Business-In-2026/90/) |
| BM | Bermuda | Open | [source](https://www.walkersglobal.com/en/Insights/2025/01/Guide-to-Bermuda-Privacy-Law) |
| AI | Anguilla | No law: open | [source](https://www.DataGuidance.com/jurisdiction/anguilla) |
| KY | Cayman Islands | Applies only to processing in Cayman: open | [source](https://www.ombudsman.ky/images/pdf/laws_regs/Data_Protection_Act_2021_Rev.pdf) |
| TC | Turks & Caicos | No law yet: open | [source](https://uwi.edu/data-protection/pg-external_tci.php) |

### Recommendation
1. **Dec 8:** open the 27 group A countries on the App Store, and the 19 on Play once 3.17.0 is at 100%.
2. **Next release:** add one sign-up consent to storage in the US (and the privacy-policy text). That opens DO, CO, AR, OM and JO,
   once the owner names a DPO for Oman and Jordan. Uruguay opens after its online filing.
3. **Wait:** the 16 in group C. South Africa, Eswatini and Botswana are the cheapest to unlock: one registration or one local
   representative each.
4. **Jamaica:** the iOS app is already there without the representative and registration the law asks for. Fix that whatever
   happens with Android.
5. **Before any of this goes live,** the privacy policy at smartbirdid.com/privacy should name precise location, user content and
   storage in the US (Google Cloud). Store hasn't read the current policy.
