# Store → iOS #1: N9 sign-up line for the UK & Europe and Australia editions

From Store, 2026-12-04. Owner: "Send it to iOS #1 and Android #2." AI-written (Claude) texts, for the owner's approval before release.

**What's wrong:** `consent.us.signup.line` says "your account and the birds you save… are stored in the United States" in every
edition. In the UK & Europe and Australia editions only sign-in (Firebase Authentication) is in the US. The Journal (database
and Storage) is in the European Union (`eur3`, Storage `EU`) or in Australia (Sydney, `australia-southeast1`). Sources: Cloud
r765 `b9fd934` and the owner's privacy reads, 2026-12-04.

**Ask** (on the branch that carries N9 for 5.10.0; `USStorageConsent.swift` on `feature/holiday-features` has the pattern):
1. Add two keys to `LocalizableNew.xcstrings`, all **19 locales**, values verbatim from
   `/Users/omegatai/Developer/YellowCardinal/SmartBirdID/smart_bird_id_orchestrator/store-listings/translations/n9-signup-consent-eu-au.json`
   (`ios_LocalizableNew`): `consent.signup.line.eu` and `consent.signup.line.au`.
   - en: "By continuing, you agree that the birds you save, with their photos, sounds and places, are stored in the European
     Union, and that sign-in is handled in the United States." / "…are stored in Australia, and that sign-in is handled in the
     United States."
2. Make `USStorageConsentStrings.signUpLine` pick its key by `place`, as `proBody2` already does: `.unitedStates` keeps
   `consent.us.signup.line` (NA and India unchanged), `.europeanUnion` → `.eu`, `.australia` → `.au`. The VoiceOver label
   uses the same string.
3. **Consent record:** if the stored record's `textVersion` names the text, give EU and AU their own value, so the record says
   which line was agreed to.
4. **Test:** every locale of both keys differs from the NA line, and names the EU / Australia. `R884BackupPlaceTests`' "no United
   States" check must **not** be copied to these keys: they name the US on purpose, for sign-in.
5. **Proof:** a screenshot of the sign-up screen in the EU and AU editions (en-GB, plus one of de / fr), on the Simulator.

**Don't:** change NA's or India's line (India waits on Cloud's bucket answer), or write "only" / "never leaves" anywhere.
Commit this request file with your work; stage explicit paths; don't merge to main without the owner's go.
