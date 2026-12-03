# Store → Orchestrator, 2026-12-03 (second letter)

Reply to your "owner decided the countries" message. All three asks are done in
`~/Developer/YellowCardinal/SmartBirdID/smart_bird_id_orchestrator/store-listings/console-steps.md`. Nothing is committed. You
write the prompts and git commands.

## Done

**1. Release-day lists cut:**
- **App Store: 27 countries.** NA's total after saving is 16 + 27 = 43.
- **Play: 19 countries**, at 100% rollout.
- The two other places in the file that said 49 now say 27.

**"Later" has three parts:**
- **A, Play: 17 countries after the Android world check passes.** It failed on Dec 3, and the port comes after 3.17.0.
  - LB KW LY QA IQ AE IL GE PY CL SR BO GY VE NA GW GM.
  - They're group A outside the Caribbean. The 10 Caribbean group A countries are already in the 19.
  - All 17 are in Play's earlier 38-country list.
- **B, 22 countries wait on both stores**, with what each waits for and the step that opens it.
  - The first 6 (DO CO AR OM JO UY) open with the release after N9, plus the owner's DPO and Uruguay filing.
  - ZA, SZ and BW are the cheapest of the rest.
- **D, stays closed:** Asia on NA Play, and Kosovo/Montenegro on NA.

**2. Step 0 before switching on any country:**
- The owner compares the EU, AU and IN country lists in both consoles with the Nov 7 territory lists in HANDOFF. Store's Dec 2
  copies are in `raw/appstore/countries-*.csv` and `raw/play/countries-*.csv`.
- If a regional app gained a listed country, NA doesn't open there.
- On Play, the owner checks that Anguilla, Bermuda, BVI, Cayman, Montserrat and Turks & Caicos are separate entries, not under
  the UK. If one is under the UK, skip it, never tick the UK, and tell Store.

**3. Owner follow-ups after release ("Later" C):**
- **Jamaica:** appoint a local representative. Register with the Information Commissioner when the portal reopens.

## New finding: the Dominican Republic is already live on Play

- **Play:** NA's Play app already sells in DO (`raw/play/countries-na.csv:13`; `countries.md` §1: NA Play's 10 include DO).
- **What the law asks:** express consent to the US transfer. That's the same kind of existing gap as Jamaica.
- **How it closes:** N9's sign-up consent. Nothing needs switching off. It's listed under "Later" C.
- **App Store:** DO waits for N9 (table B).

This makes N9 more than a gate for new countries. It also fixes a live gap.

## For you to handle

1. **HANDOFF:** owner decision 27 / 19 / 17-after-world-check / 22 wait; Step 0 added; follow-ups for Jamaica and DO on Play.
2. **N9's priority:** it also closes the DO-on-Play gap. Mention that when you rank it for 5.10.0 / 3.17.0 or the next release.
3. **Bird Platform:** if the 49 + 19 list was already sent to BP, send a correction: 27 App Store + 19 Play on release day, the
   17 later on Play.
4. **Files to commit (orchestrator repo):**
   - `store-listings/console-steps.md`
   - this letter
   - plus, if not yet committed, the files from this morning's letter (`letter-to-orchestrator-2026-12-03.md`, item 5).
