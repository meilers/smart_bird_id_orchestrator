Parked 2026-12-06 by the owner; not for publishing.

# Members' photos in the bird catalog: terms, privacy and in-app text

Store, 2026-12-06, for the orchestrator's request of the same day. The owner said yes on 2026-12-06:
- **No prompt when sharing.**
- **The terms and privacy policy say:** public Community photos may be shown as a species' picture in the bird catalog,
  credited with the member's display name, and are never used to train AI.
- **A Profile setting**, "Let my photos appear in the bird catalog", is on by default and can be turned off.
- **The apps show a one-time notice** of the updated terms.
- **Only photos shared on or after the effective date count.** A photo is removed when its post is deleted, the account is
  deleted, or the setting is turned off.

Not legal advice. All translations are AI-written; English is the reference. Nothing here is live: the owner publishes the
pages, and the apps get the strings through the orchestrator.

## 1. Files

| File | What |
|---|---|
| `terms-and-privacy.md` | Terms §4 paragraph and Privacy §3 paragraph, plus one-line additions to Privacy §7, §10 and §11, with where each goes. All 14 languages (19 iOS locales; en-AU/GB/IN = en, es-US = es-419, fr-CA = fr). |
| `in-app-text.md` | The one-time notice (title, one sentence, "Got it", "Read the terms") and the setting (label, help), every language, with key names. |
| `ios-strings.json` | The same strings for `LocalizableNew.xcstrings`, keys `termsNotice.catalogPhotos.*` and `settings.catalogPhotos.*`, 19 locales. "Got it" reuses `whatsNew.gotIt`. |
| `android/values{,-es,-fr}/strings.xml` | Android keys `catalog_photos_*` (en, es with tú, fr). Checked with `xmllint`. |
| `texts.py`, `gen.py` | Source and generator. `gen.py` checks: every locale has every piece; the setting label is quoted word for word in the terms and the privacy text; `[DATE]` and `[30]` are present. |

**Placeholders the owner fills in:**
- `[DATE]`: the effective date.
- `[30]`: days to removal; see §3.1.

**One site for all four editions:** NA, EU, AU and IN all link to the same pages, https://smartbirdid.com/terms/ and
https://smartbirdid.com/privacy/. This is in iOS `SBIConstants.swift:35-36` (release/5.10.0) and Android
`SBIBaseConstants.kt:13-14` (main). So "all four regions' pages" means one change to each page. The text says "every edition of
Smart Bird ID", because a photo shared in one edition can show in all of them.

## 2. Two decisions

### 2.1 Setting label: recommend "Use my photos as species pictures"

**The problem:**
- In 5.10.0 the app already uses "catalog" for something else. "Each bird's catalog" (`whatsNew.v1.2.title`) is the
  community's best photos, videos and sounds, under "From the community" (`catalog.section.community`).
- Members' photos already appear there through the current terms, with no setting.
- A member who turns off "Let my photos appear in the bird catalog" would still see their photos in "Each bird's catalog".

**What's ready:**
- The decided label is translated and used in the terms and privacy text.
- The alternative is translated too (`labelAlt` / `catalog_photos_setting_label_alt`).
- If the owner picks the alternative, swap the label inside the terms and privacy text: `texts.py`, then run `gen.py`.

### 2.2 The 12-29 privacy update: recommend not folding this in

**Why not:**
- `store-listings/privacy-policy-2026-12.md` goes live the day point-in-time recovery is on in all four regions; the request
  says 12-29.
- The new paragraph points members to a Profile setting and a notice that 5.10.0 / 3.17.0 don't have.
- Publishing it on 12-29 would describe a setting nobody can find.

**Recommended:** publish the terms and privacy paragraphs together, on the day the app update with the setting and notice is
live in all four editions. Make that day `[DATE]`.

**If the owner wants it folded in anyway:** it can go in on 12-29 with a later `[DATE]`, because the text only covers photos
shared on or after `[DATE]`. The policy's own effective date then differs from `[DATE]`.

