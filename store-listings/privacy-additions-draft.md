# Privacy additions: draft (English)

Store, 2026-12-03. For N9 (consent to US storage) and the privacy-policy check (`countries.md` §7).

- **Based on:** what iOS #2 found by reading the code (not run).
- **Compared with the live policy** at smartbirdid.com/privacy/ (effective October 30, 2026), read 2026-12-03.
- **Not legal advice.** Counsel can tighten the wording.
- **The orchestrator** sends the final text to the apps. Translations follow once the English is final; Spanish is needed first, for DO, CO and AR.

---

## 1. In-app consent

### 1a. Sign-up screen: one line above the Apple / Google buttons

> By continuing, you agree that your account and the birds you save, with their photos, sounds and places, are stored in the
> United States. **Privacy Policy**

- "Privacy Policy" links to smartbirdid.com/privacy.
- Tapping Apple or Google counts as agreeing (option A, decided). The phone keeps a record of the date and the text version.

### 1b. Pro: one-time sheet before the cloud account is created

Shown once, before the app creates the Pro cloud account (iOS: before `createToken`). Pro has no sign-in screen, so this sheet is
where the consent happens.

> **Back up your Journal**
>
> Smart Bird ID+ backs up your Journal to the cloud: your sightings, with their photos, sounds and places.
>
> Your backup is stored in the United States. You can delete it any time in Settings → Account → Delete account.
>
> [ **Agree and back up** ]
> [ Not now ]
> Privacy Policy

**Not now** keeps Pro working, with the Journal on the phone only, and the sheet comes back next time from Settings. Each
agent checks this is possible in its own code and says so if it isn't.

- **Delete account:** the path is the one the live policy gives (§11). It exists in iOS (`AppSettingsProSection.swift:28`).
  Each agent confirms the path matches its own app.

---

## 2. Privacy policy: where each addition goes

The live policy already covers a lot:
- precise location (§1);
- photos, videos and sounds (§1, §3);
- Firebase, Mux, Gemini and OpenAI by name (§5, §6);
- Sound ID on the device (§6);
- deletion within 30 days (§7) and the delete path (§11).

What's missing or wrong, section by section:

