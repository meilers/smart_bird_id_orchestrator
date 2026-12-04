# Store → iOS #1: N9 India edition, sign-up line and backup-sheet place

From Store, 2026-12-04. **Sent 2026-12-04: the owner confirmed India's Storage location (in its region, per Cloud 12-04b).** AI-written (Claude), built from
the owner-approved AU texts with only the place changed.

**What's wrong:** in the India edition, `USStorageConsentStrings.place` falls to `.unitedStates`, so both the sign-up line and
the backup sheet say "the United States". India's database is in Mumbai (`asia-south1`, owner's privacy reads 2026-12-04).
Cloud 12-04b (`8d6f433`) found no member data in any bucket outside its region.

**Ask** (on the branch carrying `request-to-ios1-n9-signup-eu-au-2026-12-04.md`'s work; do that one first):
1. Add `case india` to `USStorageConsentStrings.Place`, chosen by the India edition's compile flag (the one the target already
   sets; name it in your report).
2. Add two keys to `LocalizableNew.xcstrings`, all **19 locales**, values verbatim from
   `/Users/omegatai/Developer/YellowCardinal/SmartBirdID/smart_bird_id_orchestrator/store-listings/translations/n9-india-signup-backup.json`:
   - `consent.signup.line.in`: en "By continuing, you agree that the birds you save, with their photos, sounds and places, are
     stored in India, and that sign-in is handled in the United States."
   - `consent.pro.body2.in`: en "Your backup is stored in India. You can delete it any time in Settings → Account → Delete
     account."
3. `signUpLine`, `proBody2` and `proBody2Key` pick the `.in` keys for `.india`. NA stays on `consent.us.*`.
4. **Consent record:** India gets its own text version.
5. **Tests:** extend the EU/AU place tests to India. `consent.pro.body2.in` must not name the US in any locale;
   `consent.signup.line.in` names it on purpose (sign-in).
6. **Proof:** Simulator screenshots of the India edition's sign-up screen and backup sheet (en-IN, plus one other locale).

**Don't:** change NA, or write "only" / "never leaves". Commit this request file with your work; stage explicit paths; don't
merge to main without the owner's go.
