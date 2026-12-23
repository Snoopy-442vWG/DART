# DART Changelog

## v1.1.1 — 2026-12-23

### Diagrams

- **Larger text for VR kneeboards.** Z-Sled, Pop-up and Side Profile text is about 70% larger so the cards can be read on a DCS kneeboard in a VR headset.
  - **Z-Sled:** data text 21 → 36 px, title 30 → 46 px. The ladder is slightly shorter and the bottom table rows taller to make room; table labels drop their trailing colons so two-value cells (QTY/INT, MILS/IPP) stay legible.
  - **Pop-up (direct and indirect):** data text 28 → 48 px, title 40 → 68 px. PUP, ACTION and angle labels repositioned clear of the flight path. PD / APEX / PICKLE are now a small table under an "ALTITUDES (MSL)" heading (the one-line `PD : 1673' MSL` form no longer fit). Mirrored right-offset cards keep left-to-right reading order.
  - **Side Profile:** redesigned. The trajectory drawing now carries waypoint names and the climb / dive angles only; the numbers moved to a large-print table under it (POINT · DIST (NM) · AGL · MSL in red · G in blue) with a run-in / target footer. Indirect pops drop the ACTION row and the card shortens. The card is now 1200 px wide and close to square, so its text holds up on a portrait kneeboard. In the DART window the card uses a wide layout instead: the drawing across the top and the waypoint table turned sideways underneath (one column per waypoint), sized to fill the right pane without scrolling the default window. Pop-out, Download Side Profile PNG and the INCLUDE DIAGRAMS zip always use the square kneeboard layout.

### Fixes

- **Overlay drag no longer stutters.** Dragging the Saved Profiles / FAQ / About overlays now moves them with a CSS transform coalesced to one update per animation frame instead of rewriting left/top on every mouse event.

## v1.1.0 — 2026-12-11

Big-ish feature release that absorbs every item the v1.0.2 queue was accumulating — night mode, G-loading, multi-profile CSV, INCLUDE DIAGRAMS zip bundle, the Saved → JAFDTC MinAlt / TOF fix, the explicit DSMS Profile FUZE select with invalid-fuzing warnings, hover tooltips on sled abbreviations, UI polish, and About dialog updates — enough of a jump to warrant the minor-version bump rather than another patch tag. Pushed to both `main` and `442-vWG-1.0.0` so the stable ship branch now carries the same code the development branch has.

### Saved Profiles

