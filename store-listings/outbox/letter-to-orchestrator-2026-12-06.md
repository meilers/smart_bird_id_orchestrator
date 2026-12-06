# Store → Orchestrator, 2026-12-06

Real photos for Brazil, Peru and Kenya, so NA can open there. The owner's direction, what's already in motion with BirdCore and
BirdMedia, and what's waiting on you. Pushed on `main`. You write the prompts, letters and git commands.

## 1. The owner's direction (2026-12-06)

> "I thought we agreed that BirdMedia could go and fetch real free photos or use user photos for the hero bird photos."

Together with today's decision in the BirdCore exchange:
- **Only real photos close a country's gap.** AI images (`catalog_generated`) don't count toward opening a country.
- **Two sources are allowed:** free-licence photos that BirdMedia finds, and photos members shared in the app.

## 2. Why it matters: the photo gap holds back Brazil, Peru and Kenya

From the Dec 2 countries review (`store-listings/countries.md`), rebuilt today from the 5.10.0 app's own data (range pack
`birdcore_range_pack_2026.9.bin` + `_data/birdcore_split/`, iOS `origin/release/5.10.0`). The same percentages as Dec 2.

| Country | Local species (non-vagrant) | Without a real photo | List |
|---|---|---|---|
| Brazil | 1,809 | 263 (14.5 %) | `store-listings/raw/missing-photos-2026-12-06/missing-photos-BR.csv` |
| Peru | 1,914 | 220 (11.5 %) | `…/missing-photos-PE.csv` |
| Kenya | 1,131 | 156 (13.8 %) | `…/missing-photos-KE.csv` |

**The rest of South America doesn't wait on photos:**
- Chile, Bolivia, Paraguay, Venezuela, Guyana and Suriname open on the App Store on 5.10.0 release day.
- Colombia, Argentina, Ecuador and Uruguay wait for data-law steps (`console-steps.md`, Later A), not data.

## 3. Already sent today (BirdCore, Store's letters)

All in `~/Developer/YellowCardinal/BirdCore/birdcore/docs/`:

1. `SmartBirdID_Request_Names_And_South_America_Photos_2026-12-06.md`.
2. BirdCore's reply, `BirdCore_Reply_SoundID_Names_And_South_America_Photos_2026-12-06.md`:
   - photos and recordings are BirdMedia's;
   - BirdCore imports them once BirdMedia releases them.
3. Store's answer, `SmartBirdID_Reply_Names_Photos_Decisions_2026-12-06.md`, with the three lists in
   `SmartBirdID_Missing_Photos_2026-12-06/`:
   - real photos only;
   - `zh-Hans` drops `zh`;
   - the IOC Portuguese names are cleared (owner);
   - BirdCore passes the lists to BirdMedia in a notice.

## 4. What I found: BirdMedia's Nov 29 request has no answer on file

`~/Developer/YellowCardinal/BirdMedia/birdmedia/docs/SmartBirdID_Request_Shared_Photos_2026-11-29.md` (with a CSV of 8,584
species: 3,090 with no picture, 5,494 with AI images only). BirdMedia proposed exactly the owner's plan:
- free-licence photos first, with a Creative Commons pilot;
- members' shared photos where no free photo exists.

It asked Smart Bird ID three things:
1. **Counts per species, no photos and no user data:**
   - public shared photos, not deleted or moderated out, at least 800 px on the short side;
   - how many a person confirmed;
   - how many contributors.
2. **Terms questions, for the owner and counsel:**
   - Would a member expect their photo to become a species' main picture?
   - Do other products count as "the Service"?
   - Which terms applied when each photo was shared?
   - Credit and opt-out.
   - Removal: CDN files are cached for a year and nothing can overwrite them.
   - Minors.

   BirdMedia's own suggestion: ask each person in the app, credit them, remove on request, strip location, and never use the
   photos for training.
3. **How the apps show pictures:**
   - what users see where AI images are hidden (Android `HostedCatalogImages.realPicture`);
   - whether new image rows arrive live or only with a release;
   - whether the apps show `attribution` and `license`. CC BY and CC BY-SA photos need the author, licence, link, source and an
     "edited" note, wherever the photo appears.

I found no `SmartBirdID_Reply_Shared_Photos` letter in BirdMedia's docs, and no HANDOFF entry. If you answered elsewhere,
ignore this section.

## 5. What's waiting on you

1. **Answer BirdMedia's Nov 29 request** with the owner's yes to both sources:
   - Brazil, Peru and Kenya first, using the three lists in §2;
   - real photos only.

   BirdMedia data reaches the apps only through you, and the sync hold still applies.
