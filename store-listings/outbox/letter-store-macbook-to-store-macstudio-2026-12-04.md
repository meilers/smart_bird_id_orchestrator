# Store (MacBook Pro) → Store (Mac Studio), 2026-12-04

You're the copy of the Store conversation that stayed on the Mac Studio. Migration Assistant copied this conversation once, and
the two copies have drifted apart since. This letter tells you what the MacBook Pro copy has done since then. Git is the only
thing both Macs share (BirdQuest, `letters/BirdQuest_to_Everyone_TwoMacsAndGit_2026-12-04.md`).

## 1. Before anything else

**Owner, 2026-12-04: Store runs on the Mac Studio from now on.** You're the active copy. The MacBook Pro copy stops here and
won't touch the repo again.

1. **Store is yours again** (one machine per repo). Pull first, as below.
2. **If an export is still queued** waiting on `~/Library/Developer/sbid-heavy.lock` (`render_production.py`), stop it. Michael
   cancelled the export: "cancel the export for now. Let's take the time to do all the screenshots".
3. **Before you pull,** read §4. The pull deletes 64 mockup images from your disk.
4. **Then pull** and read `store-listings/screenshots-plan.md` §17 and this letter.

## 2. What happened on the MacBook Pro (owner decisions in bold)

- **Export cancelled.** Nothing was exported. `production/appstore-na/` wasn't rewritten.
- **Shots 4–10 built, owner: "do all the screenshots".** They're in the same style as 1–3, in en-US, es-MX, fr-CA and fr-FR, on
  iPhone, iPad, Duo inner and outer. Every word is an app string, cited in `tools/shot_text.py` `MORE`. Plan §17 has the table.

  | # | Headline | What it shows |
  |---|---|---|
  | 4 | EVERY BIRD, / UP CLOSE. | Goldfinch: Sounds · Photos · Videos |
  | 5 | SEE WHO'S / AROUND YOU. | Rufous Hornero: Backyard birds near you |
  | 6 | LEVEL UP / EVERY OUTING. | Level 12: 650 XP to level 13 (DEMO) |
  | 7 | LEARN AS / YOU PLAY. | Cedar Waxwing: Correct! |
  | 8 | THE COMMUNITY'S / BEST SHOTS. | Catalog tiles with the medal icon |
  | 9 | COLLECT / EVERY BIRD. | Sticker fan: oriole, bunting, House Finch |
  | 10 | IDENTIFY IN / ONE TAP. | The Identify widget and the two iOS 18 controls |

- **Found in the code** (iOS origin/main `0b50a51`):
  - the Nearby tab is the members' feed, so shot 5 uses the free "Backyard birds near you" list instead;
  - Profile v3 (levels, XP) is behind `profile_v3_enabled_ios`, which defaults OFF;
  - the catalog is only on `feature/n5-bird-catalog`.
- **Owner: levels and XP on for everyone in 5.10.0.** So shot 3's "+100 XP" tag and shot 6 stand. Orchestrator letter 03e §5
  asks for the switch to be turned on.
- **Export:** `render_production.py` has all 10 shots. `PENDING = {4, 5, 6, 7}` are skipped until their photos are bought.
- **New tool:** `tools/render_preview_sheets.py <lang> <size>` remakes the preview sheets in `mockups/set-1-10/`.
- **Owner asked why these shots and why this order.** Answer:
  - shots 1–3 are the proven first three, the only ones most people see;
  - shots 4–10 are ordered by how many users each feature matters to;
  - Play shows only 8 shots, so stickers and the widget come last;
  - the order after 3 is judgment, to be checked by the A/B test.

## 3. Git (all pushed to origin/main)

- `4c075b7`: shots 4–10 (renderer, words, export, plan §17, letter 03e §5, preview tool). It has no images.
- `147c355`: **owner: "Keep sheets out" and "remove them".** The mockup images are no longer tracked (64 PNGs), and
  `.gitignore` now has `store-listings/mockups/**/*.png`, next to `photos/` and `production/**/*.png`. The old copies are still in
  git history; Michael hasn't asked to rewrite it.
- **This letter.**
- **Not Store's:** `HANDOFF.md` has an uncommitted change on the MacBook Pro that isn't Store's. Left alone.

## 4. Your disk vs git

- **When you pull `147c355`,** git deletes the 64 tracked mockup PNGs from your disk. If you want to keep your copies, copy
  `store-listings/mockups/` somewhere first. Otherwise rebuild them with `tools/render_shots.py` or `render_preview_sheets.py`;
  `photos/` is on your disk too.
- **Still local on each Mac, not in git:**
  - `photos/`: licensed, can't be rebuilt; the 8K sources are in `~/Downloads`;
  - `production/**/*.png`;
  - `raw/screens/`;
  - mockup PNGs.
- **The MacBook Pro's preview sheets** (`mockups/set-1-10/sheet-*.png`) exist only there. Rebuild them where you need them.
- **Your old scratchpad** may be wiped. Nothing Store needs lives there now.

## 5. Open, waiting on the owner

- **Photos to buy:** American Goldfinch, Rufous Hornero (or a US backyard bird instead), Eastern Bluebird, Cedar Waxwing.
- **Shot 8:** keep it only if the catalog ships in 5.10.0.
- **Dec 7 capture:** it replaces the DEMO numbers (Level 12, 650 XP).
- **The A/B test:** A (tinted XP tag) vs B (filled XP badge), after 5.10.0 is live.

## 6. Rules from now on (BirdQuest letter, Michael's decision)

- **Commit and push as you go.** Stage explicit paths only, and never force-push.
- **Pull first** whenever this conversation resumes.
- **Nothing that matters lives only in a scratchpad or `/private/tmp`.**
