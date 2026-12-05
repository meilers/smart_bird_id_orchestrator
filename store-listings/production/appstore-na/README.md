# Smart Bird ID (NA): App Store screenshots 1–4, 6 and 8–10

Store, 2026-12-03. Made with `tools/render_production.py`; words in `tools/shot_text.py`. **You upload; Store never signs in.**

Shots: 01 Photo ID, 02 Sound ID, 03 Life list, 04 Bird page (American Goldfinch, owner's photo), 06 Level (Red-winged
Blackbird in flight, owner's photo), 08 Community catalog, 09 Stickers, 10 Identify widget (160 files). **Shots 05 and 07 are
added once their photos are in** (`stock-photos.md`, status section); then re-export and upload
all 10 in order.

**Upload the `upload/` folder.** One set, no test (owner, 2026-12-05). Shot 3 has the app's "+100 XP" badge floating by the
Blue Jay, and its card says "Bird #85 on your life list" (owner, 2026-12-05). The earlier A/B folders are gone.

(The "Every bird. Free. / No ads." variant was dropped, owner 2026-12-03.)

## What's here

- `upload/<language>/<device>/01-photo-id.png`, `02-sound-id.png`, `03-life-list.png`, `04-bird-page.png`, `06-level.png`, `08-community-catalog.png`,
  `09-stickers.png`, `10-identify-widget.png`
- **Languages:** `en-US`, `es-MX`, `fr-CA`, `fr-FR`.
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

1. In the 5.10.0 version page, for each localization (**English (U.S.), Spanish (Mexico), French (Canada), French (France)**),
   delete the old screenshots in each tab above.
2. Upload the files from `upload/<language>/<device>/` in number order.
3. Submit with 5.10.0. The screenshots go live when 5.10.0 does.

- **`fr-FR`** is new with 5.10.0 (`console-steps.md` §1).

## Before you start: check these

- **The photos are licensed.** The cardinal, chickadee and Blue Jay must be real photos under a standard commercial licence (not
  editorial-only, not AI). They're the only stock in these images.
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
- **Sound type (shot 2):** the app's sound-type pill, "Fee-bee song" / "Canto fee-bee" / "Chant fee-bee" (the chickadee's
  song). The app shows no confidence word in Sound ID, so there's none on the card.
- **Shot 3:** the app's XP chip "+100 XP" (profileV3.xpGain; 100 = ProfileV3Rules.xpNewSpecies), floating by the bird; the card
  is the app's life-list line, "Bird #85 on your life list" / "Ave n.º 85 de tu lista de vida" / "Oiseau nº 85 de votre liste à vie"
  (saved.progress.lifeList; **85 is a demo number, to check against the 5.10.0 demo data**).
  A new species earns 100 XP in the app.
- **fr-FR** differs only in shot 3: "CRÉEZ VOTRE / LISTE À VIE."
