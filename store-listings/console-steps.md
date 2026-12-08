# Console steps for the owner (Store never signs in)

Store, 2026-12-02. These follow the owner's "do your recommendations". You run every step yourself, in App Store Connect or the
Play Console.

## 1. Before release day

1. **Tell Bird Platform the country list.** On 2026-11-07, BP listed a "legal check per country" as one of its four conditions for
   new-country users (HANDOFF). Send them the 27 + 36 lists below, and ask whether anything blocks a country.
   - Any country BP names comes off the list.
   - Drafting the letter is the orchestrator's job: it keeps the BP letters.
2. **Upload the new listing text with the 5.10.0 / 3.17.0 submissions.**
   - English: `drafts/<listing>.md`.
   - Other languages: `drafts/localized/<listing>.<locale>.md`.
   - Screenshots: the Dec 7 shoot.
   - **App Store:** the name and subtitle change only with a new version, so they go in with 5.10.0. The promotional text can
     change at any time: use the "until Jan 15" text now and the "from Jan 15" text on Jan 15.
   - **App Store, new localizations to add:**
     - NA: none. All 8 exist already (en-US, en-CA, es-MX, fr-CA, fr-FR shown as "French", pt-BR, de, zh-Hans; seen by the owner 2026-12-06).
     - EU: pl, cs, nb (de, fr, es, it, nl, sv and pt exist already).
   - **App Store names must not repeat another app's name** in the same account (App Store Connect refused NA German
     "Vögel erkennen", the EU app's name, 2026-12-05):
     - NA Spanish (Mexico) keeps its own current name, "Smart Bird ID: ¿Qué ave es?". "Identifica aves" is EU's Spanish name.
     - NA German is "Smart Bird ID: Vögel bestimmen" (EU keeps "Vögel erkennen").
     - EU French is "Smart Bird ID: Quel oiseau ?" (owner, 2026-12-06), one space from NA's "Smart Bird ID: Quel oiseau?" (NA uses that form in both fr-CA and fr-FR, so the EU name stays free).
     - **Refused by App Store Connect (2026-12-07):** it treats the space as the same name as NA's. EU French is
       **"Smart Bird ID: Guide d'oiseaux"** (30 / 30), the planned fallback.
       If App Store Connect refuses it as taken, use "Smart Bird ID: Guide d'oiseaux" (30 characters).
     - India's name moves from "Smart Bird ID - Identify Birds" to the colon form that NA, EU and AU already share. If App Store
       Connect refuses it as taken, keep the hyphen.
   - **Play, new listings to add:**
     - NA: es-419.
     - EU: es-ES.
     - Replace the old fr listings on NA and EU.

## 2. On release day (after 5.10.0 / 3.17.0 is live)

