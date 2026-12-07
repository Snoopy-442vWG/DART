# DART Changelog

## v1.0.1 — 2026-12-07

Patch release from v1.0.0 internal testing. Headline fix is the installer
swap to Inno Setup -- shortcut icons, Start Menu icon, and Add-or-Remove
Programs icon all show the DART crosshair correctly now. Plus a correctness
fix for HADB / HARB bomb sleds, TTP-aligned gun minimum recovery altitudes,
a GAU-8 ammo-type selector, provisional LAT / MAT / Loft Rocket sleds, and
UI polish around delivery-type / entry / diagram visibility.

### Installer

- **Installer is now `DART Installer.exe` (built from Inno Setup).** The
  v1.0.0 installer was built from Visual Studio Installer Projects and
  produced MSI "advertised" shortcuts whose icons did not render on
  Windows 11 (desktop shortcut, Start Menu shortcut, and Add-or-Remove
  Programs all showed a generic page icon). The Inno Setup rewrite fixes
  all three. The new installer:
  - Produces a single `DART Installer.exe` (~60-80 MB) instead of an
    `.msi`.
  - Installs per-user by default, no admin required.
  - Creates regular (non-advertised) Windows shortcuts, so the icon
    comes from `DART.exe` directly and always renders.
  - Upgrades a v1.0.0 install in place -- no need to uninstall the old
    one first.
  - Install location changes from `C:\Program Files\442 vWG\DART` to
    `%LOCALAPPDATA%\Programs\DART` by default (per-user, standard Inno
    Setup convention). Users can elevate to all-users from the install
    wizard if preferred.

### Solver fixes

- **HADB and HARB sleds now differ from DB.** v1.0.0 used a hardcoded
  800 ft AGL MALT (min recovery altitude) for every bomb delivery type,
  so DB, HADB, and HARB produced identical sleds for the same munition
  / dive / quantity. The defaults now follow 476 TTP 3-3 §5.5.2 training
  minimums: LALD 800, DB 1000, HADB 4500, HARB 10000, VLD 200, LAHD 100,
  LAT/MAT 800. MALT cascades through track time (5 s on ≥4500 recovery
  vs 3 s), base-to-track increment (70 ft/deg on ≥4500), release-altitude
  iteration, and abort altitude -- so HADB and HARB now show the
  higher-altitude sleds they should (e.g. 45 HADB for an MK-84LD jumps
  from recovery 2244 MSL / abort 5900 MSL up to recovery 5944 MSL /
  abort ~9500 MSL at 1444 ft target elevation). FLOOR OVRD still wins
  when ticked. Cross-validated against DAPS v0.942 FORM_DATA MIN_ALT
  values (VLD 200, LALD 800, LAHD 100, DB 1000, HADB 4500, HARB 10000).
- **Gun minimum recovery altitudes per 476 TTP 3-3 §5.5.1.** LRS changed
  from 300 to 75 ft AGL (§5.5.1.2). HAS now splits by dive angle: 1000
  ft AGL for dive ≤30°, 1500 ft AGL for >30° (§5.5.1.4). LAS, TTS,
  rocket MRAs (LAR, HAR, LATR, HATR, HARR) were already correct and
  unchanged.
- **LAT / MAT / Loft Rocket sleds (PROVISIONAL).** v1.0.0 showed dashes
  for these delivery types because the dive solver couldn't apply. The
  new solver runs a first-principles no-drag ballistic trajectory from
  release to target-plane impact and reports release altitude /
  airspeed, horizontal throw, weapon MTOF, MRA, and abort altitude.
  Dive-geometry fields (AOD / IHP / IPP / IAA / mils) stay N/A because
  they don't apply. **PROVISIONAL label** appears in the abort-reason
  field: numbers are order-of-magnitude correct but will drift from
  truth by ~10-20 % on MTOF and ~15-25 % on horizontal throw because
  drag is not modelled. Calibration against DCS flight tests is planned
  for a later release.