## 3. Conflicts with what's live today

Read from the live pages on 2026-12-06:
- Terms of Use, effective March 7, 2026;
- Privacy Policy, effective October 30, 2026.

Also from the 12-29 draft and the 5.10.0 code.

### 3.1 Removal "within [30] days" can't be kept on phones today

Measured in iOS `CatalogImages.swift` (release/5.10.0):
- **Which picture a species shows** comes from `catalog_display_image` in the BirdCore catalog bundled with the app.
- **That catalog changes only with an app update.** Catalog 2026.12 reaches phones in the app update that carries it.
- **Pictures are fixed files** at `https://media.yellowcardinal.ca/v1/<sha256>.webp`. The phone keeps them in its own ~200 MB
  cache and never checks them again.
- BirdMedia also notes CDN files are cached for a year.

**So after a removal:**
- phones on an older catalog keep pointing at the photo;
- a phone that already downloaded it keeps showing it.

**What "remove within N days" needs:**
- deleting the file at the source and purging the CDN, so the app gets a 404 and falls back to its bundled picture (which it
  already does);
- an app-side way to drop a cached copy, or the promise narrowed.

**If the engineering doesn't come first, narrower wording (English, to translate once chosen):** "we stop delivering the photo
within [30] days; a copy already saved on someone's phone may still show until their app is updated."

Cloud, BirdMedia and the apps should confirm before `[30]` gets a number.

### 3.2 Credit: the app says "Bird photos © Yellow Cardinal Inc."

- `CatalogImages.swift:309-311`, key `credits.catalog_photos`, credits every hosted catalog photo to the company.
- The only per-picture credit is "Illustration (AI)".
- A member's photo needs a per-photo credit with the display name, wherever it shows large. That's app work, the same work as
  CC BY credit (letter of 2026-12-06 §5.3).
- Without it, the new text isn't true.

### 3.3 Terms §4 licence: "improving" could be read as allowing AI training

- The live licence covers User Content "in connection with operating, improving, promoting, and providing the Service".
- The new paragraph promises catalog photos are never used to train AI. Nothing in the live terms promises that for other
  member content.
- **Owner's call, recommended:** also say in §4 that no User Content is used to train AI. If that's not true, keep the promise
  to catalog photos as drafted.

### 3.4 "Removed" also needs to cover posts that stop being public

- The decision lists post deleted, account deleted, and setting off.
- A post made private, or removed by moderation, is no longer "public", but the text doesn't say it leaves the catalog.
- **Recommended:** add "or stop sharing it publicly". It's one phrase, but every language would need it, so I left it out
  until the owner says yes.

### 3.5 Privacy §7 and §10: storage and the 30-day erase

- **§7** says account data is erased "within 30 days". Catalog copies must follow the same clock, or §7 needs the added
  sentence (drafted).
- **§10** says member photos are stored in the member's region, e.g. EU. A catalog copy leaves the region: it is served
  worldwide from `media.yellowcardinal.ca`.
- The draft says "delivered worldwide" without naming where the copy is stored. **Cloud or BirdMedia should say where**, so §10
  can name it.

### 3.6 Children and the EU default

- The terms allow children with supervision; the apps are rated 13+.
- **Default on:**
  - a child's photo could become a species picture with their display name;
  - for EU/UK members, a default-on use beyond "showing it in the feed" may need consent rather than terms.
- Both are for counsel. The owner has decided default on.

### 3.7 No conflict, for the record

- **Terms §13:** allows changing the terms with notice "through the Service", which is what the one-time notice is.
- **Privacy §3** already allows crediting "by username, display name, or general location". The catalog uses display name
  only.
- **Photos shared before `[DATE]`:** excluding them settles BirdMedia's question of which terms applied when each photo was
  shared.

## 4. Noted from the request

The Portuguese (Brazil) and Chinese (Simplified) store screenshots will be re-rendered once the app update carrying catalog
2026.12 (BirdCore's new names) is out.
