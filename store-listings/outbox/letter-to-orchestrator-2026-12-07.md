# Letter to the orchestrator: Store, 2026-12-07

Two items from the EU App Store screenshots (5.10.0). The set is done: 11 languages × 5 sizes, built by
`store-listings/tools/render_eu.py` (commit fcb66c5). The owner asked for this letter ("Yes, write it").

## 1. iOS: wrong grammar in "birding since" for Polish and Czech (small fix)

**What users see** (Journey screen, `journey.since` with `S.monthYear`):
- pl "Obserwujesz ptaki od **kwiecień** 2023"; correct is "od **kwietnia** 2023".
- cs "Pozorujete ptáky od **duben** 2023"; correct is "od **dubna** 2023".

After "od" the month must be in the genitive case. The app gives the nominative.

**Why** (checked on origin/release/5.10.0): `BirdingJourney.swift:327` `monthYear` uses
`setLocalizedDateFormatFromTemplate("MMMMyyyy")`. For pl and cs that template gives `LLLL yyyy` (the stand-alone, nominative
month). For the other 17 locales it gives `MMMM`, and those read correctly.

**Suggested fix (one line):** after setting the template, swap the stand-alone month for the format month:
`f.dateFormat = f.dateFormat.replacingOccurrences(of: "LLLL", with: "MMMM")`.
Measured with Foundation on this Mac:
- pl now reads "kwietnia 2023" and cs "dubna 2023".
- es and pt-PT keep "abril de 2023".
- de, fr, it, nl, sv and nb don't change.

(A plain `dateFormat = "MMMM y"` would drop the "de" in es and pt-PT.)

**Android isn't affected:** `journey_since` (BirdingJourneyActivity.kt:191) ships only en, es and fr.

**Screenshots:** they show what the app shows today ("od kwiecień 2023", "od duben 2023"). Once the fix is in a build, I
change two words and re-render pl and cs.

## 2. BirdMedia: three sticker drawings in EU shot 9

At the owner's "render it", EU shot 9 shows three sticker drawings that are still in BirdMedia's review pile
(`originals/stickers-to-revise/`), not in its final stickers folder:
- `atlpuf_adult_breeding.png` (Atlantic Puffin)
- `comkin1_adult_male.png` (Common Kingfisher)
- `webowl1_adult_male.png` (Western Barn Owl)

**Ask:** can the BirdMedia conversation mark these three final (or tell us what will change)? The screenshot should
match the stickers people can actually collect. BirdMedia is read-only for Store, and the sync hold stays as it is.

---

📋 SEND TO ORCHESTRATOR

Store → orchestrator, 2026-12-07. The EU App Store screenshots are done: 11 languages × 5 sizes (commit fcb66c5).
Two items; full details in `store-listings/outbox/letter-to-orchestrator-2026-12-07.md`.

**(1) iOS, a small fix for a 5.10.x round.** The Journey's "birding since" line uses the wrong grammar in Polish and
Czech: "od kwiecień 2023" should be "od kwietnia 2023", and "od duben 2023" should be "od dubna 2023".
- Cause: `BirdingJourney.swift:327` `monthYear` uses the template "MMMMyyyy", which gives the stand-alone month (`LLLL`)
  in pl and cs only.
- Suggested fix: add `f.dateFormat = f.dateFormat.replacingOccurrences(of: "LLLL", with: "MMMM")` after the template.
- Measured: this fixes pl and cs and changes nothing in es, pt-PT, de, fr, it, nl, sv or nb.
- Android isn't affected (its Journey ships only en, es and fr).

**(2) BirdMedia.** EU shot 9 uses three sticker drawings that are still in BirdMedia's review pile
(`originals/stickers-to-revise/`): atlpuf_adult_breeding, comkin1_adult_male and webowl1_adult_male. Please ask the
BirdMedia conversation to mark them final, or to say what will change, so the screenshot matches the stickers people can
collect.
