# Smart Bird ID on two Macs

Owner's decision, 2026-12-04: Smart Bird ID runs on the **Mac Studio at home** and on the **MacBook Pro when the owner is out**. Only git is shared between them: conversations, memory folders, `/private/tmp` and scratchpads are not.

## Rules

1. **All of Smart Bird ID is on one Mac at a time:** every session, the orchestrator and Store together. The owner says which.
2. **Push as you go.** Each session pushes its own feature branch after each finished part, and never ends a turn with commits only on the disk. On a rejected push: `git pull --rebase`, then push again. Never force-push.
3. **Still the owner's only:** merges to main or release branches, tags, deploys, production writes (Remote Config, rules, data), and release builds and archives.
4. **The heavy-run lock** (`~/Library/Developer/sbid-heavy.lock`) is per Mac. That's fine, because everything runs on the same Mac.
5. **Nothing needed lives in `/private/tmp` or a scratchpad.** Anything that matters across sessions goes in the repo (HANDOFF.md, docs), not only in a memory folder.

## Leaving a Mac

1. Every session commits and pushes its branch, and says "pushed, clean" with its head.
2. The orchestrator commits and pushes HANDOFF.md.
3. Store pushes `store-listings/`.
4. Anything not in git that changed since the last switch is copied by hand: Android `_perch/` models, `store-listings/photos/`, `production/` screenshots, `~/.android/debug.keystore`.

## Which Mac am I on?

Never trust a conversation's memory for this: Migration Assistant copied the Mac Studio's conversations to the MacBook Pro, so a resumed session can believe it's on the wrong Mac. Check:

```bash
scutil --get ComputerName   # "MacBook Pro" or the Mac Studio's name
```

Each Mac also has a `~/.claude/CLAUDE.md` (not in git) that names it. The MacBook Pro's was written 2026-12-06; the Mac Studio's still needs to be created there.

## Arriving on a Mac

0. Confirm which Mac this is (above).
1. In each repo **and each worktree a session uses**: `git fetch`, then `git pull --rebase`. A worktree that has local changes or commits not on origin is a stale copy from the other Mac: stop and report it, never reset it.
2. The owner pastes a catch-up line into each session: "You're on the <Mac> now. Pull first, then read your notes."
3. The orchestrator reads HANDOFF.md from its last line.

## Not in git (copied once by Migration Assistant on 2026-12-03/04)

- Android `_perch/` (the embedder model can't be regenerated) and `~/.android/debug.keystore`.
- `store-listings/photos/` (licensed, 113 MB, not rebuildable without the owner's originals), `store-listings/production/**/*.png`, `store-listings/raw/screens/`.
- iOS build 737 archives (`~/Library/Developer/r68x-work/arch737`).
- Keychain keys and `_uids` files: never copied through git or chat.
