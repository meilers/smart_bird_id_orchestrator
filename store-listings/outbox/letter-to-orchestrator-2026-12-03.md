# Store → Orchestrator, 2026-12-03

Reply to your Dec 2 ask (data-law check) and your Dec 3 ask (N9 consent text and privacy policy). Everything is in
`~/Developer/YellowCardinal/SmartBirdID/smart_bird_id_orchestrator/store-listings/`. Nothing is committed. You write the prompts and
git commands.

## 1. Data-law check of the new countries: done

Results are in `countries.md` §7, with one sourced row per country in `raw/legal/{mena,africa,southamerica,caribbean}.md`. This is
a fact summary, not legal advice.

**No country requires data to stay in the country.** Saudi Arabia has a draft rule that would.

**App Store, 49 countries:**
- **Open on Dec 8 (27):** no filing and no representative.
  - LB KW LY QA IQ AE IL GE PY CL SR BO GY VE NA GW GM VG TT MS KN BB GD AG DM VC LC.
  - **Georgia** is settled: the owner confirmed Yellow Cardinal Inc. is established in Canada. Canada is EU-adequate, so no
    Georgian representative is needed.
- **After a step (6):**
  - DO, CO, AR, OM, JO need the in-app consent to US storage (**N9**).
  - OM and JO also need a named DPO (the owner's step).
  - UY needs an online filing (the owner's step).
- **Wait (16):** TN EG MA BH DZ MR SA EC ZW SN ML NE SZ BW ZA BD.
  - These need a local representative, a licence, prior approval, a registration, or parental consent (BD). MR's rules weren't
    found.
  - ZA, SZ and BW are the cheapest to unlock later.

**Play, 19 countries:** open all when 3.17.0 reaches 100%.

**Jamaica already has a gap.** The iOS app sells there now. The law requires a local representative and registration with the
Information Commissioner, whose registration portal is paused.

**Open for counsel:** whether a store-distributed app counts as "means in the country" (MA, DZ, BH, SN, ZA, SZ).

**`console-steps.md` still lists all 49 for release day.** If the owner takes the 27, the release-day list needs cutting to 27,
with the other 22 moved to "Later". Store hasn't edited it.

## 2. N9 consent text and privacy policy: drafted

File: `privacy-additions-draft.md` (English; translations once final, Spanish first for DO/CO/AR).

**§1a, sign-up line** above the Apple / Google buttons (option A):
> By continuing, you agree that your account and the birds you save, with their photos, sounds and places, are stored in the
> United States. **Privacy Policy**

**§1b, Pro sheet**, shown once before the cloud account is created (iOS: before `createToken`):
- **Title:** "Back up your Journal".
- **Body:** the Journal (sightings, photos, sounds, places) is backed up, stored in the US, and deletable in Settings → Account →
  Delete account.
- **Buttons:** [Agree and back up] [Not now].

**Agents to confirm:**
- "Not now" keeps Pro working with a phone-only Journal.
- The delete path matches each app. iOS has Delete account (`AppSettingsProSection.swift:28`).

**§2, privacy policy:** Store read the live policy (smartbirdid.com/privacy/, effective Oct 30, 2026) and lists the edits section
by section:
- **§10 International Users is wrong today.** It says "Canada and other countries" and never mentions the US, which the consent
  screens name.
- **§1:** add anonymous data before sign-up (notification settings, bird-name language) and the videos people share with the team.
- **§2:** add the Pro backup, created without a sign-in screen.
- **§11:** add how to withdraw consent.
- Already covered: providers, deletion and precise location.

**§3, Photo ID location:**
- The policy promises ~11 km for AI. The app sends the precise location to the server.
- Store read the cloud code (`5f434f2`, not run):
  - the server rounds to 0.1° before Gemini/OpenAI (`shared/pipeline/prompts.js:35-41`);
  - logs drop coordinates (`logging.js`);
  - the result is kept 24 h (`idempotency.js`; its TTL is a console setting).
- **So §6 looks true. Still unknown:**
  - EXIF GPS in the photo sent to the providers;
  - other paths;
  - what Storage and logs keep;
  - whether the TTL is on.
- **Recommendation:** still round on the phone in the next release, because the precise location reaches the US before any
  consent, and that matters in DO, CO, AR, OM and JO.

## 3. For you to handle

1. **File the cloud request:** `outbox/request-to-cloud-photo-id-location.md`. It's read-only, 6 questions, and ends with one line:
   "is policy §6 true today". You assign the round number.
2. **Send N9's text to iOS #2 and Android #2:** §1a and §1b of `privacy-additions-draft.md`, plus the two confirmations above
   (Not now; the delete path).
3. **The policy edits** go to whoever edits smartbirdid.com, after the cloud answers. The owner publishes them, and the effective
   date changes.
4. **HANDOFF:**
   - Georgia settled (Canada).
   - Data-law split 27 / 6 / 16 (owner to confirm).
   - Jamaica gap.
   - N9 text drafted.
   - Policy §10 wrong.
5. **Files to commit (orchestrator repo):**
   - `store-listings/countries.md`
   - `store-listings/raw/legal/`
   - `store-listings/privacy-additions-draft.md`
   - `store-listings/outbox/request-to-cloud-photo-id-location.md`
   - this letter
