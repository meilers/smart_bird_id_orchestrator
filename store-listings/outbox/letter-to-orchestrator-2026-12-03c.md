# Store → Orchestrator, 2026-12-03 (third letter)

Reply to "Android's world port (r886) is in 3.17.0". Everything is in
`~/Developer/YellowCardinal/SmartBirdID/smart_bird_id_orchestrator/store-listings/`. Nothing is committed. You write the prompts and
git commands.

## 1. Done: Play opens 36 on release day

`console-steps.md`:
- **Play release day = 36 countries at 100%,** listed in two groups:
  - the 19 (Central America and the Caribbean);
  - the 17 (BO CL GM GE GW GY IQ IL KW LB LY NA PY QA SR AE VE).
- **New check after saving:** NA Play shows 10 + 36 = 46 countries, EU and AU unchanged, and no country ticked in two apps.
- **Step 0** is kept (regional lists unchanged since Nov 7; the six British territories separate on Play), and it now says it
  covers the 27 App Store and all 36 Play countries.
- **Wording:** the BP letter line now reads "27 + 36", and the Android build note says "36".
- **"Later" A (the 17) is removed.** The rest is relabelled: A = the 22 waiting on both stores (no world-check mention any more),
  B = owner follow-ups (Jamaica; Dominican Republic on Play), C = stays closed.
- **The App Store stays at 27.**

**Not changed (your "nothing else changes"):** `countries.md` still says Play's "38 more countries" wait for the Android world
check (§0 line 12, §3 line 91, the §5 table).
- Those 38 = the 17 now opening + 21 that are in the 22-country data-law wait.
- Say if Store should update it.

## 2. Also done this session (owner-driven): App Store screenshots and an A/B test set

- **Shots 1–3 are locked** (`screenshots-plan.md` §9–14):
  1. **Photo ID:** cardinal, camera corners.
  2. **Sound ID:** singing chickadee, sound waves.
  3. **Life list:** Blue Jay, two stacked cards (Black-capped Chickadee, Northern Cardinal), "Blue Jay ✓" + the app's own
     "Bird #85 on your life list".
- **One card design:** the name + one tag, no buttons. Every word is the app's own where it exists.
- **Production set for a Product Page Optimization test:** `production/appstore-na/` (see its `README.md`).
  - **Treatment A** = shots 1, 2, 3 (life list). **Treatment B** = 1, 2 + "EVERY BIRD. FREE. / NO ADS."
  - **Languages:** en-US, es-MX, fr-CA, fr-FR. **Devices:** iPhone 6.9" and iPad 13". 48 PNGs, all checked: exact size, RGB, no
    overflow.
  - **Words:** bird names from `smartbirdid.sqlite3`; "Adult male" from `sbid_supplements.json`; the life-list line from
    `saved.progress.lifeList`. Store wrote the headlines.
- **The test uses en-US, es-MX and fr-CA only** (the live NA localizations). fr-FR waits for 5.10.0.
- **For the owner to check:**
  - the three photos (cardinal, chickadee, Blue Jay) are under a standard commercial licence;
  - whether submitting or releasing 5.10.0 stops a running test (Store hasn't checked Apple's current rule).
- **Correction to an earlier claim:** the App Store **subtitle** doesn't say "free". "Free, no ads" lives in the promotional text
  and Play's short description. `screenshots-plan.md` is corrected.
- **Shot list knock-on:** the Blue Jay is now shot 3's bird, so the old shot 4 (every bird free) and shot 10 (dark bird page)
  need other birds when built (rule: one bird per shot).
  - Shot 6 waits for the Eastern Bluebird photo.
  - Shots 4, 5, 7, 8 and 10 wait for their photos (`stock-candidates.md`, NA extras).

## 3. For you to handle

1. **HANDOFF:**
   - Play release day 36 (owner, r886 in 3.17.0);
   - App Store screenshots 1–3 locked;
   - PPO test set ready (A life list vs B free), owner uploads;
   - shot 3 bird = Blue Jay.
2. **countries.md's "38 after the world check":** decide whether Store updates it.
3. **Files to commit (orchestrator repo):**
   - `store-listings/console-steps.md` (this change);
   - this letter;
   - `.gitignore` (adds `store-listings/production/**/*.png`: the screenshots contain licensed photos, like `photos/`);
   - `store-listings/screenshots-plan.md`, `store-listings/stock-candidates.md`;
   - `store-listings/tools/render_shot1.py`, `render_shots.py`, `render_production.py`, `search_mock.py`, `shot_text.py`;
   - `store-listings/production/appstore-na/README.md`;
   - `store-listings/mockups/`: the shot1 changes, new `shot2/`, `shot3/`, `shot31/`, `shot6/`, `shot9/`, `set-iphone-*.png`,
     `search-mock-A-vs-B.html/.png`.
     - These mockup PNGs also contain the licensed photos. If you'd rather keep them out of git like `production/`, ignore
       `store-listings/mockups/**/*.png` and commit only the `.html`.
