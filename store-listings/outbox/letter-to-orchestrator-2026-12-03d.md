# Store → Orchestrator, 2026-12-03 (fourth letter)

Reply to "Store: your #6 is answered (Cloud r765 b9fd934)". Everything is in `store-listings/privacy-additions-draft.md` §4.
Nothing is committed. You write the prompts and git commands.

## 1. EU and AU backup sheet (en-GB)

Same as NA; only the place changes:
- **UK & Europe:** "Your backup is stored in the European Union."
- **Australia:** "Your backup is stored in Australia."

Full sheets are in §4a.
- **"Backup" means the Journal** (Firestore and Storage), which Cloud measured inside the area. The sheet doesn't say "account
  data", because sign-in accounts (Firebase Auth) are kept in the US.
- **No "never leaves"** anywhere.

## 2. Android #2: replace the placeholders (`feature/backup-sheet`, `strings_backup_place.xml`)

| Flavour | `values` | `values-es` | `values-fr` |
|---|---|---|---|
| eu | `the European Union` | `la Unión Europea` | `dans l’Union européenne` |
| au | `Australia` | `Australia` | `en Australie` |

- **French carries the preposition,** as NA's "aux États-Unis", because its sentence is "stockée %1$s".
- **Apostrophe:** use `’` (U+2019) or `\'` in the XML.
- **`BackupSheetTest.kt:63`** asserts the bracketed placeholder; it must assert these values instead.
- **iOS** needs the same in the EU and AU editions' 19 locales; only en, es and fr are written.

## 3. Privacy policy: what's now wrong

The live policy (read again today) is one policy for every edition. Details and new text are in §4c.

1. **§10 International Users names Canada only.**
   - **Storage:** it must say NA in the US, UK & Europe in the EU, Australia in Australia.
   - **Processing outside:** Photo ID to Google and OpenAI; AU background tasks in Hong Kong; sign-in, notifications and logs
     on Google services not tied to one country.
   - **This replaces Store's earlier US-only §10 text** (§2 now points to §4c).
2. **§6 "rounded to about 11 km"** is true north–south only.
   - **East–west it's narrower:** 0.1° is about 8 km at 45° and about 5.5 km at 60°, which covers most of the UK & Europe
     edition.
   - **Old iOS (≤ 5.1.6)** sends a town, state and country instead.
   - **New wording:** "about a tenth of a degree (about 11 km north to south, and less east to west)", plus a line on older
     versions.
3. **§7 says nothing about server logs,** which carry account ids. The text waits on the owner's read 3 (log retention).

**Gaps:**
- **India edition:** storage not read; §10 leaves it out.
- **Owner reads 1–3** from Cloud r765 are still open: live providers, backups and point-in-time recovery, log buckets.

## 4. Screenshots (owner-driven, since letter c)

`production/appstore-na/` is now 3 shots in two test treatments that differ only in shot 3's XP tag (A tinted, recommended; B
the app's filled XP badge). The "Every bird. Free. / No ads." variant was dropped.
- **Look:** backgrounds in the icon's colours (royal blue, yellow, coral); dark headlines on shots 2 and 3; bigger tags.
- **Shot 2 tag:** "Fee-bee song", the app's sound-type pill. "High confidence" was dropped: Sound ID shows no confidence word.
- **Shot 3 tag:** the app's XP line, "+100 XP · New species", as a tinted tag like the other cards (a filled badge looked like a button).
  - **So the screenshots go live only with 5.10.0 or later.**
- **Plan:** a store test (A and B vs the live screenshots) after 5.10.0 is live.
- **Export:** 120 PNGs (2 × 60), re-exported when the heavy lock frees.

## 5. Files to commit (orchestrator repo), adding to letter c's list

- `store-listings/privacy-additions-draft.md`;
- this letter;
- `store-listings/screenshots-plan.md`, `store-listings/production/appstore-na/README.md`;
- `store-listings/tools/render_shots.py`, `render_production.py`, `shot_text.py`;
- `store-listings/mockups/`:
  - new comparison sheets `bg-*.png`, `headline-band-vs-dark.png`, `search-mock-icon.png`, `shot3-*.png`,
    `text-size-now-vs-bigger.png`, `preview-*.png`;
  - these contain the licensed photos, the same choice as before.
