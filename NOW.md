# Smart Bird ID — NOW

Updated by the Smart Bird ID orchestrator (Mac Studio) at the end of each round.
Last update: 2026-12-08

## Needs you (Michael)

1. **NA Storage rules, step 5:** the app check on the NA App Store build (sighting with photo, share, edit notes,
   unshare, profile photo). Rules are live as 7fa85993…; rollback = OLD ed9bc813….
2. **NA createToken install step:** after step 5 passes (Remote Config, Server tab).
3. **Android 3.17.0 (384):** upload NA to Internal testing, pasting only the `## NA` notes blocks; then say "N0 free"
   for the device check.
4. **AU functions + old AU key:** due today, from tag cloud-2026-12-moved-regions-8.
5. **iOS EU, AU and IN 5.10.0:** release each one when Apple approves it; tag `ios-5.10.0-772` after all four are live.

## Sessions

| Session | Terminal | Now | Next |
|---|---|---|---|
| iOS #1 | smart-bird-id-ios-b8 | Working: giveaway banner shows the region's hoodie once the location arrives (fix/giveaway-region-late-location) | Review, then merge for the next update |
| iOS #2 | smart-bird-id-ios-58 | Idle | — |
| Android #1 | smart-bird-id-android-d0 | Idle (3.17.0 steps fixed, 801daf866) | Help with the 3.17.0 release if needed |
| Android #2 | smart-bird-id-android-6b | Working: sharded emulator device tests (tools/sharded-emulators) | Report time and test counts |
| Cloud | smart-bird-id-cloud-f0 | Working: Editors' pick push text, tag command, plan update | Tag for Michael before EU Wed |

## Done today

- iOS 5.10.0 (772) submitted on all four apps; NA live on the App Store.
- iOS main = release/5.10.0 (0fcc95ed90); Android main = release/3.17.0 (c830642a5).
- Android 384 NA, EU and AU built and signed.
- NA Storage rules published from cloud-2026-12-moved-regions-8; live = tag file ("same").
- Michael: yes to the Editors' pick push wording; it ships with EU Wed, India Sat, NA 12-16, and AU's next deploy.
- Michael: emulators are OK for Android tests (N0 stays for Play installs).
- Android 3.17.0 release steps fixed: per-region notes, current EU/AU check (801daf866).

## Overdue

- NA B3; EU Firestore rules C1–C5 (OLD ba127268); EU keys D1–D3 (from 12-07).
