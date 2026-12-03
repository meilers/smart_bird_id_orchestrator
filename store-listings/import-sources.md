# Life-list import: where members' lists live, and how to get them out

Store, 2026-12-03. Fact summary, not legal advice.

How to read this: [S1] etc. point to the Sources list. "Snippet only" means the page blocks automated reading
(HTTP 403 or a bot check), so the fact comes from the search engine's quote of that page, not a full read.
"Not confirmed" means no source was found. Nothing here was checked by signing in or exporting real data.

---

## 1. Merlin Bird ID: can a member export their life list?

- Merlin has a Life List. A member saves a bird by tapping "This is my bird!", then confirms the date and place. [S1]
- Saving needs a network connection, so saved birds are stored online, not only on the phone. [S1]
- The same species can be saved many times, once per sighting. [S1]
- The Merlin Life List also shows species from the member's eBird checklists. [S1][S2]
- Saved Merlin birds are kept in the member's eBird account. To edit or delete one, the help page sends the member to `https://ebird.org/MyEBird?cmd=list&r=world`, then the observation date, then "Change Species" or "Checklist tools" > "Delete". [S2]
- Saved Merlin birds are private: not in public eBird maps, Explore, Alerts or Top 100, and not reviewed. [S1]
- No export button in the Merlin app or on merlin.allaboutbirds.org was found in any Cornell help page. **No Merlin export: confirmed only as "no source describes one".** A public question asking how to export the Merlin list got no answer that describes an export. [S1][S2][S14]
- Columns of a Merlin export: **not applicable / not confirmed** (no export found).
- Likely route: the eBird "Download My Data" file (see 2), because Merlin saves live in the eBird account. Whether they are in that file is **not confirmed**.

## 2. eBird "Download My Data"