### GAU-8 ammunition

- **New AMMO dropdown** appears in WEAPON CONFIGURATION when GAU-8/A is
  selected. Three options matching DCS A-10C loadouts: **TP** (default,
  PGU-15/B Target Practice), **HEI** (PGU-13/B High Explosive
  Incendiary), **COMBAT MIX** (1 PGU-13/B HEI for every 5 PGU-14 API,
  per the DCS A-10C user manual). Pure API (PGU-14) is intentionally
  omitted -- DCS doesn't offer a pure-AP loadout. Muzzle velocities
  from DCS Lua datamine 2.9.32: TP 1080 m/s, HEI 950 m/s,
  Combat Mix 1058 m/s (weighted 5:1).
- **DESCRIPTION field** updates live with the selected ammo.
- **Sled title band is light blue for TP** (training-round convention,
  matches BDU munitions).
- **Profile name** carries the ammo suffix for gun deliveries:
  `GN 10LRS TP`, `GN 30HAS HEI`, `GN 5LAS CM`.

### UI

- **Default MUNITION is now GAU-8/A** (was MK-82AIR). Initial profile
  loads as 10° LAS at 325 KIAS with TP ammo, matching the most common
  starting point for A-10 training.
- **Pop-up and side-profile diagrams hidden by default.** Fresh installs
  now default to ENTRY = BOX PATTERN, so only the Z-sled card is shown on
  load. Picking DIRECT POP or INDIRECT POP reveals the pop-up and
  side-profile diagrams.
- **POP ENTRY options and diagrams only appear when the delivery type
  supports them.** DIRECT POP / INDIRECT POP are only offered for types
  that actually use a pop-up entry: LAHD, LALD, LAS, TTS, LRS, LAR, LATR.
  For VLD, LAT/MAT, DB, HADB, HARB, HAS, HAR, HATR, HARR, LR -- where
  pop-up is not a real tactical choice -- POP options are hidden, the
  diagrams are hidden, and an active POP entry resets to BOX PATTERN.
- **LAHD and VLD gated to the high-drag MK-82 variants.** Both delivery
  types now only appear in the TYPE dropdown when the selected munition
  is MK-82AIR (live) or BDU-50HD (inert). Previously they appeared for
  every bomb, including low-drag families where they don't apply.
- **Save Profile button** text white on blue to match Export to JAFDTC
  (the primary action style). Other accent buttons (modal OK / Close)
  are black on blue so they visually recede.

## v1.0.0 — 2026-12-04

Initial public release. Standalone Windows app (.NET 8 WPF + WebView2 host
for the web app) that replaces the DAPS Excel tool with live solvers which
re-derive every altitude and sight picture when target elevation changes.

### Munitions supported

- **Low-drag bombs**: Mk-82LD, Mk-84LDGP, BDU-33, BDU-50LD
- **High-drag bombs**: Mk-82AIR / BDU-50HD / Mk-82 Snakeye (measured ballute
  drag, `Cd·A 0.80 m²`, ~100× the clean bomb)
- **DSU-33 airburst** on Mk-82LD / BDU-50LD (`X` profile marker)
- **Paveway II LGBs**: GBU-10, GBU-12, BDU-50LGB (diving-CCIP release sled)
- **Clusters**: CBU-87 (CEM), CBU-97 (SFW) with HOF / RPM / spin / mode
  settings
- **Rockets**: Hydra-70 M151 HE (CCIP solution)
- **APKWS**: AGR-20A (reuses the validated M151 CCIP for the sight; guided
  launch envelope flown doctrinally)
- **Guns**: GAU-8/A (PGU-13/14) strafe

JDAMs (GBU-31 / GBU-38 / GBU-54) and WCMD CBUs (CBU-103 / CBU-105) are
**not** supported in v1.0.

### Solvers & ballistics