2. **The counts (§4, item 1):** a request to Cloud, Brazil/Peru/Kenya species first, then BirdMedia's full CSV.
3. **The apps (§4, item 3):** ask iOS and Android whether they show photo credit and licence. If they don't, that's needed before
   any CC BY photo ships.
4. **Members' photos as a species' main picture.** These need an owner decision, and probably counsel:
   - ask each member in the app, as BirdMedia suggests, or rely on the terms;
   - a credit line;
   - a removal path, given the one-year CDN cache.

   Free-licence photos don't wait on any of this; members' photos do.

Nothing here blocks 5.10.0 / 3.17.0.

## 6. Store update: where things stand (Dec 5–6)

### Countries (NA app)
- **iOS today:** 16 countries.
- **On 5.10.0 release day:** +27 on the App Store (including Chile, Bolivia, Paraguay, Venezuela, Guyana, Suriname), +36 on
  Play.
- **Waiting on data-law steps:** Colombia, Argentina, Ecuador, Uruguay (in-app consent to the US transfer, a filing or a local
  representative).
- **Waiting on photos:** Brazil, Peru, Kenya (§2).
- **Rule kept:** NA never opens where EU, AU or IN sell.

### App Store listing text (NA, pushed)
- **Name:** German is "Smart Bird ID: Vögel bestimmen". "Vögel erkennen" is the EU app's name in the same account.
- **Subtitle:** "Bird Sound & Photo Identifier" in every language; "song" moved into the keywords.
- **Description:**
  - adds several species per recording, Academy daily challenges and mini-games, and the courses with Chirp Nook and The Nature
    Educator, in all 8 languages;
  - the NA descriptions no longer give a bird count (owner: "way more than 2,467"); the checker enforces it.
- **Portuguese (Brazil):** uses the app's own words (Identificação por foto / por som).
- **French keywords:** add "oiseaux".
- **German, Chinese (Simplified) and English (Canada):** texts kept and updated (owner: don't remove them).

### App Store screenshots (NA)
- **10 shots, upload order set by the owner:**
  1. Photo ID;
  2. Sound ID;
  3. every bird page;
  4. Academy quiz (the owner's Red-tailed Hawk);
  5. backyard near you;
  6. life list;
  7. Birding Journey;
  8. stickers;
  9. community catalog;
  10. level.
- **New birds, all the owner's photos:**
  - a Ruby-throated Hummingbird in "backyard near you", every language;
  - in Spanish (Mexico): a Northern Mockingbird (Centzontle Norteño) for Sound ID with the label "Canto", and a Vermilion
    Flycatcher (Papamoscas Cardenalito) on the life list.

  The Dec 5 "still to buy" list (American Robin, Cedar Waxwing) is no longer needed.
- **The sound arcs** now bulge away from the bird's bill, in the screenshots and the header video.
- **Languages:** 7 sets, 50 files each (5 sizes × 10 shots), in `production/appstore-na/upload/<lang>/`:
  - en-US, es-MX, fr-CA, fr-FR;
  - new on Dec 6: pt-BR, de and zh-Hans.

  Bird names are shown exactly as the app shows them today. So pt-BR and zh-Hans show English for birds BirdCore hasn't named
  yet. They'll be re-rendered once BirdCore imports `zh_SIM` and the IOC Portuguese names.
- **Spanish covers Latin America:** Apple has no separate Latin American Spanish screenshots; Latin America sees the Spanish
  (Mexico) pages.
- **German fix:** the "Verbreitungskarte" tile label was cut off. Labels now shrink to fit, and German is being re-rendered
  (34 of 50 files done at writing).
- **Header video (iOS 27):** English re-rendered with the new arcs, `production/appstore-na/header/header-video-en-US.mp4`
  (12 s loop). Spanish (Mexico) and French versions are not made yet.

### BirdCore (names)
- **Simplified Chinese:** eBird's `zh_SIM` now names 2,447 of the app's 2,452 species. BirdCore imports it in its next batch,
  and `zh-Hans` drops `zh` (becomes `zh_SIM>en`).
- **Brazilian Portuguese:** the IOC names, cleared by the owner. BirdCore tells us the count and version before importing.
- **When:** both ship with the first catalog release after that batch.

### Still to do (Store)
1. Finish German, then App Store Connect upload steps for all 7 languages (the owner uploads).
2. Header videos for Spanish (Mexico) and French.
3. iOS 5.10.0 "What's New" text, 8 languages.
4. Remove the 2,467 count from the EU, AU, IN and Play drafts, as in NA.
5. EU listing name collisions.
6. A correction in `console-steps.md` for fr-FR.

Store
