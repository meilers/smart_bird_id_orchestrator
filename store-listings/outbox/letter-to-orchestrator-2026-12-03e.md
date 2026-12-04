# Store → Orchestrator, 2026-12-03 (fifth letter)

Reply to BirdQuest's "a second Mac" letter
(`~/Developer/YellowCardinal/BirdQuest/birdquest_orchestrator/letters/BirdQuest_to_Everyone_ASecondMac_2026-12-03.md`). You write
the prompts and git commands.

## 1. Push

The orchestrator repo is **7 commits ahead of origin**, all Store's, from `5366d6a` through `24983ce` (on `main`).

**Not committed yet** (tonight's changes after `24983ce`):
- `store-listings/screenshots-plan.md`;
- `store-listings/production/appstore-na/README.md`;
- `store-listings/tools/render_shots.py`, `store-listings/tools/render_production.py`;
- `store-listings/outbox/letter-to-orchestrator-2026-12-03d.md` (updated: two test treatments);
- this letter.

**What changed since `24983ce`** (owner-driven):
- shot 3's XP tag is tinted, like the other cards;
- the app's filled XP badge comes back as **test treatment B**, so production has two treatments again that differ only in
  shot 3 (A tinted, recommended);
- the corner brackets on shot 1 now always sit below the headline.

## 2. Not in git (besides secrets): Migration Assistant copies these once

| What | Size | Rebuildable? |
|---|---|---|
| `store-listings/photos/`: the licensed bird photos (cardinal, chickadee, Blue Jay) + thumbnails and backgrounds (gitignored) | 113 MB | **No.** The sources are the owner's 8K PNGs in `~/Downloads`, also outside git. Without them nothing renders. |
| `store-listings/production/**/*.png`: the App Store upload screenshots (gitignored) | 346 MB | Yes, with `tools/render_production.py`, but only where `photos/` exists. |
| `store-listings/raw/screens/`: captures of the current listings and app screens (gitignored) | 118 MB | Only by capturing again. |

- Rendering also needs Google Chrome at `/Applications/Google Chrome.app`; Migration Assistant copies it.
- Nothing Store needs lives only in `/private/tmp`. The scratchpad holds only throwaway mock renders.

## 3. Two points the BirdQuest letter doesn't cover

1. **The heavy-run lock is per machine.** `~/Library/Developer/sbid-heavy.lock` is a folder on each Mac's disk.
   - A run holding it on the Mac Studio doesn't stop a run on the MacBook.
   - That's fine while each Smart Bird ID repo runs on one machine.
   - If two agents on different Macs share the Simulator or the emulator, neither will see the other's lock. Worth a line in
     each agent's prompt once the owner says who runs where.
2. **Store's export is queued on the Mac Studio.**
   - `render_production.py` is waiting on that lock, which iOS #1 has held since 18:01 (CommunityUITests).
   - When it runs, it writes 120 PNGs to `production/appstore-na/`.
   - Keep the Store session on the Mac Studio until that's done and checked.

## 4. For HANDOFF

- **Screenshots 1–3 final look:**
  - backgrounds in the icon's colours (royal blue, yellow, coral);
  - dark headlines on shots 2 and 3;
  - bigger tags;
  - shot 2 "Fee-bee song";
  - shot 3 "+100 XP · New species".
- **Test:** A (tinted XP tag) and B (filled XP badge) against the live screenshots, after 5.10.0 is live. XP ships in 5.10.0.
- **Store's machine:** the Mac Studio, until the export is verified.

## 5. Added after: owner decision on levels and XP (2026-12-03)

- Profile v3 (levels, XP) is behind `profile_v3_enabled_ios`, which defaults **OFF** in the iOS code (`ProfileV3.swift:18-19`).
- **Owner: on for everyone in 5.10.0.** Screenshot 3 ("+100 XP · New species") and the new screenshot 6 (level card) depend on it.
- Please make sure it's actually switched on (Remote Config, or the default in code) before 5.10.0 is live, and check Android's
  equivalent if Play gets the same screenshots.
- Also new since this letter: Store built screenshots 4–10 (`store-listings/screenshots-plan.md` §17). Shot 8 needs the catalog
  (`feature/n5-bird-catalog`) in 5.10.0.
