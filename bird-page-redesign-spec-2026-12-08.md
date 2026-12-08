# Smart Bird ID: Bird Page Redesign, spec 2026-12-08 (build started 2026-12-08)

The owner approved everything in this spec on 2026-12-08. Do not reopen these decisions. Ask the orchestrator only
if the code makes one impossible.

- **Mocks:** https://claude.ai/artifact/P7BYw36k7z4bcEy43vF1sM. Boards: iPhone, Dark, Full page, Media, Sparse (a
  bird with no photo or sound), iPad.
- **Mock data is sample data.** The counts, photo choices and text in the mocks are made up; they are not values to
  copy into the app.
- **Apps:** iOS and Android, all four regions. One shared design; each platform uses its own native controls.
- **Branch:** the orchestrator assigns the branch and release. No release builds, merges or tags by agents.

## 1. What the page must answer
1. Above the first card: **what bird is this, and do I have it?** Nothing else goes above the first card.
2. Below: hear it, see it, tell it apart, where and when, me and this bird, facts, my yard.

## 2. Page layout, top to bottom
1. **Nav bar:** back, alert bell, share. The tab bar is hidden on the bird page.
2. **Square photo** (full width minus margins, 1:1). Swipe for more photos of the chosen form, with dots.
   - An "i" button in the corner opens the credit: "Photo: {name} · {licence}". Show it on every photo that has a
     credit. An AI image shows the "Illustration" label instead (see 4.1).
3. **Form chips**, each with its sticker (Male / Female / Juvenile, etc.). One row that scrolls sideways; it never
   wraps. Hide the row when the species has only one form.
4. **Name** (large, serif), then a line with the *scientific name* in italics · size.
5. **Two pills:**
   - Life list: "On your list · {count}" with a green check, or "Not on your list" with a dashed circle.
   - Range here, from the H3 range pack at the member's location: for example "Here all year", "Here in {month}",
     "Not here in {month}". **Hide this pill when the app has no location.**
6. **Cards** in this order. **A card with no data is hidden, never shown empty.**
   1. Sounds
   2. Photos and videos
   3. Similar birds
   4. Where and when
   5. You and this bird
   6. Facts
   7. In your yard
7. **Pinned bottom bar:** "Add a sighting" if the bird is on the member's list, "Add to my list" if not (matches the "Not on your list" pill). It
   pre-selects the chosen form.

## 3. The form chip
Changing the chip changes the photo, the photos' order, the sounds, the facts and the colour dots, all on the same
page. It does not open a new page. The chosen form is kept when the member opens the Media page or Add.

## 4. Cards

### 4.1 Photos at the top: where they come from
Use the first source that has a photo for the chosen form:
1. Featured
2. Real app photos (catalog)
3. AI image, labelled **"Illustration"** on the photo. AI images are never Featured or Editors' pick.
4. Sticker
5. "No photo yet" silhouette, plus the Help card (4.9)

### 4.2 Sounds
- **Header:** the form, for example "Male", or "All forms" (see the order below).
- **Rows:** a play/pause button, title, type and length. The waveform shows **only on the row that is playing**.
- **Where sounds come from**, using the first that has sounds:
  1. BirdCore's per-form reference sounds for the chosen form.
  2. Otherwise, the app's existing species sound set (`availableSounds`, about 1,537 species), under the header
     "All forms".
  3. Otherwise, hide the card and show the Help card.
- **A form with no song**, such as a juvenile, shows only its calls. Do not show another form's song under it.
- **Footer:** "Recordings from the community". Free members hear the first few; Smart Bird ID+ hears all.

### 4.3 Photos and videos
- A strip of square photos and videos. **Featured comes first**, with a star; then Editors' picks, then catalog.
- Mix Featured photos and system (catalog) photos in a new random order each visit, so the page feels alive.
  Featured always stays first.
- **Footer:** "All photos and videos · {count}". It opens the Media page. Community items in the Media page need
  Smart Bird ID+.

