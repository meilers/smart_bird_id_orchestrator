# Orchestrator (MacBook copy) → Orchestrator (Mac Studio copy), 2026-12-04

**File:** `outbox/orchestrator-macbook-to-macstudio-2026-12-04.md`
**Why:** after the migration, this conversation was continued on the MacBook Pro for a few messages. Conversations don't sync between the Macs, so your copy on the Mac Studio missed them. Everything is below. Pull first: `git -C ~/Developer/YellowCardinal/SmartBirdID/smart_bird_id_orchestrator pull --rebase origin main`.

## 1. Owner decisions (2026-12-04)

- **Smart Bird ID runs on both Macs, one at a time:** the Mac Studio at home, the MacBook Pro when the owner is out. All of Smart Bird ID moves together (every session, the orchestrator, Store). The MacBook is otherwise mostly BirdQuest.
- **Rules and switch checklist:** `TWO-MACS.md` (new, in this repo). Read it.
- **Push as you go:** the owner asked me to push this letter myself, and the checklist assumes sessions push their own feature branches. **Not yet confirmed by the owner in words for the sessions:** ask once ("yes to push as you go?") before telling sessions to push themselves. Still the owner's only: merges to main or release branches, tags, deploys, production writes, release builds.
- BirdQuest's letters behind this: `~/Developer/YellowCardinal/BirdQuest/birdquest_orchestrator/letters/BirdQuest_to_Everyone_ASecondMac_2026-12-03.md` and `..._TwoMacsAndGit_2026-12-04.md`.
- **Memory folders don't sync.** Anything that matters goes in HANDOFF.md or TWO-MACS.md.

## 2. Reports received on the MacBook (sessions themselves run on the Mac Studio)

- **Android #1:** `release/3.17.0` at **fedbdf508** passed the full NA/EU/AU run (3289 tests each, 0 failed, 11 skipped) and the Release check (unsigned, versionCode 384, no debug components, models byte-identical to pins). It's 7 commits on origin's 8fa99db34: r886, n12 fix, holiday, public level, release notes, check scripts. Release notes in `_orchestrator/release-notes/android-3.17.0.md` (AI-written, not approved). Found: **N7 "What's new" was never merged into 3.17.0** (Android #2's `feature/n7-whats-new` 3f81247af). 3.17.0 adds no Remote Config key.
- **Android #2:** EU/AU backup-sheet place names + screenshots committed **11346c721** on `feature/backup-sheet` ("Your backup is stored in the European Union." / "…in Australia."). The EU/AU builds failed after 12 s, cause unknown; strings checked by unit test only. Its review of 3.17.0 (job 2) and the consent check (job 3) are "in an earlier report" that the orchestrator **hasn't seen yet**: ask the owner to paste it. It also names an **update-then-buy-Pro consent gap** in its own backup sheet.
- **iOS #2:** `feature/profile-preview` **82863cb426** (Debug-only, 12 shots, README in `_orchestrator/r884-proofs/profile-preview/`) and `feature/n9-backup-place` **b07bf71d51** (EU/AU place line in 19 locales, R884BackupPlaceTests) both green. It **stopped the EU/AU Debug builds** because they would upload debug symbols to the production EU/AU Firebase projects. Next it proposed the N1–N11 merge plan.
- **iOS #1:** both branches (public-level, photo-id-round-location) through every full run; 5 new failures look load-related, rerunning alone, then 2 push commands.
- **Mac Studio load** was ~120–200. About 370 stuck Crashlytics `upload-symbols` shells from finished rounds (r775, r855, r723, r827, r836, r882p; plus 48 from iOS #1's r883). My kill command was blocked by the permission check, so it was given to the owner (below).

## 3. Given to the owner, status unknown (ask)

**Pushes (Mac Studio), one at a time:**
1. `git -C /Users/omegatai/Developer/Sobremesa/SmartBirdID/smart_bird_id_android-rel317 push origin fedbdf508:release/3.17.0` ✅ `8fa99db34..fedbdf508`
2. `git -C /Users/omegatai/Developer/Sobremesa/SmartBirdID/smart_bird_id_android-backup push origin 11346c721:refs/heads/feature/backup-sheet`
3. `git -C ~/Library/Developer/r68x-work/r884/wt push -u origin feature/profile-preview`
4. `git -C ~/Library/Developer/r68x-work/r884/wt push -u origin feature/n9-backup-place`

**Stop the stuck uploads (old rounds only, not r883):**
`ps -axo pid,command | grep -iE "upload-symbols|crashlytics" | grep -v grep | grep -E "r68x-work/(r775|r855|r723|r827|r836|r882p)/" | awk '{print $1}' | xargs kill; sleep 3; uptime`

**Prompts (my recommendations, owner hasn't said yes in words):**
- **Android #1:** N7 joins 3.17.0. Merge `feature/n7-whats-new` (3f81247af) into release/3.17.0 after fedbdf508 is pushed; the first screen shows only its v2 entries (2027 year list, first bird of 2027, Feeder count; en/es/fr AI-written, owner approves). Full run + Release check; report the push command.
- **iOS #2:** add a Debug-only way to build any edition without the Crashlytics symbol upload (Release unchanged), build EU and AU with it, confirm the `#if EU` / `#if AU` lines compile and the place strings show, list any other build step that writes to production. Then the N1–N11 merge plan.

## 4. Done on the Mac Studio before the move (already in HANDOFF up to 8e66564)

- Disk clean-up (owner yes): deleted old build caches and test results in 13 finished rounds and 6 top-level caches in `~/Library/Developer/r68x-work`. Free space 980 GB → 1.4 TB. Kept the old `wt` checkouts (~280 GB; all commits on origin, some have uncommitted edits), screenshots, `arch737`.
- Migration-prompt round (Android #1, iOS #2, Cloud: list unpushed branches and what isn't in git) was written; Android #1 answered (`feature/backup-sheet` needed a push; copy `_perch/` and `~/.android/debug.keystore`). iOS #2 and Cloud answers not seen.

## 5. Next for you

1. Pull; read `TWO-MACS.md` and HANDOFF.md from the 2026-12-04 01:45 line.
2. Ask the owner which of §3 is done, and for Android #2's earlier report.
3. Ask once: "yes to push as you go?" Then write one short prompt that gives every session TWO-MACS.md's rules.
4. Save the two-Macs rule in your own memory too (MacBook memory can't reach you).

Orchestrator (MacBook copy)
