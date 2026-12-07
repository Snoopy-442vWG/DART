# DART Changelog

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
  the DART crosshair.** The app launches correctly and the `DART.exe`
  file itself has the proper icon embedded — only the installed
  shortcut's icon doesn't render. This is a long-standing Visual
  Studio Installer Projects limitation with "advertised" MSI shortcuts
  on Windows 11, not a problem with the DART build itself.
  Planned fix in v1.0.1: switch the installer to Inno Setup, which
  handles shortcut icons natively.
  Cosmetic only, does not affect DART's function in any way.