- **Click-to-load.** Clicking a profile row in Saved Profiles now reloads every form field back to what it was when the profile was saved (munition, delivery type, entry, dive, airspeed, quantity, SEM, run-in, floor override, target elevation, ammo, fuze settings, CBU HOF / SPIN, LGB laser / timer). The Saved Profiles overlay closes on load and a toast confirms which profile was loaded. Profiles saved before this release (no snapshot) stay in the list with a muted hover and show a one-line note on click explaining they need to be deleted and re-saved to enable loading.
- **Multi-profile CSV export.** Each row in Saved Profiles has a checkbox; the new **Export Selected (CSV)** button in the overlay footer produces a one-row-per-profile mission card with munition, dive, type, entry, altitudes (BASE / TRACK / RELEASE / RECOVERY / ABORT MSL + MIN ALT AGL), speeds, MILS / IHP / IPP, AOD / IAA, DTOF / MTOF, H/T, XW, SEM, fuze, stick length, pop distances / time, and G loading at each pop waypoint. Opens directly in Excel / Google Sheets / Numbers. UTF-8 with BOM for Excel on Windows. Legacy v1.0.1 profiles (no snapshot) have their checkbox disabled and are skipped with a note.
- **INCLUDE DIAGRAMS** checkbox in the Saved Profiles footer, between Export Selected and Export to JAFDTC. When ticked, **BOTH** export buttons bundle their payload into a distinctly named `.zip`: **Export to JAFDTC** produces `DART_EXPORT_JAFDTC_DDMMMYY.zip` (e.g. `DART_EXPORT_JAFDTC_11DEC26.zip`) with a Z-sled / Pop-up / Side Profile PNG for every saved profile (gun, rocket and APKWS included even though they do not land in the .jafdtc itself), and **Export Selected (CSV)** produces `DART_CSV_Export_DDMMMYY.zip` with the same PNG set for every ticked profile alongside `DART_profiles.csv`. Useful for building a mission brief where every planned attack has its kneeboard diagrams attached alongside the DSMS import or the mission card. Also reorganises the footer: Close and Delete All sit on the left, the two export buttons on the right.
- **Saved Profiles → JAFDTC now exports MinAlt / DesTOF / HDTOF / LDTOF / MinTOF.** The previous Saved Profiles → JAFDTC path (plain JSON and the Include Diagrams ZIP alike) wrote every CustomProfile with empty TOF and MinAlt fields, so the import landed in JAFDTC with Min Alt, Desired TOF, High-Drag TOF and Low-Drag TOF all showing `--`. Saved profiles now re-apply their snapshot to the solver before the entry is built, so each CustomProfile ships with its MinAlt, the right TOF bucket for the munition / release type (DesTOF for the low-drag family, HDTOF for retard-fuzed MK-82 Air / BDU-50HD releases, LDTOF for those same bombs released low-drag), MinTOF where DART computes one, and the real DeliveryMode / AutoLase / Fuze / HOF / SPIN / RippleQty / RippleFt the pilot saved. The working-profile card on the main screen is captured and restored around the export so your current sled isn't disturbed. Legacy v1.0.1 rows without a snapshot still fall back to the jet-defaults builder.
- **MK-82 Air / BDU-50HD LALD now routes to LDTOF, not HDTOF.** The munition-to-TOF mapping used to short-circuit the Air bombs to HDTOF for every release type; a low-drag release (LALD, DB, HADB, HARB) now correctly populates LDTOF and leaves HDTOF empty, matching the JAFDTC Air bomb UI where HD TOF and LD TOF are separate fuze-mode fields.
- **MinAlt is no longer skipped when DART's solve is 800 ft.** The old "skip when default" guard assumed JAFDTC would show the 800 ft bomb default anyway; in practice its MunitionSettings.MinAlt default is empty and the UI shows `--` when nothing is written, so skipping left the pilot looking at a blank. MinAlt now writes whenever DART has a non-zero number.
- **Saved toast.** The "Save Profile" button now shows a brief green ✓ toast at the top of the window confirming "Saved profile: X" instead of silently updating the count. (Same toast surface the PNG downloads have used all along; cleaned up so profile saves don't read "Saving: Saved profile: X" any more.)

### Diagrams

- **Night-kneeboard mode.** Toolbar button `Night: Off` / `Night: On` toggles an inverted-colour variant of the Z-Sled / Pop-up / Side Profile cards (and their PNG downloads and pop-out windows) for use on night sorties. Implemented as a CSS `filter: invert(1) hue-rotate(180deg)` on the SVGs so the red TARGET marker stays red; black lines go to white on black. Form fields stay in their normal day colors (green edit fields need to be readable for planning accuracy). Choice persists in localStorage across launches.
- **G loading at each pop waypoint.** Side-profile card now shows a bold blue G reading beneath each waypoint block (ACTION, PUP, PDP, APEX, RA, MRA). PUP and PDP G come from the arc-design G (nPop = 3.0 per 476 TTP §5.7.6.1); ACTION is 1.5 G for an indirect pop's offset turn / 1.0 G for a direct pop; APEX and RA are 1.0 G (unloaded crest and unloaded pickle); MRA is 4.0 G per the CLM / TLT SEM definition. Useful for pilots trying to stay within parameters at tip-in.
- **Hover tooltips on sled abbreviations.** Hovering any labelled field on the Z-Sled, Pop-up or Side Profile diagram now shows a native tooltip expanding the acronym (AOD, IHP, IPP, ITP, IAA, SEM, MTOF, DTOF, MIN ALT, FUZE, QTY/INT, H/T, MILS/IPP, XW, PUP, ACTION, PDP, PD, APEX, PICKLE, RA, MRA). Same mechanism as the form-field tooltips added in v1.0.1, but attached as SVG `<title>` children on each `<text>` element so the tooltip works inside the inline SVG.

### Weapon Configuration

- **New DSMS Profile FUZE select (N/T · N · T).** Explicit dropdown in the WEAPON CONFIGURATION card for the DSMS Profile Control page FUZE setting (OSB 7 in the sim), replacing the implicit well-based mapping where a Plugged nose or tail would derive the profile arming end. The DSMS exposes this choice for every A-10C bomb class the sim supports — GP low-drag (MK-82LD, MK-84LD, BDU-50LD), high-drag (MK-82AIR, BDU-50HD), cluster (CBU-87, CBU-97), LGB (GBU-10, GBU-12, BDU-50LGB), and practice (BDU-33) — so DART shows the select for every entry in the munition list with `cat === 'bombs'` and hides it for the gun, unguided rockets, APKWS and Mavericks (which carry no DSMS fuze field). Defaults to N/T for every bomb except the MK-82 Air family, where DART auto-picks per the manual rule on p.649 that NOSE = low drag (ballute locked) and TAIL/N-T = high drag: LAHD release → N/T, everything else (LALD, DB, HADB, HARB, VLD) → N. The pilot can always override. JAFDTC `FuzeOption` export now reads straight off this dropdown (N/T=0, N=1, T=2); the physical nose/tail well dropdowns keep their job as the hardware inventory (arm / function delays, DSU-33 airburst detection).
- **Invalid-fuzing warnings.** FUZE field borders yellow with a one-line tooltip whenever the sim would show `INVALID FUZING` on the HUD for the current combination (manual p.470). Four cases, all live-validated as munition / release type / tail-well / arming change: CBU-87 or CBU-97 with TAIL-only (would dud the submunition dispense per the IFG CBU-87 abort notes); MK-82 Air or BDU-50HD with NOSE on a LAHD release (needs TAIL or N/T for ballute deployment); MK-82 Air or BDU-50HD with TAIL or N/T on a non-LAHD release (low-drag releases need NOSE); and MK-82LD / MK-84LD / GBU-10 / GBU-12 / BDU-50LD / BDU-50LGB with TAIL only and FMU-139 in the tail well (FMU-139 LD does not support tail-only arming).
- **MK-82 Air / BDU-50HD drag-mode routing now keys off the FUZE select.** The TOF-bucket decision (which of HDTOF vs LDTOF a JAFDTC export populates for the Air family) used to key off release type alone; it now keys off the new FUZE select because the fuze arming choice is what the jet actually acts on. NOSE → LDTOF; TAIL or N/T → HDTOF. Release type still drives the auto-default, so the common planning case (pick LAHD → ship with HDTOF filled, pick LALD → ship with LDTOF filled) works untouched.
- **Z-Sled FUZE readout.** The sled's FUZE label now mirrors the Profile select (N/T, N, or T) instead of a fixed `NT`. The airburst suffix `(A)` is still added when a DSU-33 is in the nose well AND the nose is in the arming path, so Night sorties can still tell at a glance whether the pilot picked an airburst.

### Update flow

- **Update check now throttled to once every 24 hours.** The launch-time GitHub Releases API call used to run on every launch, so a pilot restarting DART through a planning session could burn through GitHub's unauthenticated 60-requests-per-hour rate limit and start seeing "Could not reach GitHub" on otherwise healthy internet. The latest-release verdict (tag, URL, release body) is now cached in `localStorage` for 24 h, keyed on the installed DART version so a release bump invalidates any prior entry. Failed fetches are never cached, so a temporary outage triggers a retry on the next launch rather than poisoning the badge for a day.
- **Launch modal when a new version is detected.** On the first launch after a new release ships, DART now opens a one-shot modal showing the new version tag, the version currently installed, and a "What's new" preview built from the GitHub release body (lightweight markdown cleanup — `**bold**`, `## headings`, `` `code` `` and `- bullets` all normalised). Footer has a **Download Now** button (opens the release page in the user's default browser) and a **Later** button; both buttons, along with the X close and backdrop click, record the dismissal in `localStorage` so the modal does not re-pop for the same tag. The persistent yellow badge in the toolbar and the About dialog line both remain available afterwards for when the pilot is ready to download. A newer release automatically re-arms the modal; dismissal is tag-pinned, not time-pinned.

### UI / cosmetic

- **About dialog links JAFDTC to the 442 vWG fork.** The "Plan delivery parameters…" line in the About panel now spells out the target as "JAFDTC (442 vWG)" and the text links to [`github.com/Snoopy-442vWG/JAFDTC`](https://github.com/Snoopy-442vWG/JAFDTC), so new users can find the correct fork from the About panel instead of the upstream 51st-vFW repo.
- **Version chip in the toolbar is now black bold.** The upper-right version chip (`v1.1.0`, `v1.1.1`, …) used to inherit the light-blue tone from the title-bar `.sub` class and faded into the blue gradient header; it now renders as bold black for a readable contrast across the gradient.
- **Zoom-out background.** Ctrl-- in DART (WebView2 zoom-out) used to expose a `#f0f0f0` strip around the laid-out body because the `<html>` element's default background showed through. `<html>` is now explicitly `var(--silver)` to match the body, so zooming out is seamless.
- **About dialog credits Claude** inline with the 442 vWG Discord line ("Brought to you by the 442nd Virtual Wing built with Claude - visit our Discord at ...").

### Docs

- **README** updated for the Inno Setup installer (`DART Installer.exe`, no admin, in-place upgrade) and SmartScreen "Run anyway" expectation. New Troubleshooting subsection documents the Windows icon-cache workaround (`ie4uinit.exe -show`) for users who still see a generic icon after an upgrade install.

## v1.0.1 — 2026-12-08

Patch release from v1.0.0 internal testing. Headline fix is the installer swap to Inno Setup -- shortcut icons, Start Menu icon, and Add-or-Remove Programs icon all show the DART crosshair correctly now. Plus a correctness fix for HADB / HARB bomb sleds, TTP-aligned gun minimum recovery altitudes, a GAU-8 ammo-type selector, pop-out windows for every diagram and FAQ, tooltips on every field and button, AGL/MSL consistency across cards and FAQ, and UI polish around delivery-type / entry / diagram visibility.

### Installer

- **Installer is now `DART Installer.exe` (built from Inno Setup).** The v1.0.0 installer was built from Visual Studio Installer Projects and produced MSI "advertised" shortcuts whose icons did not render on Windows 11 (desktop shortcut, Start Menu shortcut, and Add-or-Remove Programs all showed a generic page icon). The Inno Setup rewrite fixes all three.
- **Single `DART Installer.exe` (~60-80 MB)** instead of an `.msi`. Installs per-user by default, no admin required. Creates regular (non-advertised) Windows shortcuts so the icon comes from `DART.exe` directly and always renders. Upgrades a v1.0.0 install in place -- no need to uninstall the old one first.
- **Install location changes** from `C:\Program Files\442 vWG\DART` to `%LOCALAPPDATA%\Programs\DART` by default (per-user, standard Inno Setup convention). Users can elevate to all-users from the install wizard if preferred.

### Solver fixes

- **HADB and HARB sleds now differ from DB.** v1.0.0 used a hardcoded 800 ft AGL MALT (min recovery altitude) for every bomb delivery type, so DB, HADB, and HARB produced identical sleds for the same munition / dive / quantity. The defaults now follow 476 TTP 3-3 §5.5.2 training minimums: LALD 800, DB 1000, HADB 4500, HARB 10000, VLD 200, LAHD 100. MALT cascades through track time (5 s on ≥4500 recovery vs 3 s), base-to-track increment (70 ft/deg on ≥4500), release-altitude iteration, and abort altitude -- so HADB and HARB now show the higher-altitude sleds they should (e.g. 45 HADB for an MK-84LD jumps from recovery 2244 MSL / abort 5900 MSL up to recovery 5944 MSL / abort ~9500 MSL at 1444 ft target elevation). FLOOR OVRD still wins when ticked. Cross-validated against DAPS v0.942 FORM_DATA MIN_ALT values (VLD 200, LALD 800, LAHD 100, DB 1000, HADB 4500, HARB 10000).
- **Gun minimum recovery altitudes per 476 TTP 3-3 §5.5.1.** LRS changed from 300 to 75 ft AGL (§5.5.1.2). HAS now splits by dive angle: 1000 ft AGL for dive ≤30°, 1500 ft AGL for >30° (§5.5.1.4). LAS, TTS, rocket MRAs (LAR, HAR, LATR, HATR, HARR) were already correct and unchanged.
- **LAT, MAT, and Loft Rocket delivery types removed from the tool.** These toss / loft delivery categories aren't really used on the A-10C in practice (they're fast-mover standoff tactics), and keeping them in the dropdown with no validated solver just caused confusion. Dropped from the TYPE menu, the TYPES / CAT_TYPES / MALT_DEF / DCODE tables, and the DEFINITION-modal reference table. Can be reintroduced in a later version if there's demand and we have DCS test data.

### GAU-8 ammunition

- **New AMMO dropdown** appears in WEAPON CONFIGURATION when GAU-8/A is selected. Three options matching DCS A-10C loadouts: **TP** (default, PGU-15/B Target Practice), **HEI** (PGU-13/B High Explosive Incendiary), **COMBAT MIX** (1 PGU-13/B HEI for every 5 PGU-14 API, per the DCS A-10C user manual). Pure API (PGU-14) is intentionally omitted -- DCS doesn't offer a pure-AP loadout. Muzzle velocities from DCS Lua datamine 2.9.32: TP 1080 m/s, HEI 950 m/s, Combat Mix 1058 m/s (weighted 5:1).
- **DESCRIPTION field** updates live with the selected ammo.
- **Sled title band is light blue for TP** (training-round convention, matches BDU munitions).
- **Profile name** carries the ammo suffix for gun deliveries: `GN 10LRS TP`, `GN 30HAS HEI`, `GN 5LAS CM`.

### Update check

- **DART now checks GitHub for a newer release on startup.** A silent background call to `https://api.github.com/repos/Snoopy-442vWG/DART/releases/latest` compares the installed version to the latest published tag. If a newer release exists, a small yellow **"Update available: vX.Y.Z"** link appears next to the version chip in the upper-right corner; clicking it opens the release page in the user's default browser. The ABOUT dialog also shows the result ("You are on the latest version." or "Update available: vX.Y.Z on GitHub."). If offline, rate-limited, or the request otherwise fails, the check is silent -- no error popups.
- **External links in the ABOUT dialog** (Discord, gnu.org, 476 vFG site, the GitHub release page) now open in the user's default browser instead of silently failing. Handled by a `NewWindowRequested` handler on the WebView2 host that restricts opens to `https://` URLs.

### UI

- **Default MUNITION is now GAU-8/A** (was MK-82AIR). Initial profile loads as 10° LAS at 325 KIAS with TP ammo, matching the most common starting point for A-10 training.
- **Pop-up and side-profile diagrams hidden by default.** Fresh installs now default to ENTRY = BOX PATTERN, so only the Z-sled card is shown on load. Picking DIRECT POP or INDIRECT POP reveals the pop-up and side-profile diagrams.
- **POP ENTRY options and diagrams only appear when the delivery type supports them.** DIRECT POP / INDIRECT POP are only offered for types that actually use a pop-up entry: LAHD, LALD, LAS, TTS, LRS, LAR, LATR. For VLD, DB, HADB, HARB, HAS, HAR, HATR, HARR -- where pop-up is not a real tactical choice -- POP options are hidden, the diagrams are hidden, and an active POP entry resets to BOX PATTERN.
- **LAHD and VLD gated to the high-drag MK-82 variants.** Both delivery types now only appear in the TYPE dropdown when the selected munition is MK-82AIR (live) or BDU-50HD (inert). Previously they appeared for every bomb, including low-drag families where they don't apply.
- **Save Profile button** text white on blue to match Export to JAFDTC (the primary action style). Other accent buttons (modal OK / Close) are black on blue so they visually recede.

### Pop-out windows

- **Pop-out buttons on all three diagrams (Z-Sled, Pop-up, Side Profile)** open the diagram in its own OS window, sized to the diagram's aspect ratio, so it can live on a second monitor while the main form stays interactive.
- **FAQ / Definition pop-outs.** `Z-SLED FAQ`, `POP-UP FAQ`, and the `DEFINITION` button (Profile Naming Convention) open as their own OS windows now instead of inline modals. Same reasoning as the diagram pop-outs -- lets the pilot keep the reference up while editing.
- **Inlined images.** Pop-out windows embed the diagram's background image (Side Profile's aircraft/terrain base, FAQ reference screenshots) as base64 so the pop-out renders standalone with no network access.

### AGL / MSL convention

- **Pop-up card now shows PD / APEX / PICKLE all as MSL** with explicit `MSL` labels. v1.0.0 showed PD and APEX unlabeled (internally AGL) and PICKLE unlabeled (internally MSL), which was ambiguous and inconsistent with the Z-Sled card's MSL convention.
- **FAQ definitions clarified** to explicitly state AGL or MSL where DART's cards show a specific unit: Z-Sled FAQ Base Altitude / Track Altitude / Release Altitude / Abort Altitude → MSL; MIN ALT / MALT → ft AGL. Pop-up FAQ Release / APEX / PDP Altitude → MSL.
- **Side Profile card** continues to show both AGL and MSL side by side at each waypoint.

### Window and layout

- **Window launches at a sensible windowed size** (1480x980 by default, centered on the user's primary monitor via `WindowStartupLocation="CenterScreen"`) with the familiar restore / maximize controls in the title bar. v1.0.1 initially shipped with `WindowState="Maximized"` after a tester reported the fixed size left a letterbox on larger monitors, but with the body-background-matches-silver change below the windowed look is clean on any monitor and maximizing on launch turned out to be heavier-handed than most users wanted.
- **Overflow area matches the tool.** Body background changed from `#9a9a9a` (darker) to `var(--silver)` (`#c0c0c0`, matching the main `.win` container) so when the window is resized or maximized bigger than the laid-out content, the empty area blends with the tool instead of showing a dark frame. The WPF Window Background is also set to `#c0c0c0` so the brief pre-WebView2 flash on launch matches too.
- **Window still fits the user's screen.** Main window clamps Width / Height to 96% of `SystemParameters.WorkArea` in `OnLoaded`, so on a smaller laptop display the 1480x980 default is reduced to what the monitor can actually show -- the title bar stays reachable (1366x768 was a reported case where the title bar sat behind the taskbar and the window was undraggable). Multi-monitor unplug / resolution change recoveries are handled by the same clamp.
- **Grey out download / pop-out buttons** when not applicable. Download Pop-up PNG, Download Side Profile PNG, and the Pop-out buttons on both diagrams fade to grey when the current ENTRY is not a POP entry. Clicking a greyed button still shows "only available for pop-up entries" so the user who misses the greying still gets an explanation.

### Tooltips

- **Tooltips on every field, output and toolbar button.** 62 tooltips total. For inputs the tooltip names the units; for TTP abbreviations (AOD / IHP / IPP / IAA / DTOF / MTOF / MALT / HOF / SPIN / SEM) the tooltip expands the acronym. Hover any field label for a one-sentence definition without opening the FAQ.
- **FLOOR OVRD tooltip** explains the field (override the TTP MALT with a training-rule floor in ft AGL; checkbox + nonzero value enables it).

## v1.0.0 — 2026-12-04

Initial public release. Standalone Windows app (.NET 8 WPF + WebView2 host for the web app) that replaces the DAPS Excel tool with live solvers which re-derive every altitude and sight picture when target elevation changes.

### Munitions supported

- **Low-drag bombs**: Mk-82LD, Mk-84LDGP, BDU-33, BDU-50LD
- **High-drag bombs**: Mk-82AIR / BDU-50HD / Mk-82 Snakeye (measured ballute drag, `Cd·A 0.80 m²`, ~100× the clean bomb)
- **DSU-33 airburst** on Mk-82LD / BDU-50LD (`X` profile marker)
- **Paveway II LGBs**: GBU-10, GBU-12, BDU-50LGB (diving-CCIP release sled)
- **Clusters**: CBU-87 (CEM), CBU-97 (SFW) with HOF / RPM / spin / mode settings
- **Rockets**: Hydra-70 M151 HE (CCIP solution)
- **APKWS**: AGR-20A (reuses the validated M151 CCIP for the sight; guided launch envelope flown doctrinally)
- **Guns**: GAU-8/A (PGU-13/14) strafe

JDAMs (GBU-31 / GBU-38 / GBU-54) and WCMD CBUs (CBU-103 / CBU-105) are **not** supported in v1.0.

### Solvers & ballistics

- DCS-ballistics-calibrated drag curves measured from live DCS test flights (DART drop logger and/or Tacview ACMI recordings) for every unguided munition — see the `Weapon calibration` table in the README.
- Point-mass A-10 airspeed-bleed model for the pop-up solver.
- 76 vFS profile-naming convention (e.g. `A 15HD2`, `87G45HA1`, `50A10HD6`).
- Default SEM by dive angle per 476 TTP 3-3 §5.6: 30° or steeper → **CLM**; TRN/TLT flagged if planned above 20° of dive; 20° or shallower → CLM for low-drag, TLT for high-drag. Planner can override.
- **Head/Tail (H/T)** and **Crosswind (XW)** corrections for bombs, guns, rockets, and APKWS.
- **FUZE N/A** for guns, rockets, and APKWS.

### Diagrams

- **Z-sled card** with full 76 vFS Battle Book field alignment — BASE DIST, H/T, XW now present for every munition family.
- **Pop-up diagram** (plan view) — direct and indirect modes, with the run-in / offset / attack heading triangle.
- **Side-profile diagram** for the pop — APEX, PDP, PUP, ACTION, RA, MRA, target labels; climb / dive angle arrows positioned between the arrowheads; ACTION information auto-hides and the run-in line restores when the profile is Indirect.
- **PNG downloads** for Z-sled and pop-up cards; downloads are now self-contained (background images inlined via base64 so the saved PNG shows the full diagram).
- **Pop-out diagrams** for kneeboard capture.

### User interface

- Live silver-form layout: green fields edit, blue fields compute.
- **ABOUT dialog** (top-right in the toolbar, under the window controls) with GPLv3 credit.
- **FAQ**: two per-section buttons — `Z-SLED DIAGRAM DEFINITIONS` and `POP-UP DIAGRAM DEFINITIONS` — next to their respective section headers. Each opens a modal with the reference diagram above numbered field definitions (Z-sled 1-22, Pop-up 1-19) that correspond 1:1 to the diagram labels.
- **Saved Profiles** with per-row Delete and Delete All, persisted in browser local storage.
- **MUNITION** dropdown, delivery **TYPE** menu per category, CBU **WEAPON CONFIG** (HOF, RPM, spin, mode, timer) when applicable.
- **DESCRIPTION** column widened so weapon descriptions fit on one line.

### Export to JAFDTC

- Export to the 442 vWG JAFDTC fork format (A10CConfiguration / CustomProfiles / MunitionSettings shape).
- JAFDTC v1.5.3 munition IDs, with `HOFOption` / `RPMOption` / `FuzeOption` defaults set to the jet defaults (NoseTail / HOF_1800 / RPM_1500) rather than `-1` (earlier builds silently produced empty profile fields).
- CCIP vs CCRP `DeliveryMode` chosen per munition (LGBs → CCIP).
- TOF bucket (`DesTOF` / `HDTOF` / `LDTOF`) selected per munition and delivery type.
- `AutoLase` + `LaseSeconds` set for the LGB family.
- `MinAlt` / `MinTOF` / `DesTOF` populated from DART's running solve.

### Packaging

- Visual Studio 2022 Setup Project builds `DART Installer.msi` for per-user install (no admin required).
- Requires Windows 10/11 and the Microsoft Edge WebView2 Runtime.
- Released under **GPLv3**.

### Known issues

- **Desktop / Start Menu shortcut shows a generic page icon instead of the DART crosshair.** Caused by Visual Studio Installer Projects "advertised" MSI shortcuts on Windows 11. The app launches correctly and `DART.exe` itself has the proper icon embedded — only the installed shortcut's icon doesn't render. Cosmetic only. **Fixed in v1.0.1 by switching the installer to Inno Setup.**
