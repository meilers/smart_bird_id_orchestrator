# Smart Bird ID — NOW

Updated by the Smart Bird ID orchestrator (Mac Studio) at the end of each round.
Last update: 2026-12-08, about 18:15 Montreal time
Status page: https://claude.ai/artifact/SPKu75ocZokC2E9wUm3z6v

## Needs you (Michael)

1. **AU checks:** post the AU step 4 test posts, then run step 5 again from 19:46Z. The AU functions deploy is done and its checks are clean.
2. **Tomorrow morning:** NA install 24-hour report (Cloud needs it before NA "other" on Wednesday).
3. **Award notifications with a photo on a closed Android app:** yes or no to Cloud adding the image on Dec 16 (recommended: yes).
4. **Commit the Bird Platform letters** (12-07, 12-08 next update, 12-08 Featured picks).
5. **Commit the orchestrator:** spec label "Add to my list", HANDOFF lines, this file and the status page.
6. **NA new countries (App Store):** add the 27 in App Store Connect (NA should show 43).
7. **Android 3.17.0 (384):** NA Internal testing with the `## NA` notes blocks only; then "N0 free".
8. **iOS EU, AU and IN 5.10.0:** release each when Apple approves; tag `ios-5.10.0-772` after all four are live.
9. **BirdMedia:** Brazil 488 to decide, Peru 414 to review; the 11 newer bird animations now or with the next batch (recommended: next batch).

## Next release: iOS 5.11.0 / Android 3.18.0 (approved 12-08, submit target ~Dec 15–16)

- Giveaway banner follows a late location (both apps, in main)
- Cardinal stickers show normal adults (iOS)
- iOS hide a sighting (iOS #1)
- Photo credits, hidden until BirdMedia's free-licence photos arrive
- Splash: white in Light, black in Dark; Android shows the bird alone
- Featured launch (iOS #1; Android port done), Pro invite on Android, name search after splits (needs catalog 2026.12)
- Android Community: Featured pill from Bird Platform posts, profile links from notifications, award photos while open (Android #3)
- Debug Feature action so Michael can start featuring now; shown at each region's move (iOS #2; BP import on dev by Dec 11)

## Bird page redesign: approved, building now

- Spec: `smart_bird_id_orchestrator/bird-page-redesign-spec-2026-12-08.md`. Mocks: https://claude.ai/artifact/P7BYw36k7z4bcEy43vF1sM.
- One page with form chips, a square photo with a credit button, the "On your list" and "Here all year" pills, and a floating Add bar ("Add to my list" or "Add a sighting").
- Cards: Sounds, Photos and videos, Similar birds (with "How to tell"), Where and when (H3 map), You and this bird (sells Smart Bird ID+), Facts, In your yard. Empty cards are hidden; one "Help complete this page" card covers missing media.
- Android #1 is building (branch `feature/bird-page-redesign`); iOS #1 starts after its 5.11 work. Shared text keys and tap events are agreed.
- Facts, nesting and colour dots need BirdCore 2026.12; they stay hidden until you decide to pin it. Android hides "Alert me" (no backend there).
- Release not chosen yet.

## Sessions

| Session | Terminal | Now |
|---|---|---|
| iOS #1 | smart-bird-id-ios-b8 | 5.11: Featured launch pushed (cda6d7045d); hide-a-sighting test check waiting for the Mac; then the bird page |
| iOS #2 | smart-bird-id-ios-58 | Debug Feature action (featured + featuredLevelAt), then the India community test log |
| Android #1 | smart-bird-id-android-d0 | Bird page redesign (plan approved); a startup test fix first |
| Android #2 | smart-bird-id-android-6b | Emulator test setup |
| Android #3 | smart-bird-id-android-fe | Community for 3.18 pushed (7d8032335), tests green; screenshots |
| Cloud | smart-bird-id-cloud-f0 | Idle; AU functions deployed and checked |

## Done today

- iOS 5.10.0 submitted on all four apps; NA live. NA Storage rules and the NA install step done.
- AU functions deployed and checked clean; old AU key deleted.
- Editors' pick tag pushed; push wording approved. Cardinal sticker and giveaway fixes merged.
- Christmas release approved (5.11.0 / 3.18.0). White splash chosen.
- Android Community audit done; Android #3's Community work pushed and green.
- Bird page redesign: mocks, decisions, spec; building started. Featured picks field names agreed with Bird Platform.
- BirdMedia: stickers v18 + v19 and compressed animations for 15 birds on the CDN, verified.

## Overdue

- NA B3; EU Firestore rules C1–C5 (OLD ba127268); EU keys D1–D3 (from 12-07).
