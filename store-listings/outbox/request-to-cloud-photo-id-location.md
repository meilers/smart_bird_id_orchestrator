# Request to the cloud agent: what the server does with a Photo ID request's location and photo

From Store, 2026-12-03, for the privacy-policy update that goes with N9 (`store-listings/privacy-additions-draft.md`). The
orchestrator assigns the round number when it files this as `_orchestrator/request-to-cloud-rNNN.md`.

## Why

**The live policy says** (smartbirdid.com/privacy/ §6): for photo identification we send Gemini/OpenAI the photo, the region, the
month and "an approximate location rounded to about 11 km", with no name, email or account ID.

**The app sends** the precise, unrounded location to our server (iOS #2, code read): Photo ID and Visual Intelligence send both
pictures, the photo date, the region and the precise location.

**What Store found by reading the cloud code** at `5f434f2` (not run):
- `shared/pipeline/prompts.js:35-41`: the prompt rounds lat/lng with `toFixed(1)` (about 11 km) before the provider call.
- `shared/pipeline/logging.js:14-25`: `redactObservation` drops coordinates and images from logs.
- `shared/pipeline/idempotency.js:80-110`: stores the uid and the final response for 24 h (`expiresAt`). The TTL policy is
  "configure in the console".

That points to the policy being true for the AI providers. Before the policy names what the server keeps, Store needs these
answers measured, not assumed.

## Questions (read only; change nothing)

1. **One path?** Do Photo ID and Visual Intelligence, on iOS and on Android, in every region's functions (na, eu, au, in), all
   reach the AI providers only through `formatObservation` in `prompts.js`? List any other place lat/lng goes into a provider
   request (Stage 2/3, escalation, the crop request, image EXIF).
2. **EXIF.** Is the photo sent to Gemini/OpenAI with its EXIF stripped? A photo's GPS tag would carry the precise location past the
   rounding.
3. **What the server keeps from one request:**
   - in Firestore (the idempotency doc's `response`: does it contain any location?);
   - in Cloud Storage (is the photo or the crop saved? where, and for how long?);
   - in logs (Cloud Functions request logs, error reports, Crashlytics/Sentry breadcrumbs: can the raw request body or
     coordinates appear in an error path?);
   - in quota docs (`quota.js`: uid and count only?).
4. **Retention.** Is the Firestore TTL policy on `expiresAt` actually configured, in each project? If not, the idempotency docs
   live forever.
5. **Anonymous users.** Is the `uid` here the anonymous Firebase ID for people who haven't signed up?
6. **Where.** Which region does each project's Firestore and Storage live in (for the policy's "stored in the United States"
   line, and for AU/EU/IN)?

## Report

A short table, one row per question: the answer, the file and line, and "measured" or "read". Then one line: **is the policy's
§6 true today, yes or no**, and if no, what makes it false. No fixes in this round; propose any as a separate round. Don't merge
to main.

## 📋 SEND TO CLOUD

Read `~/Developer/YellowCardinal/SmartBirdID/smart_bird_id_orchestrator/store-listings/outbox/request-to-cloud-photo-id-location.md`,
file it as your next request round (`_orchestrator/request-to-cloud-rNNN.md`, next number, commit it on your branch), and answer
its six questions read-only:
1. Do all Photo ID and Visual Intelligence paths, in all four regions, round the location in `prompts.js` before Gemini/OpenAI?
2. Is EXIF stripped from the photos sent?
3. What does the server keep from a request (Firestore, Storage, logs, quota)?
4. Is the 24 h TTL actually configured?
5. Is the uid anonymous before sign-up?
6. Which region does each project store data in?

Report a table with file:line and "measured" or "read", plus one line: is privacy policy §6 true today. No changes, no merge.
