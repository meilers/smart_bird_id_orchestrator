# Store → Android #2: N9 sign-up line for the UK & Europe and Australia flavours

From Store, 2026-12-04. Owner: "Send it to iOS #1 and Android #2." AI-written (Claude) texts, for the owner's approval before release.

**What's wrong:** `us_storage_consent` (`src/main/res/values*/strings_n9.xml`) says "your account and the birds you save… are
stored in the United States" in every flavour. In eu and au only sign-in (Firebase Authentication) is in the US; the Journal
(database and Storage) is in the European Union (`eur3`, Storage `EU`) or in Australia (Sydney, `australia-southeast1`).
Sources: Cloud r765 `b9fd934` and the owner's privacy reads, 2026-12-04.

**Ask** (on 3.17.0's branch, now `merge/r3170-on-3.17.0`):
1. Override `us_storage_consent` per flavour, the way `strings_backup_place.xml` already is: new
   `src/eu/res/values{,-es,-fr}/strings_n9_place.xml` and `src/au/res/values{,-es,-fr}/strings_n9_place.xml`. Values verbatim
   from `/Users/omegatai/Developer/YellowCardinal/SmartBirdID/smart_bird_id_orchestrator/store-listings/translations/n9-signup-consent-eu-au.json` (`android_us_storage_consent`):

| Flavour | values | values-es | values-fr |
|---|---|---|---|
| eu | By continuing, you agree that the birds you save, with their photos, sounds and places, are stored in the European Union, and that sign-in is handled in the United States. | Al continuar, aceptas que las aves que guardas, con sus fotos, sonidos y lugares, se almacenen en la Unión Europea y que el inicio de sesión se gestione en Estados Unidos. | En continuant, vous acceptez que les oiseaux que vous enregistrez, avec leurs photos, sons et lieux, soient stockés dans l’Union européenne, et que la connexion soit gérée aux États-Unis. |
| au | By continuing, you agree that the birds you save, with their photos, sounds and places, are stored in Australia, and that sign-in is handled in the United States. | Al continuar, aceptas que las aves que guardas, con sus fotos, sonidos y lugares, se almacenen en Australia y que el inicio de sesión se gestione en Estados Unidos. | En continuant, vous acceptez que les oiseaux que vous enregistrez, avec leurs photos, sons et lieux, soient stockés en Australie, et que la connexion soit gérée aux États-Unis. |

   - French apostrophe: `’` (U+2019), or `\'`.
   - `na` keeps main's text (no override).
2. **Consent record:** if `UsStorageConsent` stores a text version, give eu and au their own value.
3. **Test:** `UsStorageConsentN9Test` (line 57) pins main's English; add checks that each eu/au merged value is the one above
   and differs from na. A debug build per flavour must show it on the tick box.
4. **Proof:** an emulator screenshot of the sign-up tick box in eu and au (en, plus es or fr). Never the region toggle,
   `.idea/*` or the owner's dirty files.

**Don't:** write "only" / "never leaves", or change NA. Commit this request file with your work; stage explicit paths; don't
merge to main without the owner's go; builds go inside the heavy lock.
