# Smart Bird ID (NA): App Store screenshots 1–10

Store, 2026-12-03. Made with `tools/render_production.py`; words in `tools/shot_text.py`. **You upload; Store never signs in.**

Shots, in upload order (owner, 2026-12-05): 01 Photo ID, 02 Sound ID, 03 Bird page ("Every bird. All free.", American Goldfinch with
Sounds / Photos / Videos / Range map tiles), 04 Quiz (the owner's perched adult Red-tailed Hawk, red tail showing, with the app's quiz panel, lookalike hawks as answers, coral), 05 Backyard birds (Ruby-throated Hummingbird on a twig
above "near you" rings, with a map pin; replaced the American Robin, owner 2026-12-06), 06 Life list (Blue Jay, "+100 XP"), 07 Birding Journey (with the Smart Bird ID+ "Species by month" card),
08 Stickers (owl, duck, eagle), 09 Community ("Share your best shots", featured goldfinch), 10 Level (Red-winged Blackbird, level bar)
(200 files). **All 10 are in**; upload them in order.

**Mexican Spanish (`es-MX`) has two birds of its own** (owner, 2026-12-06: the chickadee and the Blue Jay don't live in Mexico):
02 Sound ID shows the Northern Mockingbird ("Centzontle Norteño", pill "Canto": the app's song type, and it ships
`normoc_song.m4a`), and 06 Life list shows the Vermilion Flycatcher ("Papamoscas Cardenalito") on sky blue. The life-list
stack above its card reads Centzontle Norteño and Cardenal Rojo. The hummingbird in 05 is in every language.

**Upload the `upload/` folder.** One set, no test (owner, 2026-12-05). Shot 3 has the app's "+100 XP" badge floating by the
Blue Jay, and its card says "New species" (owner, 2026-12-05). The earlier A/B folders are gone.

(The "Every bird. Free. / No ads." variant was dropped, owner 2026-12-03.)

## What's here

- `upload/<language>/<device>/01-photo-id.png`, `02-sound-id.png`, `03-bird-page.png`, `04-academy-quiz.png`, `05-backyard-near-you.png`,
  `06-life-list.png`, `07-birding-journey.png`, `08-stickers.png`, `09-community-catalog.png`, `10-level.png`
- **Languages (7 sets, 50 files each, checked 2026-12-06):** `en-US`, `es-MX`, `fr-CA`, `fr-FR`, `pt-BR`, `de`, `zh-Hans`.
- `_check/`: contact sheets and previews, for checking only, **don't upload**.

| Device folder | App Store Connect tab | Upload |
|---|---|---|
| `iphone-6.3in-1206x2622` | iPhone with Dynamic Island (medium display) | **required** |
| `iphone-duo-inner-2007x2853` | iPhone Duo | yes (use the inner one; outer only if the inner size is refused) |
| `ipad-13in-2064x2752` | iPad 13" display | **required** |
| `iphone-6.9in-1320x2868` | iPhone with Dynamic Island (large display) | only if that tab appears; optional |
| `iphone-duo-outer-1398x2034` | iPhone Duo | backup for the Duo tab |

- App Store Connect scales these down for every other iPhone and iPad.
- **Format:** every file is the exact size, PNG, RGB with no transparency.

## How to use them

**Straight onto the product page with 5.10.0, no Product Page Optimization test** (owner, 2026-12-05).

1. In the 5.10.0 version page, pick a localization in the language menu (top right), then delete the old screenshots in each
   tab above.
2. Upload the files from `upload/<folder>/<device>/` in number order (01 to 10). Folder for each localization:

   | App Store Connect localization | Folder |
   |---|---|
   | English (U.S.) (primary) | `en-US` |
   | English (Canada) | none: leave it empty, it shows English (U.S.)'s |
   | Spanish (Mexico) | `es-MX` (Latin America sees these too) |
   | French (Canada) | `fr-CA` |
   | French (France) | `fr-FR` |
   | Portuguese (Brazil) | `pt-BR` |
   | German | `de` |
   | Chinese (Simplified) | `zh-Hans` |

3. Paste the 5.10.0 "What's New" text for the same localization (`store-listings/appstore-whats-new-5.10.0.md`).
4. Submit with 5.10.0. The screenshots go live when 5.10.0 does.
5. Check: every localization shows 10 shots in each tab, in order, with its own language's headline.

- **`fr-FR`** already exists in App Store Connect, shown as "French" (owner, 2026-12-06).

## Before you start: check these

- **The photos are licensed.** The cardinal, chickadee and Blue Jay must be real photos under a standard commercial licence (not
  editorial-only, not AI). They're the only stock in these images. The hummingbird, mockingbird and flycatcher are the owner's photos (2026-12-06).
- **XP arrives with 5.10.0.** Shot 3 shows XP, so these screenshots must go live with 5.10.0 or later, never while
  5.9.0 is the live version.

## Words used (from the app where possible)

| | en-US | es-MX | fr-CA |
|---|---|---|---|
| 1 | SPECIES. SEX. AGE. / INSTANTLY. | ESPECIE. SEXO. EDAD. / AL INSTANTE. | ESPÈCE. SEXE. ÂGE. / INSTANTANÉMENT. |
| 2 | KNOW EXACTLY / WHAT YOU HEARD. | SABE EXACTAMENTE / QUÉ ESCUCHASTE. | SACHEZ EXACTEMENT / QUI CHANTE. |
| 3 | BUILD YOUR / LIFE LIST. | CREA TU / LISTA DE VIDA. | BÂTISSEZ VOTRE / LISTE À VIE. |

- **Bird names:** from the app's database (Cardenal Rojo / Cardinal rouge, Carbonero Cabecinegro / Mésange à tête noire, Chara
  Azul / Geai bleu).
- **"Adult male":** the app's Macho adulto / Mâle adulte.
- **Sound type (shot 2):** the app's sound-type pill, "Fee-bee song" / "Chant fee-bee" (the chickadee's
  song); es-MX "Canto" (the mockingbird's song). The app shows no confidence word in Sound ID, so there's none on the card.
- **Shot 3:** the app's XP chip "+100 XP" (profileV3.xpGain; 100 = ProfileV3Rules.xpNewSpecies), floating by the bird; the card's
  tag is "New species" / "Especie nueva" / "Nouvelle espèce" (profileV3.newSpeciesSingle).
  A new species earns 100 XP in the app.
- **fr-FR** differs only in shot 3: "CRÉEZ VOTRE / LISTE À VIE."

## Portuguese (Brazil), German and Chinese (Simplified)

Added 2026-12-06 (`python3 tools/render_production.py pt-BR de zh-Hans`). Bird names are exactly what the app shows today, so
pt-BR and zh-Hans still show English for birds BirdCore hasn't named yet. **Re-render pt-BR and zh-Hans** once the app update
carrying catalog 2026.12 (BirdCore's `zh_SIM` and IOC Portuguese names) is out (orchestrator, 2026-12-06).