- DCS-ballistics-calibrated drag curves measured from live DCS test flights
  (DART drop logger and/or Tacview ACMI recordings) for every unguided
  munition — see the `Weapon calibration` table in the README.
- Point-mass A-10 airspeed-bleed model for the pop-up solver.
- 76 vFS profile-naming convention (e.g. `A 15HD2`, `87G45HA1`, `50A10HD6`).
- Default SEM by dive angle per 476 TTP 3-3 §5.6: 30° or steeper → **CLM**;
  TRN/TLT flagged if planned above 20° of dive; 20° or shallower → CLM for
  low-drag, TLT for high-drag. Planner can override.
- **Head/Tail (H/T)** and **Crosswind (XW)** corrections for bombs, guns,
  rockets, and APKWS.
- **FUZE N/A** for guns, rockets, and APKWS.

### Diagrams

- **Z-sled card** with full 76 vFS Battle Book field alignment — BASE DIST,
  H/T, XW now present for every munition family.
- **Pop-up diagram** (plan view) — direct and indirect modes, with the
  run-in / offset / attack heading triangle.
- **Side-profile diagram** for the pop — APEX, PDP, PUP, ACTION, RA, MRA,
  target labels; climb / dive angle arrows positioned between the arrowheads;
  ACTION information auto-hides and the run-in line restores when the
  profile is Indirect.
- **PNG downloads** for Z-sled and pop-up cards; downloads are now
  self-contained (background images inlined via base64 so the saved PNG
  shows the full diagram).
- **Pop-out diagrams** for kneeboard capture.

### User interface

- Live silver-form layout: green fields edit, blue fields compute.
- **ABOUT dialog** (top-right in the toolbar, under the window controls)
  with GPLv3 credit.
- **FAQ**: two per-section buttons — `Z-SLED DIAGRAM DEFINITIONS` and
  `POP-UP DIAGRAM DEFINITIONS` — next to their respective section headers.
  Each opens a modal with the reference diagram above numbered field
  definitions (Z-sled 1-22, Pop-up 1-19) that correspond 1:1 to the
  diagram labels.
- **Saved Profiles** with per-row Delete and Delete All, persisted in
  browser local storage.
- **MUNITION** dropdown, delivery **TYPE** menu per category, CBU
  **WEAPON CONFIG** (HOF, RPM, spin, mode, timer) when applicable.
- **DESCRIPTION** column widened so weapon descriptions fit on one line.

### Export to JAFDTC

- Export to the 442 vWG JAFDTC fork format (A10CConfiguration /
  CustomProfiles / MunitionSettings shape).
- JAFDTC v1.5.3 munition IDs, with `HOFOption` / `RPMOption` / `FuzeOption`
  defaults set to the jet defaults (NoseTail / HOF_1800 / RPM_1500) rather
  than `-1` (earlier builds silently produced empty profile fields).
- CCIP vs CCRP `DeliveryMode` chosen per munition (LGBs → CCIP).
- TOF bucket (`DesTOF` / `HDTOF` / `LDTOF`) selected per munition and
  delivery type.
- `AutoLase` + `LaseSeconds` set for the LGB family.
- `MinAlt` / `MinTOF` / `DesTOF` populated from DART's running solve.

### Packaging

- Visual Studio 2022 Setup Project builds `DART Installer.msi` for
  per-user install (no admin required).
- Requires Windows 10/11 and the Microsoft Edge WebView2 Runtime.
- Released under **GPLv3**.

### Known issues

- **Desktop / Start Menu shortcut shows a generic page icon instead of
  the DART crosshair.** Caused by Visual Studio Installer Projects
  "advertised" MSI shortcuts on Windows 11. The app launches correctly
  and `DART.exe` itself has the proper icon embedded — only the
  installed shortcut's icon doesn't render. Cosmetic only. **Fixed in
  v1.0.1 by switching the installer to Inno Setup.**
