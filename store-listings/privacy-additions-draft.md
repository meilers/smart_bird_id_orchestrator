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
| **§10 International Users** | **Wrong today:** it names Canada only. Data is stored in the United States. | "Your information is stored in the United States on Google Cloud (Firebase), and may be processed in Canada and other countries where we or our providers operate. When you create an account or start a backup, we ask you to agree to this." |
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