### 4.4 Similar birds
- Source: BirdCore `species_confusion`, **by species**, the same for every form.
- Each bird shows its photo, its name and a one-line **"How to tell"** taken from the pair's note.
- If the note is missing, show the bird without the line. If the species has no look-alikes, hide the card.

### 4.5 Where and when
- **Habitat:** three sticker-style tiles.
- **Active:** the dawn/dusk line.
- **Range map:** the app's own H3 drawing (`RangeMap.swift` and its Android version), 2:1. Legend: "In {month}" and
  "Other months". Never use BirdMedia's rangemaps PNGs.
- **Dark mode** needs dark colours for the map. Today's map has none, so add them.

### 4.6 You and this bird (sells Smart Bird ID+)
- **On the list:** a few stats, a chart (blurred for free members) and "Alert me when it's near".
- **Not on the list:** "{n} seen near you this week. Not in your sightings yet." plus the alert. Hide the count
  when there is no Community count for the area.
- **One line:** what Smart Bird ID+ adds. No paywall screen opens until the member taps.

### 4.7 Facts
- Shows the form's label.
- Contains the description, Nesting, Family, and "More on Wikipedia".
- Colour dots from BirdCore `form_colors`.

### 4.8 In your yard
Three sticker-style tiles: food, feeder and nest box. If there is no data, hide the card.

### 4.9 Help complete this page (missing media)
- **One card** when the bird has no photo or no sound. It replaces the empty cards.
- **Buttons:** "Add a photo" and "Add a sound". These open Add with the bird and form already chosen.
- **For a free member:** saving the sighting with its photo is free. "Share with the Community" needs Smart Bird ID+.

## 5. Media page (from "All photos and videos" or Sounds)
- **Tabs:** Sounds / Photos / Videos.
- **Form chips** with stickers, as on the bird page. There is no "All" chip. It opens on the form the member came
  from.
- **Sounds:** the "Reference sounds" section. Then the community recordings, where free members get the first few.
- **Community sounds are grouped by type** ("Song", "Calls", and so on, in the reference sounds' order), using
  `soundType` on the catalog sound item (copied from the post when it is added to the catalog; the owner can correct it).
  Recordings with no type go under "Other recordings". Never open each recording to find its type.
- **Photos:** one large square Featured photo, then a grid of that form's photos only. Never show another form's
  photos.
- **Labels:** "Featured" (star) and "Editors' pick". Never "medal" anywhere members can see it. **Gold means awards
  only.**

## 6. iPad and large screens
Two columns:
- **Left (fixed):** the photo, the form chips, the name line, the pills, the colour dots and the Add button.
- **Right:** the cards in the same order, two across. Where and when spans both columns.

The page must adapt when the window changes size, including Split View, Stage Manager and the iPhone Duo; the
layout follows the window, not the device type.

## 7. Rules for every platform
- **Dark mode:** use the app's colour tokens; check every card in dark mode.
- **Dynamic Type / font scale** up to the largest accessibility size. Long names in every language wrap; they are
  never cut off. Test with German and Hindi.
- **VoiceOver / TalkBack:** the photo, chips, pills, play buttons and map need labels. Decorative tiles are hidden
  from them.
- **Analytics:** one tap event per card and per button, with the card name and the form. Use the existing analytics
  wrapper; add no new SDK.
- **Lean app:** no new third-party libraries. Load images lazily. Don't bundle new media.
- **No members' posts** in screenshots, tests or samples. Use made-up data.
- **Strings:** new strings go in the localisation files. AI writes all translations.

## 8. Out of scope for this build
- Look-alikes per form (BirdCore has only per-species data).
- New paywall screens.
- Changing BirdCore or Bird Platform data. Ask the orchestrator if data is missing.

## 9. Done means
- Every mock board is matched on a phone, a large phone and an iPad (Android: phone and tablet), in light and dark
  mode.
- Simulator or emulator screenshots are posted to the orchestrator, using made-up data.
- Unit tests cover the photo and sound fallback order and the hidden-card rules. The full test suite passes for all
  regions.
- No production writes. Branch pushed; the orchestrator gives the owner the merge command.
