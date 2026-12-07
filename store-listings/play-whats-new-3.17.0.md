# Google Play "What's new": Smart Bird ID 3.17.0 (384), with the backup sheet

Store, 2026-12-04, for the owner. **Written by AI (Claude); approved by the owner 2026-12-04 (es and fr included). Android #1 copies it into the release notes.** Based on the Android repo's
`_orchestrator/release-notes/android-3.17.0.md` at `origin/merge/r3170-on-3.17.0` (20e0e15d9). Paste each block into
Play's "Release notes" box. Limit 500 characters; counted as Python `len()` of the block, line breaks included (the same
way as the release notes, which give NA fr-CA 494).

**What changed from the release notes**
- **New line, all three apps, every language, under the "Waiting to send" line.** The backup sheet's own words: its title
  `backup_sheet_title` (en "Back up your Journal", es "Haz una copia de seguridad de tu Diario", fr "Sauvegardez votre
  Journal") and "Smart Bird ID+", the plan named in its body. Who sees it (3.17.0 with r3170 S2, `494042b99`): a Smart Bird ID+
  member whose Journal has never been sent, before anything uploads. **Since S2 this includes a Google account** with no sent
  sighting (for example one that buys Pro), once this phone's first read-back is done. Not asked: someone who already agreed
  (the sheet, or N9's tick box at a Google sign-in), whose Journal holds a sent or downloaded sighting (a returning member), or
  who has moved. The Play line is unchanged: it says only that the sheet asks before uploading.
- **NA only, to fit under 500.** Shortening one line was not enough in any NA language (fr-CA would still be about 30 over),
  so two changes:
  1. The year-list line drops "this year's species, your first bird" (the next line is about the first bird).
  2. "Bug fixes and improvements" is removed.
- **EU and AU:** only the new line; nothing else changes.

**2026-12-07: Editors' pick line added (orchestrator: Medal is "Editors' pick" in 3.17.0). Approved by the owner 2026-12-07.**
- New line in every block, after the bird-name line: en "50 XP per Editors' pick.", fr "50 XP par Choix de la rédaction.",
  es "50 XP por Selección de los editores." Words: Android `community_award_editors_pick` (feature/editors-pick-badge,
  b3060e5e7); 50 = `ProfileV3Rules.XP_MEDAL` on release/3.17.0 (a03a0eeba).
- **Needs `feature/editors-pick-badge` merged into `release/3.17.0`**: orchestrator, 2026-12-07: being merged today (not yet
  on origin when this was written).
- To fit 500: the two Smart Bird ID+ lines are one line; es "cuenta y guarda todo de una vez", "con meta opcional",
  "sin enviar"; fr "« En attente d’envoi » avant l’envoi".
- Now: NA en 483, fr-CA 486, fr-FR 487, es-ES 500, es-419 500; EU and AU en 462, fr-CA 479, fr-FR 477, es 489.

**Characters, 2026-12-04** (before → after): NA en-US 473 → 474; NA en-GB 473 → 474; NA en-AU 473 → 474; NA fr-CA 494 → 491; NA fr-FR 493 → 492; NA es-ES 483 → 494; NA es-419 483 → 494; EU and AU en-US 389 → 453; EU and AU en-GB 389 → 453; EU and AU en-AU 389 → 453; EU and AU fr-CA 413 → 484; EU and AU fr-FR 411 → 482; EU and AU es-ES 406 → 483; EU and AU es-419 406 → 483.

## NA

<en-US> <!-- 483 characters -->
• Your 2027 year list on your Profile, with an optional goal.
• From Jan 1: celebrate and share your first bird of 2027.
• Feeder count: tap + in your Journal, count your feeder birds, save them all at once.
• Tap a bird's name on a post to see the form that was seen.
• 50 XP per Editors' pick.
• Smart Bird ID+: unsent sightings say "Waiting to send"; "Back up your Journal" asks before uploading.
• Travelling? Lists, Sound ID and Bird of the day follow you outside North America.
</en-US>

<en-GB> <!-- 483 characters -->
• Your 2027 year list on your Profile, with an optional goal.
• From 1 Jan: celebrate and share your first bird of 2027.
• Feeder count: tap + in your Journal, count your feeder birds, save them all at once.
• Tap a bird's name on a post to see the form that was seen.
• 50 XP per Editors' pick.
• Smart Bird ID+: unsent sightings say "Waiting to send"; "Back up your Journal" asks before uploading.
• Travelling? Lists, Sound ID and Bird of the day follow you outside North America.
</en-GB>

<en-AU> <!-- 483 characters -->
• Your 2027 year list on your Profile, with an optional goal.
• From 1 Jan: celebrate and share your first bird of 2027.
• Feeder count: tap + in your Journal, count your feeder birds, save them all at once.
• Tap a bird's name on a post to see the form that was seen.
• 50 XP per Editors' pick.
• Smart Bird ID+: unsent sightings say "Waiting to send"; "Back up your Journal" asks before uploading.
• Travelling? Lists, Sound ID and Bird of the day follow you outside North America.
</en-AU>

<fr-CA> <!-- 486 characters -->
• Liste de l’année 2027 au Profil, avec un objectif.
• Dès le 1er janv. : partagez votre premier oiseau de 2027.
• Comptage à la mangeoire : + dans le Journal, comptez et enregistrez d’un coup.
• Le nom d’un oiseau dans une publication ouvre la forme observée.
• 50 XP par Choix de la rédaction.
• Smart Bird ID+ : « En attente d’envoi » avant l’envoi ; « Sauvegardez votre Journal » demande votre accord.
• En voyage? Listes, Sound ID et Oiseau du jour suivent hors d’Amérique du Nord.
</fr-CA>

<fr-FR> <!-- 487 characters -->
• Liste de l’année 2027 au Profil, avec un objectif.
• Dès le 1er janv. : partagez votre premier oiseau de 2027.
• Comptage à la mangeoire : + dans le Journal, comptez et enregistrez d’un coup.
• Le nom d’un oiseau dans une publication ouvre la forme observée.
• 50 XP par Choix de la rédaction.
• Smart Bird ID+ : « En attente d’envoi » avant l’envoi ; « Sauvegardez votre Journal » demande votre accord.
• En voyage ? Listes, Sound ID et Oiseau du jour suivent hors d’Amérique du Nord.
</fr-FR>

<es-ES> <!-- 500 characters -->
• Tu lista del año 2027 en tu Perfil, con meta opcional.
• Desde el 1 de enero: comparte tu primera ave de 2027.
• Conteo en el comedero: toca + en tu Diario, cuenta y guarda todo de una vez.
• El nombre de un ave en una publicación abre la forma observada.
• 50 XP por Selección de los editores.
• Smart Bird ID+: «Pendiente de envío» en avistamientos sin enviar; «Haz una copia de seguridad de tu Diario» pide tu permiso.
• ¿De viaje? Listas, Sound ID y Ave del día te siguen fuera de Norteamérica.
</es-ES>

<es-419> <!-- 500 characters -->
• Tu lista del año 2027 en tu Perfil, con meta opcional.
• Desde el 1 de enero: comparte tu primera ave de 2027.
• Conteo en el comedero: toca + en tu Diario, cuenta y guarda todo de una vez.
• El nombre de un ave en una publicación abre la forma observada.
• 50 XP por Selección de los editores.
• Smart Bird ID+: "Pendiente de envío" en avistamientos sin enviar; "Haz una copia de seguridad de tu Diario" pide tu permiso.
• ¿De viaje? Listas, Sound ID y Ave del día te siguen fuera de Norteamérica.
</es-419>

## EU and AU

<en-US> <!-- 462 characters -->
• Your 2027 year list on your Profile: this year's species, your first bird, an optional goal.
• From Jan 1: celebrate and share your first bird of 2027.
• Feeder count: tap + in your Journal, count your feeder birds, save them all at once.
• Tap a bird's name on a post to see the form that was seen.
• 50 XP per Editors' pick.
• Smart Bird ID+: unsent sightings say "Waiting to send"; "Back up your Journal" asks before uploading.
• Bug fixes and improvements.
</en-US>

<en-GB> <!-- 462 characters -->
• Your 2027 year list on your Profile: this year's species, your first bird, an optional goal.
• From 1 Jan: celebrate and share your first bird of 2027.
• Feeder count: tap + in your Journal, count your feeder birds, save them all at once.
• Tap a bird's name on a post to see the form that was seen.
• 50 XP per Editors' pick.
• Smart Bird ID+: unsent sightings say "Waiting to send"; "Back up your Journal" asks before uploading.
• Bug fixes and improvements.
</en-GB>

<en-AU> <!-- 462 characters -->
• Your 2027 year list on your Profile: this year's species, your first bird, an optional goal.
• From 1 Jan: celebrate and share your first bird of 2027.
• Feeder count: tap + in your Journal, count your feeder birds, save them all at once.
• Tap a bird's name on a post to see the form that was seen.
• 50 XP per Editors' pick.
• Smart Bird ID+: unsent sightings say "Waiting to send"; "Back up your Journal" asks before uploading.
• Bug fixes and improvements.
</en-AU>

<fr-CA> <!-- 479 characters -->
• Liste de l’année 2027 au Profil : espèces de l’année, premier oiseau, un objectif.
• Dès le 1er janv. : partagez votre premier oiseau de 2027.
• Comptage à la mangeoire : + dans le Journal, comptez et enregistrez d’un coup.
• Le nom d’un oiseau dans une publication ouvre la forme observée.
• 50 XP par Choix de la rédaction.
• Smart Bird ID+ : « En attente d’envoi » avant l’envoi ; « Sauvegardez votre Journal » demande votre accord.
• Corrections de bogues et améliorations.
</fr-CA>

<fr-FR> <!-- 477 characters -->
• Liste de l’année 2027 au Profil : espèces de l’année, premier oiseau, un objectif.
• Dès le 1er janv. : partagez votre premier oiseau de 2027.
• Comptage à la mangeoire : + dans le Journal, comptez et enregistrez d’un coup.
• Le nom d’un oiseau dans une publication ouvre la forme observée.
• 50 XP par Choix de la rédaction.
• Smart Bird ID+ : « En attente d’envoi » avant l’envoi ; « Sauvegardez votre Journal » demande votre accord.
• Corrections de bugs et améliorations.
</fr-FR>

<es-ES> <!-- 489 characters -->
• Tu lista del año 2027 en tu Perfil: especies del año, tu primera ave y meta opcional.
• Desde el 1 de enero: comparte tu primera ave de 2027.
• Conteo en el comedero: toca + en tu Diario, cuenta y guarda todo de una vez.
• El nombre de un ave en una publicación abre la forma observada.
• 50 XP por Selección de los editores.
• Smart Bird ID+: «Pendiente de envío» en avistamientos sin enviar; «Haz una copia de seguridad de tu Diario» pide tu permiso.
• Corrección de errores y mejoras.
</es-ES>

<es-419> <!-- 489 characters -->
• Tu lista del año 2027 en tu Perfil: especies del año, tu primera ave y meta opcional.
• Desde el 1 de enero: comparte tu primera ave de 2027.
• Conteo en el comedero: toca + en tu Diario, cuenta y guarda todo de una vez.
• El nombre de un ave en una publicación abre la forma observada.
• 50 XP por Selección de los editores.
• Smart Bird ID+: "Pendiente de envío" en avistamientos sin enviar; "Haz una copia de seguridad de tu Diario" pide tu permiso.
• Corrección de errores y mejoras.
</es-419>
