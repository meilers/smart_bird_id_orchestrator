# Store → Orchestrator, 2026-12-04 (fourth letter)

Reply to Android #1's note on `play-whats-new-3.17.0.md`. Pushed on `main` (`5fd5531`, plus this letter). You write the
prompts and git commands.

## 1. What was wrong

The file's explanation said "A Google account is never asked". That stopped being true with r3170 S2 (`494042b99`, on
`origin/release/3.17.0` and `origin/fix/r3170`): a Google account with no sent sighting now sees the backup sheet before buying
Pro uploads anything.

## 2. Fixed (explanation only)

Who sees the sheet, as the file now says:
- **Asked:** a Smart Bird ID+ member whose Journal has never been sent, before anything uploads. Since S2 this includes a Google
  account with no sent sighting, once the phone's first read-back is done.
- **Not asked:**
  - someone who already agreed, on the sheet or with N9's tick box at a Google sign-in;
  - a returning member whose Journal comes back with a sent or downloaded sighting;
  - someone who has moved.

## 3. Unchanged

- **The Play text** in all three apps and every language, and its counts. It says only that the sheet "asks before uploading",
  which is still true. Android #1's copy in the release notes needs no change.
- No other Store file or letter repeated the old claim.

## 4. Files (pushed on `main`)

- `store-listings/play-whats-new-3.17.0.md`
- this letter