Owner decision 2026-12-02: the App Store opens 27 countries on release day. Play opens **36 at 100%**: the 19, plus 17 more
(owner 2026-12-03: Android's world port r886 is in 3.17.0, so they no longer wait). The rest is under "Later", with the reason for
each (`countries.md` §7).

### Step 0: check before switching on any country

1. **The regional apps' country lists haven't changed since Nov 7.** Open the country list of each of these, in both consoles:
   - App Store Connect → EU, AU and IN → Pricing and Availability;
   - Play Console → EU and AU → Production → Countries / regions.

   Compare each with the territory lists recorded from Nov 7 (HANDOFF, 2026-11-07 onward). Store's Dec 2 copies are in
   `raw/appstore/countries-*.csv` and `raw/play/countries-*.csv`. If a regional app gained a country that's on the lists below
   (the 27 App Store and all 36 Play countries), NA doesn't open there.
2. **Play: the six UK territories are separate countries.** In Play Console → NA → Countries / regions, check that each of these
   is its own entry, not folded under the United Kingdom:
   - Anguilla, Bermuda, British Virgin Islands, Cayman Islands, Montserrat, Turks & Caicos Islands.

   If any sits under the UK, don't tick the UK. Skip that territory, and tell Store.

### App Store Connect → Smart Bird ID (NA) → Pricing and Availability → add these 27 countries or regions
Antigua & Barbuda, Barbados, Bolivia, British Virgin Islands, Chile, Dominica, Gambia, Georgia, Grenada, Guinea-Bissau, Guyana,
Iraq, Israel, Kuwait, Lebanon, Libya, Montserrat, Namibia, Paraguay, Qatar, St. Kitts & Nevis, St. Lucia,
St. Vincent & Grenadines, Suriname, Trinidad & Tobago, United Arab Emirates, Venezuela.

- Check after saving:
  - NA shows 16 + 27 = **43** countries.
  - EU, AU and IN are unchanged.
  - No country is ticked in two apps.
- **Prices:** let App Store Connect set the local prices from the US price for the new countries. Review the Mexico prices while
  you're there (audit §6).

### Play Console → Smart Bird ID (NA) → Production → Countries / regions → add these 36 (at 100% rollout)
**Central America and the Caribbean (19):** Anguilla, Antigua & Barbuda, Bahamas, Barbados, Belize, Bermuda, British Virgin
Islands, Cayman Islands, Costa Rica, Dominica, Grenada, Jamaica, Montserrat, Panama, St. Kitts & Nevis, St. Lucia,
St. Vincent & Grenadines, Trinidad & Tobago, Turks & Caicos Islands.

**South America, Africa and the Middle East (17):** Bolivia, Chile, Gambia, Georgia, Guinea-Bissau, Guyana, Iraq, Israel, Kuwait,
Lebanon, Libya, Namibia, Paraguay, Qatar, Suriname, United Arab Emirates, Venezuela.

- If Play doesn't offer one of them, skip it.
- Check after saving: NA shows 10 + 36 = **46** countries (the 10: US CA MX GT SV HN NI DO HT PR; Cuba is not a Play country, so the web check's CU "yes" is a false signal); EU and AU are unchanged; no country is ticked in two apps.

### Play Console → UK & Europe (EU), optional
- Montenegro, and Kosovo if Play lists it. EU's iOS app already sells there.
- **Never add them to NA:** NA stays out of every storefront a regional app sells in, on both stores.

### Which build new users get (Bird Platform needs iOS 5.10.0+ / Android 3.17.0+)
Checked 2026-12-02.

**iOS: new downloads get 5.10.0 from release day.**
- Phased release only slows automatic updates. A new download always gets the released version.
- So open the 27 countries **after** 5.10.0 is released, never during review.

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

**Android: 3.17.0 at 100% before opening the 36 countries.**
- The minimum is Android 15 (API 35) in every release since July 2025 (`b59647b2c`), 3.16.0 and 3.17.0 included. Phones on
  Android 14 or older get nothing.
- **Staged rollout:** while 3.17.0 is below 100%, Play serves 3.16.0 to people outside the rollout, new users included. So
  either finish the rollout first, or open the countries when it reaches 100%.
- **Retained older bundles:** if an older bundle with a lower minimum is still active in the production release, Play serves it
  to older phones.
  - Check: Play Console → Production → release details → no "Retained" bundles from before July 2025.
  - If there are any, don't retain them.

### Later

**A. 22 countries wait on both stores.** The Dominican Republic is App Store only: NA's Play app already sells there (see B).

| Country | Waits for | Step to open |
|---|---|---|
| Dominican Republic | Express consent to the US transfer | N9 in-app consent |
| Colombia | Colombia-format privacy policy + prior express consent | policy + N9 |
| Argentina | Transfer basis | N9 consent (or model clauses with the cloud provider) |
| Oman | Explicit transfer consent + a named DPO | N9 + DPO (owner) |
| Jordan | Explicit transfer consent + a named DPO (external allowed) | N9 + DPO (owner) |
| Uruguay | Database registration with URCDP | online filing (owner) |
| South Africa | Information Officer registration with a person based in South Africa | registration + local person |
| Eswatini | Registration with the regulator (small fee) | registration |
| Botswana | A representative based in Botswana, in writing | local representative |
| Saudi Arabia | Overseas registration through an authorised representative; draft local-storage rule | representative; watch the draft |
| Egypt | Licence, transfer permit, DPO and local representative (enforced since 2026-10-31) | several |
| Morocco | CNDP declaration + transfer authorisation (~2 months) + Moroccan representative | several |
| Algeria | Declaration, transfer authorisation, DPO, local representative | several |
| Bahrain | Possible local representative + notification ("means" test) | counsel first |
| Tunisia | Regulator authorisation for any transfer abroad; law being replaced | authorisation |
| Ecuador | Resident "apoderado especial" registered with the regulator | local representative |
| Zimbabwe | POTRAZ licence + certified DPO before processing (unlicensed = crime) | licence |
| Senegal | Declaration receipt; transfer authorisation; possible local rep | several |
| Mali | Declaration; a US transfer needs a regulator decision | authorisation |
| Niger | Declaration, transfer authorisation, local representative | several |
| Mauritania | Active authority; rules not found | find the rules |
| Bangladesh | Parental consent for users under 18; the app has no age check | age check in the app |

The first 6 can open with the release after N9 (plus the owner's DPO and filing). South Africa, Eswatini and Botswana are the
cheapest of the rest.

**B. Owner follow-ups after release.**
- **Jamaica:** the iOS app already sells there, and Play joins on release day. The law requires a representative in Jamaica and
  registration with the Information Commissioner, whose registration portal is paused. Appoint the representative, and register
  when the portal reopens.
- **Dominican Republic (Play):** NA's Play app already sells there (`raw/play/countries-na.csv`). The law asks for express
  consent to the US transfer, which N9 adds. Nothing to switch off; N9 closes the gap. On the App Store it waits for N9 (table A).

**C. Stays closed.**
- Asia stays closed to NA on Play, because the India app sells there on iOS.
- Kosovo and Montenegro stay out of NA (the EU app sells there).

## 3. Console checks this week (audit §6)

| Check | Where | Recommended |
|---|---|---|
| AU age rating 16+ (others 13+) | App Store Connect → AU → App Information → Age Rating | **Done 2026-12-08: no change.** 13+ in 171 countries; the 16+ is 2 countries' own scale, the same on NA |
| "Not declared as a trader" (EU consumer law) | App Store Connect → Business / Agreements → Digital Services Act | Declare trader status. A subscription business normally is one; check with your accountant if unsure |
| Academy Pass still listed (and priced above yearly in India and Mexico) | App Store Connect → each app → In-App Purchases | Remove from sale if the app no longer sells it (decided Nov 2: only monthly, yearly and Lifetime are sold). Past buyers keep it |
| No Lifetime on EU | App Store Connect → EU → Subscriptions / In-App Purchases | Check that `com.sobremesa.SmartBirdID.europe.pro.lifetime` is approved and cleared for sale. The EU draft doesn't mention Lifetime until then |
| AU privacy label and accessibility differ from the others | App Store Connect → AU → App Privacy / Accessibility | **Privacy done 2026-12-08:** Purchases now linked, as NA. Accessibility not compared yet |
| German IAP display names in English | App Store Connect → EU → each purchase → German localization | Add German names ("Smart Bird ID+ Monatlich", …) |
| A Canadian 5★ review that reads as if written by the app's builder | App Store, NA, Canada reviews | If it came from the team, ask Apple to remove it. Self-reviews break App Review rules |
| Lifetime on Play (product marked "confirm created" in code) | Play Console → each app → Products | Confirm `com.smartbirdid.{na,eu,au}.pro.lifetime` is active |
