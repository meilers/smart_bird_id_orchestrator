# Store → Orchestrator, 2026-12-04

Store's work of Dec 4 on the Mac Studio: the Play "What's new" for 3.17.0, the EU and AU sign-up line, and the privacy reads.
Everything is committed and pushed on `main` (`07cf088`, `99249e1`, `52401c4`, `2a46c88`, plus this letter). You write the
prompts and git commands.

## 1. Play "What's new", Android 3.17.0 (384)

File: `store-listings/play-whats-new-3.17.0.md`. Based on the Android repo's `_orchestrator/release-notes/android-3.17.0.md` at
`origin/merge/r3170-on-3.17.0` (`20e0e15d9`), which left Play's text to the owner.

- **New line, all three apps, every language,** under "Waiting to send". It uses the sheet's own title (`backup_sheet_title`):
  - en: `• Smart Bird ID+: "Back up your Journal" asks before uploading.`
  - fr: `• Smart Bird ID+ : « Sauvegardez votre Journal » demande votre accord.`
  - es-ES: `• Smart Bird ID+: «Haz una copia de seguridad de tu Diario» pide tu permiso.` (es-419: the same, with "…" quotes)
- **NA needed two cuts, not one.** fr-CA was still about 30 over after shortening one line, and en and es went over too. In
  every NA language:
  - the year-list line drops "this year's species, your first bird" (the next line covers the first bird);
  - "Bug fixes and improvements" is removed.
- **EU and AU:** only the new line.
- **Photo ID rounding is not added.** It is in 3.17.0 (`2a2f4414b`: the place is rounded to 0.1° on the phone), but the shortest
  line takes 52 characters. The most room left is 47 (EU/AU English); NA has at most 26.
- **Characters** (Play limit 500; counted like the release notes, line breaks included):

| Language | NA | EU and AU |
|---|---|---|
| en-US, en-GB, en-AU | 474 | 453 |
| fr-CA | 491 | 484 |
| fr-FR | 492 | 482 |
| es-ES, es-419 | 494 | 483 |

- **For you:** the Android repo's release-notes file still has the old Play text. Either Android #1 copies Store's file into
  it, or the owner pastes from Store's file. es and fr are AI-written, for the owner's approval.

## 2. N9 sign-up line, UK & Europe and Australia

**What's wrong:** in every edition of both apps the line says "your account and the birds you save… are stored in the United
States". In EU and AU only sign-in (Firebase Authentication) is in the US. The Journal is in the European Union (`eur3`, Storage
`EU`) or in Australia (Sydney).

- **en, EU:** "By continuing, you agree that the birds you save, with their photos, sounds and places, are stored in the European
  Union, and that sign-in is handled in the United States." **AU:** the same, with "…stored in Australia…" ("Australia", not
  "Sydney", to match the backup sheet).
- **Every language:** `store-listings/translations/n9-signup-consent-eu-au.json`: 19 iOS locales (`consent.signup.line.eu` /
  `.au`) and Android en/es/fr per flavour. Android es keeps its NA word "guardas"; iOS es keeps "guardes".
- **Lengths:** 45–208 characters. The longest are nl (EU 208) and de (EU 201). The full counts are in Store's report; worth a
  look on the smallest iPhone.
- **Requests (owner: "Send it to iOS #1 and Android #2"), one per agent, in `store-listings/outbox/`:**
  - `request-to-ios1-n9-signup-eu-au-2026-12-04.md`: two new keys, and `signUpLine` picks its key by `place`, as `proBody2`
    does. `R884BackupPlaceTests`' "no United States" check must not be copied to these keys: they name the US on purpose.
  - `request-to-android2-n9-signup-eu-au-2026-12-04.md`: `us_storage_consent` overridden in `src/eu` and `src/au`
    (`strings_n9_place.xml`). `UsStorageConsentN9Test` line 57 pins main's English; it needs new eu/au checks.
  - Both: own text version in the consent record, Simulator/emulator proofs, NA and India unchanged. Please turn them into
    send-blocks; they aren't in the app repos' `_orchestrator/` folders yet. Number them as you see fit.

## 3. Privacy policy draft (`store-listings/privacy-additions-draft.md` §4c–§4e)

Uses the owner's privacy reads (Dec 4) and Cloud's `_orchestrator/cloud-2026-12-04-report.md` §2.

- **§10 International Users:**
  - each edition's database by name: the US (`nam5`), the European Union (`eur3`), Australia (Sydney), India (Mumbai);
  - sign-in in the US;
  - notifications and server logs on Google services "that aren't stored in one country";
  - the Canada catch-all and "we ask you to agree to this" stay.
- **§10, Hong Kong (AU).** The live policy names no country but Canada, so Hong Kong is covered only by "other countries".
  The line:
  > In the Australia edition, notifications, the checks that remove exact locations from posts, account deletion and some
  > requests from the app (such as signing in and older photo identification) are handled in Hong Kong.
  - **January doesn't end it.** Cloud's move takes the 21 background functions to Sydney, but `createToken`,
    `registerSignInKey`, `identifyBirdWithGemini` and `deleteAccount` stay in both regions, because installed apps call the
    Hong Kong addresses.
  - **After the move,** shorten it to: "In the Australia edition, some requests from the app (such as signing in, account
    deletion and older photo identification) are handled in Hong Kong."
- **§7 Data Retention.** The live "erased from our servers within 30 days" stays: the 1 hour is the database only, and Storage
  files aren't in the reads. Added after it:
  > We don't keep backups or exports of our databases, so deleted information is gone from them within an hour and can't be
  > restored. Our server logs may include your account ID, but not your photos or locations. They are kept for 30 days.
- **§6 AI Features:** only the earlier rounding fix ("about a tenth of a degree … less east to west").
- Not legal advice; counsel decides the wording (Australia expects the overseas countries named where practicable).

## 4. Waiting

- **Cloud: the storage buckets outside their region.** Until it answers, nothing says "stored only in" or "never leaves". If a
  bucket outside the EU or Australia holds Journal photos or sounds, the EU/AU sign-up line and §10 change.
- **India.** The database is in Mumbai, but the iOS India edition's sign-up line and backup sheet both say "the United States"
  (`USStorageConsentStrings.place` falls to `.unitedStates` for India). Store's India line is drafted ("…are stored in India,
  and that sign-in is handled in the United States.") and waits on India's Storage location, which the reads don't give.
  Translations follow once it's confirmed.
- **Owner:** approve the AI-written es/fr Play text and the 19-locale sign-up lines.

## 5. Files (all pushed on `main`)

- `store-listings/play-whats-new-3.17.0.md`
- `store-listings/translations/n9-signup-consent-eu-au.json`
- `store-listings/privacy-additions-draft.md`
- `store-listings/outbox/request-to-ios1-n9-signup-eu-au-2026-12-04.md`
- `store-listings/outbox/request-to-android2-n9-signup-eu-au-2026-12-04.md`
- this letter
