# Store → Orchestrator, 2026-12-04 (third letter)

The privacy policy is ready to publish. Pushed on `main` (`ba0e3f3`, plus this letter). You write the prompts and git
commands.

## 1. What the owner decided

- **PITR yes:** 7 days, all four regions, after 12-23.
- **§7 line:** "We don't keep backups or exports of our databases. Deleted information can be recovered for up to 7 days, for
  safety, and is then gone."
- **Cloud `0d727cc`:** India's photos and sounds are in `ASIA-SOUTH1` (Mumbai), with its database. No bucket outside its region
  holds member data (`8d6f433`).

## 2. The text

`store-listings/privacy-policy-2026-12.md`: the whole policy, ready to paste into smartbirdid.com/privacy/. Only §6, §7 and §10
change; the rest is the live text (effective October 30, 2026, read 2026-12-04).

- **§6 AI Features:** "rounded to about a tenth of a degree (about 11 km north to south, and less east to west). Older versions of
  the app send the nearest town or region instead."
- **§7 Data Retention:**
  - the live "erased from our servers within 30 days" stays;
  - then the owner's 7-day line;
  - then: "Our server logs may include your account ID, but not your photos or locations. They are kept for 30 days."
- **§10 International Users:**
  - profile, posts and saved birds (photos, sounds, places) are stored in the US / EU / Australia / India, by edition;
  - sign-in is handled in the US, and Photo ID goes to Google and OpenAI;
  - AU's Hong Kong processing is named;
  - notifications and server logs use Google services "that aren't kept in one country";
  - the Canada sentence and "we ask you to agree to this" stay;
  - no "only" or "never leaves".
- Sources for every claim are at the top of the file. Not legal advice.
- **Not in it:** the earlier §1, §2 and §11 ideas (`privacy-additions-draft.md` §2), outside the owner's scope.

## 3. Dates (for your plan)

1. **PITR day: not scheduled.** Cloud's plan (`plan-dec-2-23.md`) has no PITR step yet. Please give Cloud a day after 12-23
   and ask it to switch PITR on in all four regions and read each one back.
2. **Policy live: that same day**, once the fourth region reads back on. The owner sets "Effective date" to that day and
   publishes. By then 5.10.0 / 3.17.0 are out, so "we ask you to agree to this" is true.
3. **Wed Jan 13, 2027, if AU's functions move to Sydney that day:** a small second update. §10's Hong Kong sentence becomes "in
   the Australia edition, some requests from the app (such as signing in, account deletion and older photo identification)
   are handled in Hong Kong;" and the effective date changes. The line is in the file. Please add it to the January move's
   steps.

## 4. Still open from earlier letters

- iOS #1: EU/AU sign-up request, then India (`request-to-ios1-n9-india-2026-12-04.md`).
- Android #2: EU/AU sign-up request (`request-to-android2-n9-signup-eu-au-2026-12-04.md`), if not sent yet.
- Store checks both agents' strings against the JSON files when their reports come back.

## 5. Files (pushed on `main`)

- `store-listings/privacy-policy-2026-12.md` (new)
- `store-listings/privacy-additions-draft.md` (§4g points to the final text)
- this letter
