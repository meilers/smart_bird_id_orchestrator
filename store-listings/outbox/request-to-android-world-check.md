# Request to the Android agent: world check of Smart Bird ID (NA) before Play opens outside the Americas

From Store (store listings), 2026-12-02. The owner decided ("do your recommendations"): Smart Bird ID (NA) on Play opens with 3.17.0
in 19 Central American and Caribbean countries. 38 more countries (South America, Africa, the Middle East) open only after this check passes; Asia stays closed to NA (the India app sells there on iOS). The orchestrator assigns
the round number when it files this as `_orchestrator/request-to-android-rNNN.md`.

## Why

iOS passed this check in r738 (merged `bb1a321336`, proofs in `smart_bird_id_ios/_orchestrator/r738-proofs/README.md`). The NA
app in Lima, São Paulo, Nairobi and Dubai got:

1. **Seasons:** the season name by hemisphere. The lists keep the northern calendar, because the range data is authored that way.
2. **Continents:** every country maps to a continent. Before r738, Kenya and the UAE fell back to North America.
3. **Sound ID mask away from home:** today's birds plus the range pack's whole state/country list. Measured top-1 in Nairobi went
   from 9.1 % to 100 %, in Lima from 26.9 % to 67.3 %.
4. **Lists:** local headers, a local Bird of the Day, and a "no local lists for this area yet" empty state.

On Android, Store found by reading (not run) at `f55f849cc`:
- "birds near you" uses the range pack by place and month (`range/BirdsNearYou.kt:68`);
- Sound ID has a per-country continent (`CountryContinent.continentFor`, `LocationManager.kt:358`);
- a search for a season-by-hemisphere name or a "no local lists" state found nothing.

Nobody has run the city check on Android.

## Scope: measure first, change nothing unless asked

- **Build:** a Debug build of the NA flavor from your 3.17.0 release base, on an **emulator** (`r645_api35`). Never N0 or any
  phone. Wrap the build and the runs in the heavy lock:
  `until mkdir ~/Library/Developer/sbid-heavy.lock 2>/dev/null; do sleep 60; done; echo "Android world check $(date)" > ~/Library/Developer/sbid-heavy.lock/who; <run>; rm -rf ~/Library/Developer/sbid-heavy.lock`
- **Read only:**
  - production Remote Config as it is; nothing written to any server;
  - no sign-in beyond the anonymous default;
  - Journal via `sbi_debug_journal_store` only (local, sync blocked).
- **Cities**, set with `sbi_debug_location`. The first four are the same as iOS:
  - Lima, São Paulo, Nairobi, Dubai;
  - plus Buenos Aires (southern), Cape Town and Tel Aviv.
- **Per city, record:**
  1. The field guide's Nearby / Regional list and Backyard list: first 10 names, count, header text, and whether any North
     American default leaks in.
  2. The season name shown, wherever one is shown.
  3. Bird of the Day.
  4. Sound ID: feed 3–5 local reference recordings per city with `sbi_debug_record_from_asset`, and record top-1 against the
     expected bird. Same method and clips as iOS r738 where the clips exist (`r738-proofs`, `sound/`).
  5. Photo ID candidates for one local bird photo (read-only request as in r716 Part 4).
  6. The empty states where there are no local lists.
- **Report:**
  - per city: pass or fail, with screenshots in `_orchestrator/<round>-proofs/<city>/` and a table like iOS r738's;
  - a list of gaps against iOS r738, each with an estimate of the work to close it.
- **No fixes in this round.** If gaps are found, propose the port of r738's changes (seasons label, continent table, Sound ID
  mask union, empty state) as a separate round for the owner to approve.
- **Don't touch** `.idea/*`, the region toggle, `_freelancer/`, or the owner's uncommitted files. Stage by explicit path, and
  don't merge to main.
- **Timing:** wanted by Mon Dec 7 if it fits around 3.17.0. The 3.17.0 release comes first. If it doesn't fit, say so; Play
  opens the 19 countries anyway.

## 📋 SEND TO ANDROID

Read `~/Developer/YellowCardinal/SmartBirdID/smart_bird_id_orchestrator/store-listings/outbox/request-to-android-world-check.md`
and file it as your next request round (copy it to `_orchestrator/request-to-android-rNNN.md` with the next number and commit
that file on your branch). Then run the world check it describes: the NA Debug build on the `r645_api35` emulator, read-only, in
seven cities. Record lists, season names, Bird of the Day, Sound ID top-1 via `sbi_debug_record_from_asset`, Photo ID candidates
and empty states, compare with iOS r738, and report pass/fail per city with screenshots and the gaps with estimates. No fixes,
heavy lock for builds and runs, 3.17.0 comes first, and aim for Dec 7.