- Where: My eBird > "Download My Data" (on a phone, "Manage"). Direct link `https://ebird.org/downloadMyData`. Sign-in needed. [S3][S4][S5]
- What eBird says it is: "a spreadsheet with all your personal eBird data". [S3]
- How it arrives: eBird emails a link; the email is titled "Your eBird data are now available for download". The link gives a zip (name like `ebird_1532736749262.zip`) holding `MyEBirdData.csv`. Source: Birda help, not eBird. [S7]
- Don't open and re-save the CSV in a spreadsheet app before import: it changes the date format and breaks imports (Birda's warning). [S7]
- How long it takes: **not confirmed.** No official page gives a time. (Audubon's own export says 15 minutes, but that is a different service.) [S12]
- Columns (from a 2020 third-party write-up; eBird publishes no list for this file; may have changed since): [S8]
  `Submission ID`, `Common Name`, `Scientific Name`, `Taxonomic Order`, `Count`, `State/Province`, `County`,
  `Location ID`, `Location`, `Latitude`, `Longitude`, `Date`, `Time`, `Protocol`, `Duration (Min)`,
  `All Obs Reported`, `Distance Traveled (km)`, `Area Covered (ha)`, `Number of Observers`, `Breeding Code`,
  `Observation Details`, `Checklist Comments`, `ML Catalog Numbers`.
  - `Date` is `YYYY-MM-DD`. `Protocol` values in that write-up: `ebird - Casual Observation`, `ebird - Stationary Count`, `ebird - Travelling Count`. [S8]
  - `Count` = `X` for "present, not counted", and code formats for `State/Province` / `Location ID`: **not confirmed** for this file.
- Partial download: the Sightings Lists page (life list by region, place, date or species) has a cloud icon / "Download" button for "a spreadsheet of those particular observations". [S4] An eBird help snippet mentions an `Exotic` column in "Life List downloads". [S6, snippet only]
- Merlin-only birds included? **Not confirmed.** No eBird or Merlin page says. They are stored in the eBird account [S2], so they may be in the file and may be marked by `Protocol` (e.g. "Incidental"); only a test export will tell.
- Older lists entered with eBird's pre-eBird life list tool count toward the member's personal records [S9]; whether they are in the file is **not confirmed**.

## 3. Can another app read a member's Merlin or eBird list automatically?

- **No — confirmed as far as public docs go.**
- eBird API 2.0 uses a personal API key in the header `X-eBirdApiToken` (or `key=` in the URL). No OAuth or "Sign in with eBird" for other apps is described. [S10][S3]
- eBird describes the API as for "limited, recent and summary outputs of eBird data". [S3]
- What the API returns: recent and notable sightings by region, by species, by date, nearby; hotspots; taxonomy; regions; Top 100 contributors for a region and day; recent checklists for a region; one checklist by its ID (`product/checklist/view/{subId}`). [S10]
- What it does not return: any endpoint that lists one member's observations or life list. A checklist shows the submitter's display name and Top 100 shows a profile handle, but there is no "all sightings of user X". [S10]
- A key is tied to one eBird account and may not be shared with others. [S11, snippet only] So an app can't use a member's key on the member's behalf without breaking the API terms (my reading of the snippet, not confirmed by a full read).
- Merlin has no public API at all: **not confirmed** (none found).
- So the only practical route is: member runs "Download My Data", then gives the file to our app.

## 4. Terms that limit importing a member's own exported data

- eBird's privacy page: "If you download the data, you cannot pass on the data to another user" and "you cannot redistribute eBird data in its original format". [S5]
- Same page: any commercial use of eBird data "requires you to obtain an explicit permission from eBird". [S5]
- eBird Data Access Terms: commercial reproduction of eBird data "whole or in part" is banned without written permission from the Cornell Lab; "commercial" includes any use by or for a for-profit company. [S12a, snippet only]
- eBird API terms: no commercial use of the API or API content without prior written permission; non-commercial licence; revocable. [S11, snippet only]
- Whether these rules cover a member moving **their own** sightings (from their own export) into another app is **not confirmed.** None of the pages read address it. The download page talks about the full eBird dataset (EBD) and the API, and separately about "your own data" without stating limits on it. [S3][S5]
- Photos and sounds: contributors keep copyright. [S5] (Not relevant unless we import media.)
- Merlin terms: **not confirmed** (page blocks automated reading; nothing found).
- Point to note: Yellow Cardinal is a for-profit company, so the broad "commercial" wording could be read to reach this feature. Asking Cornell Lab (ebird@cornell.edu) is the safe step.

## 5. Other apps members might come from

- **iNaturalist:** yes, CSV export of observations from the Export page (`https://www.inaturalist.org/observations/export`), with columns the user picks (e.g. `scientific_name`, `common_name`, `captive_cultivated`). [S13] It also has a public API with OAuth2 (Authorization Code with PKCE), so a direct "sign in with iNaturalist" import is possible. [S15, snippet only; S16 third-party] No ready-made "life list" file: not confirmed.
- **BirdNET (BirdNET Live app):** exports sessions from the phone as CSV, JSON, GPX, Raven selection tables, or a ZIP; times in phone local time. [S17] Export from the older "BirdNET" app: **not confirmed.** Detections are sound IDs, not a curated life list.
- **Birda:** yes. Web app "Email my Sightings" sends a zip with sighting ID, session, date/time, lat/long, scientific and common name, count, notes, lifer flag, year-tick flag. File type not stated (likely CSV, not confirmed). Birda also imports `MyEBirdData.csv`. [S7][S18]
- **Audubon Bird Guide:** yes. My Audubon > settings > "export sightings data" emails a CSV "in the eBird format" within 15 minutes. Columns not listed. [S12]
- **BirdWeather:** has a public API for station detections; a user CSV export of a life list: **not confirmed.** [S19]
- **Picture Bird:** in-app "collection" of saved birds; export: **not confirmed** (none found). [S20]

Useful note: Audubon exports in eBird format, so one importer for the eBird CSV layout may also cover Audubon (not confirmed; needs a sample file).

---

## Sources (all read or searched 2026-12-03)

- [S1] eBird Help — Saving birds identified with Merlin: https://support.ebird.org/en/support/solutions/articles/48001144489 (read)
- [S2] eBird Help — Merlin Bird ID FAQs: https://support.ebird.org/en/support/solutions/articles/48000961587-merlin-bird-id-faqs (read)
- [S3] eBird Help — Download eBird Data: https://support.ebird.org/en/support/solutions/articles/48000838205 (read)
- [S4] eBird Help — My eBird: https://support.ebird.org/support/solutions/articles/48000794682 (read)
- [S5] eBird Help — eBird Data Privacy and Data Use: https://support.ebird.org/support/solutions/articles/48001078113 (read)
- [S6] eBird Help — Exotic and Introduced Species in eBird: https://support.ebird.org/en/support/solutions/articles/48001218430-exotic-and-introduced-species-in-ebird (snippet only)
- [S7] Birda Help — Exporting from eBird: https://support.birda.org/en/articles/6300550-exporting-from-ebird (read; third-party)
- [S8] NZ Bird Atlas blog — Looking at your eBird data (2020): https://catnipmadness.github.io/nzatlas/ebird/data/datasets/2020/01/04/ebird-data-part-2.html (read; third-party, dated)
- [S9] eBird Help — search result on pre-eBird life list entry: https://support.ebird.org/support/solutions/articles/48000804866 (snippet only)
- [S10] eBird API 2.0 docs (Postman): https://documenter.getpostman.com/view/664302/S1ENwy59 — read via its JSON at https://documenter.gw.postman.com/api/collections/664302/S1ENwy59 (mostly read)
- [S11] eBird API Terms of Use: https://www.birds.cornell.edu/home/ebird-api-terms-of-use/ (blocked; snippet only)
- [S12] Audubon App Help — Exporting sighting data: https://apphelp.audubon.org/en/articles/8416201-exporting-sighting-data (read)
- [S12a] eBird Data Access Terms of Use: https://www.birds.cornell.edu/home/ebird-data-access-terms-of-use (blocked; snippet only)
- [S13] iNaturalist Help — How can I download data from iNaturalist?: https://help.inaturalist.org/en/support/solutions/articles/151000170342-how-can-i-download-data-from-inaturalist- (read)
- [S14] Public question on exporting the Merlin life list: https://lemmy.world/post/33322792 (snippet only; community post)
- [S15] iNaturalist API Reference: https://www.inaturalist.org/pages/api+reference (blocked; snippet only)
- [S16] pyinaturalist authentication guide: https://pyinaturalist.readthedocs.io/en/main/user_guide/authentication.html (snippet only; third-party)
- [S17] BirdNET Live app docs: https://birdnet-team.github.io/birdnet-live-app/ and https://birdnet-team.github.io/birdnet-live-app/user/session-review/ (snippet only)
- [S18] Birda Help — Birda exports: https://support.birda.org/en/articles/9220071-birda-exports (read)
- [S19] BirdWeather API: https://app.birdweather.com/api/v1 (snippet only)
- [S20] Picture Bird App Store listing: https://apps.apple.com/US/app/id1474586978 (snippet only)

Blocked to automated reading (not retried): eBird Terms of Use (ebird.org, birds.cornell.edu), Merlin terms
(merlin.allaboutbirds.org/terms-of-use), allaboutbirds.org Merlin life list article, ebird.org news post on the Merlin
life list, iNaturalist export page and API pages. A person reading these in a browser should confirm sections 1, 3 and 4.

## What the owner must handle

- **Test export (owner only, own account):** run eBird "Download My Data" after saving one bird in Merlin only.
  Note how long the email takes, the real column headers, and whether the Merlin bird is in the file and how it is
  marked. Save the header row (no personal rows) in the repo for the agents.
- **Cornell Lab permission:** ask ebird@cornell.edu whether a for-profit app may import a member's own
  `MyEBirdData.csv`, given the "commercial" wording in the eBird terms.
- **Read the blocked terms pages in a browser** (eBird Terms of Use, API terms, Data Access terms, Merlin terms)
  and confirm nothing else applies.
- Optional: get a sample Audubon export to check whether it matches the eBird CSV layout.
