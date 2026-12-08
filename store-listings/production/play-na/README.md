# Smart Bird ID (NA): Google Play screenshots and feature graphic, 3.17.0

Store, 2026-12-06 (owner: "build Play NA"). Made with `tools/render_play.py`, from the same designs and birds as the App Store
set (`production/appstore-na/`). **You upload; Store never signs in.** The PNGs are not in git (licensed photos); rebuild with
the script inside the heavy-run lock.

## What's here

| Folder | Play Console slot | Files |
|---|---|---|
| `upload/<lang>/phone-1080x1920/` | Phone screenshots | 8 |
| `upload/<lang>/tablet-1600x2560/` | 7-inch tablet screenshots **and** 10-inch tablet screenshots (same files in both) | 8 |
| `upload/<lang>/feature-graphic-1024x500.png` | Feature graphic | 1 |
| `_check/` | contact sheets, **don't upload** | — |

Languages: `en-US` (default listing), `es-419` (Spanish, Latin America; uses the Mexico set: Northern Mockingbird "Centzontle
Norteño" for Sound ID, Vermilion Flycatcher on the life list), `fr-CA`. Every file: exact size, PNG, RGB with no transparency.

**Order (upload in this order):** 01 Photo ID, 02 Sound ID, 03 bird page, 04 Academy quiz, 05 backyard near you, 06 life list,
07 community catalog, 08 level. Play takes at most 8 per device type, so two App Store shots stay out: the Birding Journey (its
panel copies the iPhone screen) and the stickers.

## Checked against Android 3.17.0 (`42af56db1`)
- Every feature shown exists there: `journey_title`, `pv3_by_month`, `catalog_level_featured`, `catalog_section_community`,
  `range_map_title`, `garden_birds_title`, `pv3_level`, `pv3_to_next`, `pv3_chip_xp` (100 XP for a new species, `pv3_info_body`).
- **Quiz:** Android has no "Photo Quiz · 10-question round" label. The Play quiz panel shows Android's header
  (`quiz_question_nav_title`: "Question 3", es "Pregunta 3"; fr has no translation, and "Question 3" reads the same) and its
  question (`what_bird_is_this`: es "¿Qué ave es esta?", fr "Quel est cet oiseau?").
- **Font:** the Android stack (Roboto); Roboto isn't installed on the render Mac, so cards fall back to Helvetica Neue.
- **Feature graphic:** the header video's cardinal frame in each language (`header-poster-<lang>.png`), zoomed and cropped to
  1024×500.

## How to upload (Play Console → Smart Bird ID (NA) → Grow users → Store presence → Main store listing)

1. **English (United States), the default:** in **Graphics**, delete the old phone, 7-inch and 10-inch screenshots and the
   feature graphic. Upload `upload/en-US/`: the feature graphic, the 8 phone files in order, then the 8 tablet files into both
   the 7-inch and the 10-inch slots. Paste the text from `drafts/play-na.md`. Save.
2. **Spanish (Latin America), es-419:** add it as a translation if it's not there (`console-steps.md` §1). Same steps with
   `upload/es-419/` and `drafts/localized/play-na.es-419.md`.
3. **French (Canada), fr-CA:** same steps with `upload/fr-CA/` and `drafts/localized/play-na.fr-CA.md`.
4. The 3.17.0 "What's new" goes in the release, not the listing: `play-whats-new-3.17.0.md`, NA blocks.

**When:** Play doesn't tie screenshots to an app version: once the listing changes are sent for review and approved, they show
to everyone, whatever version their phone has. Shot 07's community catalog is new in 3.17.0
(3.16.0 at f677db5b8 has XP, levels and the Journey, not the catalog), so send them only once 3.17.0 is out at 100%.
