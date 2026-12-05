# Store → Orchestrator, 2026-12-05

A feature idea from the owner, and the App Store screenshot decisions of Dec 5. Pushed on `main`. You write the prompts and git
commands.

## 1. Feature idea (owner): habitat, food, nesting and courtship on the bird page

**The owner's ask:** while reviewing screenshot 4 ("Every bird, up close"), the owner wanted to show habitat, food, backyard tips
and nesting/courtship information. The app doesn't show these today, so the screenshot can't. The owner: "BirdCore has all that
information and more." Please turn this into a product request when you see fit. It is not needed for 5.10.0 / 3.17.0.

**What the iOS bird page shows today** (`BirdViewController`, `origin/release/5.10.0`):
- photo pager, "Add to my bird list";
- Sounds / Photos / Videos buttons;
- the feeder line "At feeders: … · Likes: …" (`GardenBirdsData`, only species with feeder facts);
- the Range map card;
- a Wikipedia intro paragraph, online only, no heading (`DataProvider.getBirdExtract`).

There are no habitat, diet, nesting, courtship, size or similar-species sections.

**What BirdCore has** (`birdcore` main, `f30f0a68c`, `seed/`; counts read 2026-12-05):

| Data | File | Coverage |
|---|---|---|
| Habitat (preferred and avoided, as tokens: grassland, forest_edge, suburban, …) | `ecology/species_ecology.csv` | 10,984 species |
| Active hours | `ecology/species_ecology.csv` | 10,984 species |
| Similar species ("confused with", visual or sound) | `ecology/species_confusion.csv` | 9,970 species |
| Feeder foods and feeder types | `vocab/species_feeder_foods.csv`, `species_feeder_types.csv` | 303 species |
| Written facts with sources (behaviour 84, nesting 81, appearance 69, diet 51, voice 51, people 23, name 19, migration 12, record 10) | `ecology/species_facts.csv` | 400 facts, 80 species |
| Life-history numbers (clutch size, broods, incubation, nestling days, lifespan, nest success) | `ecology/species_life_history.csv` | 4 species |

- **Wide coverage:** habitat and similar species.
- **Narrow coverage:** written facts (nesting, diet, behaviour, including courtship lines) and life-history numbers.
- **Example, American Goldfinch:**
  - habitat: grassland, farmland, forest edge, scrub, suburban, urban;
  - feeders: nyjer, sunflower hearts, black-oil sunflower; tube and nyjer feeders;
  - five sourced facts (nesting, voice, appearance, diet);
  - clutch size 2–7, typically 4.6.
- **Not checked:** which of these are already in the app's bundled BirdCore (`_data/birdcore/birdcore.sqlite` has 12 tables
  and none named for habitat, diet or facts), and the translation state of the fact texts.

**Once it ships:** screenshot 4's tiles can show it. Today they show only the page's four real sections.

## 2. App Store screenshots, NA: the owner's decisions of Dec 5

All in `store-listings/production/appstore-na/` (`README.md` has the upload steps):
- **No Product Page Optimization test.** One set, in `upload/`, goes straight onto the page with 5.10.0.
- **Shot 3:** the app's "+100 XP" chip floats by the Blue Jay; the card's tag is "New species".
- **Shot 4:** four tiles beside the goldfinch, for the bird page's real sections, each with real content:
  - Sounds: three notes of the app's bundled goldfinch song;
  - Photos: a gallery of the owner's photos;
  - Videos: a paused frame;
  - Range map: the goldfinch's range from the app's range pack, drawn as the app's card draws it.

  The card shows the name only.
- **Shot 6:** the owner's Red-winged Blackbird in flight replaces the Eastern Bluebird, so there is nothing to buy for it.
- **Still to buy:** American Robin (shot 5) and Cedar Waxwing (shot 7). The export now has shots 1–4, 6 and 8–10: 160 files, 4
  languages × 5 sizes.

**Reminders for 5.10.0:**
- **Profile v3:** shots 3 and 6 show XP and levels, so it must be on before 5.10.0 goes live (your switch).
- **Store tools:** `tools/range_pack.py` and `tools/range_tile.py` read the iOS range pack and `world_land_50m.bin` from
  `origin/release/5.10.0` with `git show`. The iOS checkout is never switched.

## 3. Files (pushed on `main`)

- `store-listings/tools/render_shots.py`, `shot_text.py`, `render_production.py`, `make_tiles.py`, `range_pack.py`,
  `range_tile.py`, `spectro_tile.py`
- `store-listings/screenshots-plan.md`, `stock-photos.md`, `production/appstore-na/README.md`
- this letter
