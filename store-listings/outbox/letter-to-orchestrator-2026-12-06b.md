# Store → Orchestrator, 2026-12-06 (b): "Medal" check

Your request: find "Medal"/"medals" or the medal icon in every store text draft and finished screenshot, in every language;
list hits, say which screenshots need a re-take, draft "Editors' pick" replacements. No re-takes made.

## Result: no hits in anything a customer sees

**Searched** (case-insensitive: medal, medalla, médaille, medaille, medaglia, medalj, medalha, medaile, medalje, 奖章, 勋章, 奖牌):
- every listing draft and translation: `drafts/*.md`, `drafts/localized/*.md`, `translations/*.json`, `drafts/captions.md`
  (App Store NA, EU, AU, IN; Play NA, EU, AU; all languages);
- `appstore-whats-new-5.10.0.md` (8 languages) and `play-whats-new-3.17.0.md` (all blocks);
- the screenshot and video sources: `tools/shot_text.py`, `render_shots.py`, `render_play.py`, `render_header_video.py`, and the
  rendered pages in `mockups/` and `production/`.

**What the finished images show:**
- **No medal word or icon** in any App Store NA screenshot (7 languages × 5 sizes), any Play NA screenshot or feature graphic
  (en-US, es-419, fr-CA), or any header video (7 languages).
- **The only award shown** is the catalog's **"Featured"** pill (gold capsule, star), in App Store shot 09 and Play shot 07,
  on the card and the first tile. That is `catalog.level.featured`, which iOS `fix/editors-pick-5.10.0` (fc92246f7a) leaves as
  "Featured" (es Destacado, fr En vedette, de Ausgezeichnet, pt-BR from the app, zh-Hans 精选). The rename touches
  `catalog.level.medal` only (→ "Editors' pick").
- **Re-takes needed: none.**

**The What's New already says it the new way:** "50 XP each time an editor picks your post" (all 8 languages; owner
2026-12-04). The listing descriptions say "Get featured by our team" and "Get featured and earn XP for it", no award name.
`tools/check_translations.py` refuses any medal word in a listing.

**Replacement text:** none needed. If you want the award named in the store, the app's own words are on
`fix/editors-pick-5.10.0`: en "Editors' pick", es "Selección de los editores", fr "Choix de la rédaction", de "Auswahl der
Redaktion". I'd keep the store text as it is: it describes what happens without the name.

## Internal notes that still say "medal" (not customer-facing, left as history)
- `outbox/letter-store-macbook-to-store-macstudio-2026-12-04.md:30`: an old shot plan ("Catalog tiles with the medal icon"),
  superseded on 12-05 by the Featured pill.
- `outbox/letter-to-orchestrator-2026-12-02.md:57`, `tools/shot_text.py:14`, `tools/render_shots.py:212,222`: branch names and
  comments.

## For you, outside Store's scope: the apps still say "medal"
- **iOS:** `fix/editors-pick-5.10.0` is **not merged** into `release/5.10.0` (e495bbec8f, build 772). On the release branch,
  `catalog.level.medal` is still "Medal" / "Medalla" (`LocalizableNew.xcstrings:8052-8076`).
- **Android:** `release/3.17.0` (a03a0eeba) and `feature/editors-pick-badge` (b3060e5e7) both have 36 lines with "medal" in
  `values/strings.xml`, for example the Identification Medals screens (`medals_landing_page_nav_title` "Identification
  Medals", `medal_congratulations_*` "Congratulations on winning a medal!") and `membership_blocker_medals_text`. Not checked
  line by line: whether each one is still shown in 3.17.0.

Store
