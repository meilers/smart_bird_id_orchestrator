# Smart Bird ID (NA): App Store screenshots 1–4 and 8–10

Store, 2026-12-03. Made with `tools/render_production.py`; words in `tools/shot_text.py`. **You upload; Store never signs in.**

Shots: 01 Photo ID, 02 Sound ID, 03 Life list, 04 Bird page (American Goldfinch, owner's photo), 08 Community catalog,
09 Stickers, 10 Identify widget (exported 2026-12-04, 280 files). **Shots 05–07 are added once their photos are in** (`stock-photos.md`, status section); then re-export and upload
all 10 in order. Two versions for the test; they differ only in shot 3's XP tag:

| Folder | Shot 3's "+100 XP · New species" | Role |
|---|---|---|
| `treatment-A-xp-tinted/` | light tinted tag, like the other cards | Treatment A (recommended) |
| `treatment-B-xp-filled/` | the app's filled green→blue XP badge | Treatment B |

(The "Every bird. Free. / No ads." variant was dropped, owner 2026-12-03.)

## What's here

- `<treatment>/<language>/<device>/01-photo-id.png`, `02-sound-id.png`, `03-life-list.png`, `08-community-catalog.png`,
  `09-stickers.png`, `10-identify-widget.png`
- **Languages:** `en-US`, `es-MX`, `fr-CA`, `fr-FR`.
- `_check/contact-sheet-A.png`, `contact-sheet-B.png`: for checking only, **don't upload**.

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

**A Product Page Optimization test with two treatments** (A and B) against the screenshots live today. It tells you whether the
new set brings more downloads than the old one, and which XP tag converts better.

1. **Product Page Optimization → Create test.**
   - Name: "Screenshots 2026-12 new set, XP tag".
   - Treatments: **2** (A and B). Traffic split evenly, unless you prefer otherwise.
   - Localizations: **English (U.S.), Spanish (Mexico), French (Canada)**, the live NA ones today.
2. **For each treatment and each localization,** upload the files in number order from that folder into the tabs above.
3. **Submit the test for review.** Treatments go through App Review, and the test starts once they're approved.

**Or skip the test** and put treatment A straight on the product page with the next version (5.10.0).

- **`fr-FR`** is new with 5.10.0 (`console-steps.md` §1): upload it with that version, not to a test.

## Before you start: check these

- **The photos are licensed.** The cardinal, chickadee and Blue Jay must be real photos under a standard commercial licence (not
  editorial-only, not AI). They're the only stock in these images.
- **XP arrives with 5.10.0.** Shot 3 shows XP, so these screenshots must go live with 5.10.0 or later, never while
  5.9.0 is the live version.
- **The 5.10.0 release (planned around Dec 8)** may interact with a running test. Store hasn't checked Apple's current rule on
  whether submitting or releasing a new version stops a test. Check App Store Connect Help ("Product page optimization") first,
  or start the test after 5.10.0 is live.
- **Results:** let it run until App Store Connect reports a result with confidence.

## Words used (from the app where possible)

| | en-US | es-MX | fr-CA |
|---|---|---|---|
| 1 | SPECIES. SEX. AGE. / INSTANTLY. | ESPECIE. SEXO. EDAD. / AL INSTANTE. | ESPÈCE. SEXE. ÂGE. / INSTANTANÉMENT. |
| 2 | KNOW EXACTLY / WHAT YOU HEARD. | SABE EXACTAMENTE / QUÉ ESCUCHASTE. | SACHEZ EXACTEMENT / QUI CHANTE. |
| 3 | BUILD YOUR / LIFE LIST. | CREA TU / LISTA DE VIDA. | BÂTISSEZ VOTRE / LISTE À VIE. |

- **Bird names:** from the app's database (Cardenal Rojo / Cardinal rouge, Carbonero Cabecinegro / Mésange à tête noire, Chara
  Azul / Geai bleu).
- **"Adult male":** the app's Macho adulto / Mâle adulte.
- **Sound type (shot 2):** the app's sound-type pill, "Fee-bee song" / "Canto fee-bee" / "Chant fee-bee" (the chickadee's
  song). The app shows no confidence word in Sound ID, so there's none on the card.
- **XP (shot 3):** the app's XP badge, "+100 XP · New species" / "+100 XP · Especie nueva" / "+100 XP · Nouvelle espèce".
  A new species earns 100 XP in the app.
- **fr-FR** differs only in shot 3: "CRÉEZ VOTRE / LISTE À VIE."