| Section | Change | New text |
|---|---|---|
| **§1 Information collected automatically** | Add a bullet: what happens before sign-up | "Before you create an account, we store your notification settings, and sometimes your bird-name language, under an anonymous ID that isn't linked to your name or email." |
| **§1 Information you provide** | Add to the user-content bullet: team videos | "…and videos you choose to share with our team (sent without location or account details)." |
| **§2 How We Use Information** | Add a bullet: Pro backup | "Back up your Journal (sightings, photos, sounds and places) if you have Smart Bird ID+. Your Smart Bird ID+ account is created automatically, without a sign-in screen, once you agree." |
| **§6 AI Features** | **Check before changing (see §3 below).** The policy says the location sent is "rounded to about 11 km". The app sends the precise location to our server. | If the server rounds before calling Gemini/OpenAI, add: "Your phone sends the precise location to our server, which rounds it before the AI request." Plus how long the server keeps it. |
| **§10 International Users** | **Wrong today:** it names Canada only. The policy covers every edition, and each stores its data in a different place (Cloud r765, 2026-12-03). **Replaces the earlier US-only text** (see §4c). | See §4c. |
| **§11 Your Choices** | Add: how to withdraw consent | "You can withdraw your agreement to storage outside your country by deleting your account." (Whether the Journal stays on the phone after deletion isn't checked; add it only if the agents confirm.) |
| **Effective date** | Update when published | — |

Nothing needs adding for analytics: §5 already names Firebase.

---

## 3. Gaps to decide

**A. Policy §6 vs the code.**
- The policy promises the location sent for AI is "rounded to about 11 km".
- iOS #2 found the app sends the precise, unrounded location to our server.
- **Store read the cloud code (`5f434f2`, not run):**
  - the server rounds to ~11 km before the AI call (`shared/pipeline/prompts.js:35-41`);
  - logs drop coordinates (`logging.js`);
  - the request store keeps the response for 24 h (`idempotency.js`).
- So §6 looks true. The open questions are photo EXIF, other paths, and what Storage and logs keep. They're sent to the cloud
  agent: `outbox/request-to-cloud-photo-id-location.md`.

**B. Photo ID sends the precise location to the US before any sign-up.** Neither consent in §1 covers that. In DO, CO, AR, OM and
JO, the transfer law applies to it too.

**Recommendation:** round the location on the phone before sending, to the same ~11 km the policy promises. That makes the
policy true end to end and makes the anonymous path much lighter. It's already a next-release candidate. The agents should first
check that Photo ID's location filter still works at that precision.

---

## 4. UK & Europe and Australia editions (Store, 2026-12-03, from Cloud r765 `b9fd934`)

**Where the data is stored** (owner's read-only `describe`, 2026-12-03):
- **UK & Europe:** Firestore `eur3` and Storage `EU`, both multi-region inside the European Union.
- **Australia:** Firestore and Storage in `australia-southeast1` (Sydney).

**Processed outside that area** (Cloud r765; orchestrator: Gemini and OpenAI are both live in EU and AU, owner's read):
- **Photo ID:** the photo, region, month and a location rounded to 0.1° (no account id) go to Gemini (not region-pinned) and
  OpenAI (US).
- **Australia only:** the background functions (pushes, location guards, account clean-ups) and the legacy Photo ID run in
  Hong Kong.
- **Both:** sign-in accounts (Firebase Authentication, kept in the US), push delivery, Remote Config and server logs use Google
  services that aren't tied to a region.

So neither the sheet nor the policy may say the data "never leaves" the EU or Australia. The sheet says only where the backup is
**stored**, which is true; the policy says the rest.

### 4a. The backup sheet (en-GB), same length as NA

Only the place changes. "Backup" here is the Journal (Firestore and Storage), which is stored inside the area; sign-in
accounts aren't part of it, so the sheet doesn't say "account data".

**UK & Europe edition**
> **Back up your Journal**
>
> Smart Bird ID+ backs up your Journal to the cloud: your sightings, with their photos, sounds and places.
>
> Your backup is stored in the European Union. You can delete it any time in Settings → Account → Delete account.
>
> [ **Agree and back up** ] [ Not now ] Privacy Policy

**Australia edition**
> **Back up your Journal**
>
> Smart Bird ID+ backs up your Journal to the cloud: your sightings, with their photos, sounds and places.
>
> Your backup is stored in Australia. You can delete it any time in Settings → Account → Delete account.
>
> [ **Agree and back up** ] [ Not now ] Privacy Policy

- Android's delete path is "Settings → Delete account" (its own string), as on NA.
- The sheet is the same in en-GB and en-US; no "favourite"-type words in it.

### 4b. Android `backup_storage_place` (replaces "[EU/AU storage location: waiting on Cloud]")

The sentence around it: en "Your backup is stored in %1$s.", es "Tu copia de seguridad se almacena en %1$s.", fr "Votre
sauvegarde est stockée %1$s." (French carries the preposition, as NA's "aux États-Unis").

| Flavour | `values` (en) | `values-es` | `values-fr` |
|---|---|---|---|
| eu | `the European Union` | `la Unión Europea` | `dans l’Union européenne` |
| au | `Australia` | `Australia` | `en Australie` |

- Full sentences: "Your backup is stored in the European Union." / "Tu copia de seguridad se almacena en la Unión Europea." /
  "Votre sauvegarde est stockée dans l’Union européenne." and "…in Australia." / "…en Australia." / "…en Australie."
- In XML, write the French apostrophe as `’` (U+2019), not `'`, or escape it as `\'`.
- `BackupSheetTest` (line 63) asserts the bracketed placeholder; it must assert these values instead.

### 4c. Privacy policy: lines now wrong or incomplete

The live policy (smartbirdid.com/privacy/, effective October 30, 2026, read again 2026-12-04) is one policy for every edition.

**Updated 2026-12-04 with the owner's privacy reads:** databases NA United States (`nam5`), UK & Europe European Union (`eur3`),
Australia Sydney, India Mumbai (`asia-south1`); no backups or exports in any project; deleted data is gone from the database
within 1 hour; logs are kept 30 days and aren't stored in one region; AU's background functions run in Hong Kong until January.
**Not yet:** Cloud's answer on the non-regional buckets. Until it comes, nothing here says "stored only in" or "never leaves".

| Section | What's wrong | New text |
|---|---|---|
| **§10 International Users** | Names Canada only. Each edition keeps its databases in its own place, and some processing happens elsewhere. | "Where your information is stored depends on your edition of the app. Our databases are in the United States for the North America edition, in the European Union for the UK & Europe edition, in Australia for the Australia edition, and in India for the India edition. Some processing happens elsewhere: sign-in is handled in the United States; photo identification sends the photo and an approximate location to Google and OpenAI (see section 6); in the Australia edition, notifications, the checks that remove exact locations from posts, account deletion and some requests from the app (such as signing in and older photo identification) are handled in Hong Kong; and notifications and server logs use Google services that aren't stored in one country. We and our service providers may also process information in Canada and other countries where we operate, which may have different data protection laws from yours. When you create an account or start a backup, we ask you to agree to this." |
| **§6 AI Features** | "rounded to about 11 km" is true north–south only. 0.1° is about 8 km east–west at 45° and about 5.5 km at 60° (most of the UK and Europe edition). Old iOS (5.1.6 and earlier) sends a town, state and country instead of coordinates. | Replace with: "…an approximate location, rounded to about a tenth of a degree (about 11 km north to south, and less east to west). Older versions of the app send the nearest town or region instead." The privacy reads add nothing to §6 itself: where these requests run is §10's job (it points back here). |
| **§7 Data Retention** | Says nothing about backups or server logs. Reads: no backups or exports anywhere; deleted data gone from the database within 1 hour; logs kept 30 days. Cloud r765: logs carry account IDs, never photos or coordinates. | Keep the live "erased from our servers within 30 days" (it still holds: the 1 hour is the database only, and Storage files aren't in the reads). Add after it: "We don't keep backups or exports of our databases, so deleted information is gone from them within an hour and can't be restored. Our server logs may include your account ID, but not your photos or locations. They are kept for 30 days." |

**Not changed:** §5 already names Firebase and Google; §6's "no name, email or account ID" is true (Cloud r765).

**Gaps:**
- **India edition:** its database is in Mumbai (read 2026-12-04), and §10 now names it. **But the iOS India edition's
  sign-up line and backup sheet both say "the United States"** (`USStorageConsentStrings.place` falls to `.unitedStates` for IN).
  Its Storage bucket location isn't in the reads, so the India line waits with the non-regional buckets (§4d).
- **iOS:** the EU and AU editions need the same sheet in their 19 locales; only en, es and fr are written here.
- **Owner reads 2–3 done** (2026-12-04): no backups or exports; logs 30 days, not regional. **Still open:** Cloud's answer on the
  non-regional buckets (before any "stored only in").

### 4d. N9 sign-up line, UK & Europe and Australia editions (Store, 2026-12-04)

NA's line ("…your account and the birds you save… are stored in the United States") is wrong in EU and AU: there the Journal
(Firestore and Storage) is stored in the EU or in Australia (Sydney, `australia-southeast1`), and only sign-in (Firebase
Authentication) is in the US (Cloud r765 `b9fd934`, owner's `describe` 2026-12-03). So "your account" comes out and sign-in
gets its own clause.

- **UK & Europe:** "By continuing, you agree that the birds you save, with their photos, sounds and places, are stored in the
  European Union, and that sign-in is handled in the United States."
- **Australia:** "…are stored in Australia, and that sign-in is handled in the United States." It says "Australia", not
  "Sydney", to match the backup sheet ("Your backup is stored in Australia.").
- **Every language:** `translations/n9-signup-consent-eu-au.json`.
  - **iOS:** 19 locales, new keys `consent.signup.line.eu` and `consent.signup.line.au`, beside `consent.pro.body2.eu` / `.au`.
  - **Android:** `us_storage_consent` overridden in `src/eu/res/values{,-es,-fr}/` and `src/au/res/values{,-es,-fr}/`, as
    `strings_backup_place.xml` already is. Android es keeps its NA wording "guardas"; iOS es keeps "guardes".
- AI-written (Claude); **approved by the owner 2026-12-04** (all 19 locales). NA is unchanged.
- **Privacy reads (2026-12-04) confirm it; no word changes.** EU `eur3` and AU Sydney are where the databases are. The line
  says "stored in", never "only" or "never leaves", so it doesn't wait on Cloud's non-regional buckets answer. If that answer
  shows Journal photos or sounds in a bucket outside the area, the line has to change.
- **India (iOS only), sent to iOS #1 2026-12-04** (owner confirmed India's Storage location) (19 locales of the sign-up line and
  the backup-sheet place: `translations/n9-india-signup-backup.json`; request `outbox/request-to-ios1-n9-india-2026-12-04.md`). Was: "By continuing, you agree that the birds you save, with their photos, sounds and
  places, are stored in India, and that sign-in is handled in the United States." Its database is in Mumbai, but its Storage
  location isn't read; it waits for Cloud's bucket answer. Translations follow once it's confirmed.

### 4e. Australia: Hong Kong processing vs the live policy (Store, 2026-12-04)

**Checked:** smartbirdid.com/privacy/ (effective October 30, 2026), read 2026-12-04.
- **Not covered by name.** §10 says only: processed and stored "in Canada and other countries where we or our service
  providers operate". It names no edition, no Australia, no Hong Kong. §4 and §5 name service providers, not places.
- **What runs in Hong Kong** (Cloud `_orchestrator/cloud-2026-12-04-report.md` §2, from the -8 code):
  - only there: 14 push/featured triggers, 6 location and private-field guards (they see a post's exact location before
    stripping it), `continueAccountDeletion` and its queue;
  - also there (both regions): `createToken`, `registerSignInKey`, `identifyBirdWithGemini`, `deleteAccount`.
- **January does not end it.** Cloud's option B moves the 21 background functions to Sydney, but keeps the 4 app-called
  functions in both regions, because installed apps call the Hong Kong URLs. So the policy line has no end date.
- **Line** (in §10, in §4c's text above):
  > In the Australia edition, notifications, the checks that remove exact locations from posts, account deletion and some
  > requests from the app (such as signing in and older photo identification) are handled in Hong Kong.
- **After the January move**, shorten it to: "In the Australia edition, some requests from the app (such as signing in, account
  deletion and older photo identification) are handled in Hong Kong."
- Not legal advice. Australia's privacy rules expect the countries of likely overseas disclosure to be named where practicable;
  counsel decides.

### 4f. Cloud's bucket answer (12-04b, `8d6f433`), 2026-12-04

- **No bucket outside its region holds member data.** They hold function code, build images and old copies of a
  service-account key (all five keys disabled; Cloud recommends deleting them). EU and AU each have an empty US artifacts
  bucket and a 2022 us-central1 source bucket; AU's Hong Kong source bucket and India's `asia.artifacts` hold code only.
- **India's Storage location: in its region, owner confirmed 2026-12-04.** Cloud didn't state it outright: It follows from the list: India's only out-of-region bucket is
  `asia.artifacts`. The owner's `privacy-reads.sh in` output ("Storage buckets: count by location") would confirm it in one
  line.
- **"Stored only in" is now possible for the Journal**, but nothing needs it: the approved lines say "stored in". The policy
  still may not say "never leaves" (sign-in is in the US; AU processing in Hong Kong; Photo ID to Google and OpenAI).
- **§7 line depends on PITR.** Cloud recommends turning on point-in-time recovery (7 days) in all four. If the owner says yes,
  §7's "gone from them within an hour and can't be restored" becomes wrong. Use instead: "We don't keep backups or exports of
  our databases. Deleted information can be recovered for up to 7 days, for safety, and is then gone." Owner's call; the §7
  text above stays until then.


### 4g. Final text (2026-12-04)

Owner: PITR yes (7 days, all four, after 12-23) and the 7-day §7 line. Cloud `0d727cc`: India's photos and sounds are in
`ASIA-SOUTH1` (Mumbai). The ready-to-publish policy with §6, §7 and §10 is `store-listings/privacy-policy-2026-12.md`; it
replaces §4c's texts. The §2 table's other additions (§1, §2, §11) are not in it (not in the owner's scope).
