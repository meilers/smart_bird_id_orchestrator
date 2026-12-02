# Console steps for the owner (Store never signs in)

Store, 2026-12-02. These follow the owner's "do your recommendations". You run every step yourself, in App Store Connect or the
Play Console.

## 1. Before release day

1. **Tell Bird Platform the country list.** On 2026-11-07, BP listed a "legal check per country" as one of its four conditions for
   new-country users (HANDOFF). Send them the 49 + 19 lists below, and ask whether anything blocks a country.
   - Any country BP names comes off the list.
   - Drafting the letter is the orchestrator's job: it keeps the BP letters.
2. **Upload the new listing text with the 5.10.0 / 3.17.0 submissions.**
   - English: `drafts/<listing>.md`.
   - Other languages: `drafts/localized/<listing>.<locale>.md`.
   - Screenshots: the Dec 7 shoot.
   - **App Store:** the name and subtitle change only with a new version, so they go in with 5.10.0. The promotional text can
     change at any time: use the "until Jan 15" text now and the "from Jan 15" text on Jan 15.
   - **App Store, new localizations to add:**
     - NA: fr-FR, pt-BR.
     - EU: pl, cs, nb (es-MX and fr-CA exist already).
   - **Play, new listings to add:**
     - NA: es-419.
     - EU: es-ES.
     - Replace the old fr listings on NA and EU.

## 2. On release day (after 5.10.0 / 3.17.0 is live)

### App Store Connect → Smart Bird ID (NA) → Pricing and Availability → add these 49 countries or regions
Algeria, Antigua & Barbuda, Argentina, Bahrain, Bangladesh, Barbados, Bolivia, Botswana, British Virgin Islands, Chile, Colombia,
Dominica, Dominican Republic, Ecuador, Egypt, Eswatini, Gambia, Georgia, Grenada, Guinea-Bissau, Guyana, Iraq, Israel, Jordan,
Kuwait, Lebanon, Libya, Mali, Mauritania, Montserrat, Morocco, Namibia, Niger, Oman, Paraguay, Qatar, Saudi Arabia, Senegal,
South Africa, St. Kitts & Nevis, St. Lucia, St. Vincent & Grenadines, Suriname, Trinidad & Tobago, Tunisia, United Arab Emirates,
Uruguay, Venezuela, Zimbabwe.

- Check after saving:
  - NA shows 16 + 49 = **65** countries.
  - EU, AU and IN are unchanged.
  - No country is ticked in two apps.
- **Prices:** let App Store Connect set the local prices from the US price for the new countries. Review the Mexico prices while
  you're there (audit §6).

### Play Console → Smart Bird ID (NA) → Production → Countries / regions → add these 19
Anguilla, Antigua & Barbuda, Bahamas, Barbados, Belize, Bermuda, British Virgin Islands, Cayman Islands, Costa Rica, Dominica,
Grenada, Jamaica, Montserrat, Panama, St. Kitts & Nevis, St. Lucia, St. Vincent & Grenadines, Trinidad & Tobago,
Turks & Caicos Islands.

- If Play doesn't offer one of them, skip it.

### Play Console → UK & Europe (EU), optional
- Montenegro, and Kosovo if Play lists it. EU's iOS app already sells there.
- **Never add them to NA:** NA stays out of every storefront a regional app sells in, on both stores.

### Which build new users get (Bird Platform needs iOS 5.10.0+ / Android 3.17.0+)
Checked 2026-12-02.

**iOS: new downloads get 5.10.0 from release day.**
- Phased release only slows automatic updates. A new download always gets the released version.
- So open the 49 countries **after** 5.10.0 is released, never during review.

**iOS: devices below iOS 17.6 cannot run 5.10.0.**
- The minimum is iOS 17.6 in 5.7.0, 5.9.0 and the 5.10.0 branches (the `SmartBirdIDCorePack` asset pack is 26.0).
- It has been 17.6 since `2edcdce81f` (2025-10-13). Before that it was iOS 16.0, in the 4.x builds.
- **Per Apple's App Store Connect Help, "last compatible version" serves *existing customers* only** (`countries.md` §6). A
  first download in a new country gets 5.10.0 or nothing. The one edge case:
  - the person downloads Smart Bird ID on a newer device on the same Apple Account;
  - then an iPhone on iOS 16 could fetch a **4.x build from 2025**. That build is pre-Bird Platform and talks to NA's regional
    backend.
- The developer can't remove old builds from this. It's rare for new users in new countries, but possible.
- **Tell BP.** Their move tooling should treat a regional NA account created by such a build like any other NA account.

**Android: 3.17.0 at 100% before opening the 19 countries.**
- The minimum is Android 15 (API 35) in every release since July 2025 (`b59647b2c`), 3.16.0 and 3.17.0 included. Phones on
  Android 14 or older get nothing.
- **Staged rollout:** while 3.17.0 is below 100%, Play serves 3.16.0 to people outside the rollout, new users included. So
  either finish the rollout first, or open the countries when it reaches 100%.
- **Retained older bundles:** if an older bundle with a lower minimum is still active in the production release, Play serves it
  to older phones.
  - Check: Play Console → Production → release details → no "Retained" bundles from before July 2025.
  - If there are any, don't retain them.

### Later
- **38 more Play countries** (South America, Africa, the Middle East) open only after the Android world check passes. The list is
  in `countries.md` §5.
- **Asia stays closed to NA on Play**, because the India app sells there on iOS.

## 3. Console checks this week (audit §6)

| Check | Where | Recommended |
|---|---|---|
| AU age rating 16+ (others 13+) | App Store Connect → AU → App Information → Age Rating | Answer the questionnaire the same as NA |
| "Not declared as a trader" (EU consumer law) | App Store Connect → Business / Agreements → Digital Services Act | Declare trader status. A subscription business normally is one; check with your accountant if unsure |
| Academy Pass still listed (and priced above yearly in India and Mexico) | App Store Connect → each app → In-App Purchases | Remove from sale if the app no longer sells it (decided Nov 2: only monthly, yearly and Lifetime are sold). Past buyers keep it |
| No Lifetime on EU | App Store Connect → EU → Subscriptions / In-App Purchases | Check that `com.sobremesa.SmartBirdID.europe.pro.lifetime` is approved and cleared for sale. The EU draft doesn't mention Lifetime until then |
| AU privacy label and accessibility differ from the others | App Store Connect → AU → App Privacy / Accessibility | Make them match NA |
| German IAP display names in English | App Store Connect → EU → each purchase → German localization | Add German names ("Smart Bird ID+ Monatlich", …) |
| A Canadian 5★ review that reads as if written by the app's builder | App Store, NA, Canada reviews | If it came from the team, ask Apple to remove it. Self-reviews break App Review rules |
| Lifetime on Play (product marked "confirm created" in code) | Play Console → each app → Products | Confirm `com.smartbirdid.{na,eu,au}.pro.lifetime` is active |
