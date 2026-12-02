# Store brief: what the apps are and what's in them

Written by the orchestrator on 2026-12-02 from HANDOFF.md and the owner's decisions. **Treat every feature line as a lead to
check in the code, not as proof.** If the code disagrees, the code wins; note the difference in audit.md.

## The apps

| App | Stores | Today's region | Later name (owner decision 2026-11-06, not yet applied) |
|---|---|---|---|
| Smart Bird ID (NA) | App Store, Play | US, Canada, Mexico, Central America, part of the Caribbean (16 iOS storefronts in Nov) | stays "Smart Bird ID", the worldwide flagship |
| EU edition | App Store, Play | UK & Europe | "Birds of UK & Europe" |
| AU edition | App Store, Play | Australia & NZ | "Birds of Australia & NZ" |
| IN edition | App Store only | India | "Birds of India" |

- One codebase per platform: iOS builds 4 editions (`~/Developer/Sobremesa/SmartBirdID/smart_bird_id_ios`), and Android builds 3 via a
  region flavor (`~/Developer/Sobremesa/SmartBirdID/smart_bird_id_android`).
- All four apps stay, and all move to one backend (Bird Platform) between Jan 19 and early Feb 2027. Never write "one app",
  "sunset", "surviving listing", or that the regional apps are going away.
- Flagship countries (owner, 2026-11-07): open the NA app early, but only in countries where no regional app sells. Countries that overlap
  a regional app wait for a store-policy check (Apple duplicate apps, Play repetitive content). China mainland is to be
  removed from the India app. Territory list as of November: `~/Developer/Sobremesa/SmartBirdID/smart_bird_id_cloud/_orchestrator/territories-2026-11.md`.

## Versions

- Live or in review now: iOS 5.9.0 (770), in review in all four; Android 3.16.0 (383), live on Play.
- Next: iOS 5.10.0 / Android 3.17.0, to be submitted by Dec 9. The new listings go out with it.

## Features to verify (leads)

**Identify:**
- Photo ID (cloud, with an on-device fallback on iOS);
- live camera ID;
- Sound ID (on-device).

**Field guide:**
- range maps;
- regional bird lists;
- stickers;
- Backyard birds.

**Journal:**
- sightings with photos, videos and sounds;
- private by default;
- hide address / in-yard.

**Community:**
- a feed of shared sightings, For You, Nearby;
- comments, likes, follows;
- Report and Block;
- medals and featured photos chosen by editors.

**5.9.0 / 3.16.0:**
- Profile v3: Birding XP, levels, milestones, Birding Journey, "Year in Birds" (Dec 1 – Jan 15);
- rarest finds and best kinds of places;
- app-wide dark mode;
- a new onboarding ("try it first", permissions asked in context);
- sounds play at a better volume.

**5.10.0 / 3.17.0 (coming):**
- a bird catalog per species with form chips;
- medal XP (50) and featured XP (100);
- the Pro invitation;
- a "What's new" screen;
- iPhone Duo support (iOS, if it makes it).

**Pro** (check the paywall in code for the exact list and prices). Today Pro means community and the Academy, with backup and alerts. Plus
covers the Aviary, mnemonics, drills, animated shares and extra animations.

## Wording rules (owner decisions)

- Never promise "ornithologists" or "experts always there", in any language.
- Don't claim "deeper stats" unless the code shows them.
- Keep "Get featured & earn medals" and "may feature favorites". Never call a catalog item "featured".
- Translations are AI-written; never ask for translators.
- No members' names, posts, photos or places, in text or screenshots. Use the test accounts' own data, or
  the owner's own photos (the four onboarding hero photos are the owner's).
- No invented numbers. Species counts, languages and so on must come from the code or data, with the source noted.

## Older docs (may be stale)

- `smart_bird_id_ios/_orchestrator/feature-matrix.md`, last updated August 2026.
- The release notes in each repo's `_orchestrator/release-notes/`, last updated iOS 5.4.0 / Android 3.11.0.

## Flagship vision (owner, restated 2026-12-02)

- Smart Bird ID (NA) becomes the one global app.
- The regional apps stay, with a slightly different experience that steers users toward the global app, and with
  regional offerings still to be defined. Users are never forced to move.
- Recommended (awaiting the owner's yes): open the NA app now in countries where no regional app sells; overlapping
  countries, the steering and the regional offerings come after the Bird Platform migration.
