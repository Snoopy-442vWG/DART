# DART — Delivery Analysis & Reference Tool (A-10C, DCS World)

*Formerly WDP (Weapons Delivery Planner).*

A standalone Windows planning tool that replaces the DAPS Excel spreadsheet.
DART builds Z-sled delivery profiles for the DCS A-10C II for every supported
munition — including the GAU-8 — and exports them to JAFDTC for loading into
the jet's DSMS.

## Install the Windows app

Download `DART Installer.exe` from the **Releases** page and double-click it.
The installer upgrades an older DART in place — no need to uninstall first.
Installs per-user by default (no admin required); the wizard offers elevation
to all-users if preferred.

Requires Windows 10/11 and the Microsoft Edge WebView2 Runtime (pre-installed
on Windows 11 and up-to-date Windows 10). If DART opens blank, install the
Evergreen Standalone WebView2 Runtime from
<https://developer.microsoft.com/microsoft-edge/webview2/>.

The first time you download `DART Installer.exe`, Windows SmartScreen may
show "Windows protected your PC" because the installer is unsigned and has
no download reputation yet. Click **More info → Run anyway** to continue.
(Code-signing via SignPath.io is on the roadmap for a future release, which
will remove the warning.)

### Troubleshooting

**Icon still shows as a generic page after upgrading from v1.0.0.** Windows
caches shortcut icons aggressively, so an upgrade can keep the old (generic)
icon even when the new installer places a correct one. Fix:

1. **Uninstall DART** via Windows Settings → Apps → Installed apps. Confirm the
   DART entry disappears from the list.
2. Open a Command Prompt (Win+R → `cmd` → Enter) and run:
   ```
   ie4uinit.exe -show
   ```
   This forces Windows to rebuild its icon cache.
3. **Reinstall** `DART Installer.exe` from the Releases page.
4. The desktop, Start Menu and Add-or-Remove-Programs icons should all now
   show the DART crosshair.

If the icon is still generic after that, sign out and back in (or reboot) and
the cache rebuild completes.

Build from source: see [BUILD_AND_PUBLISH_DART.md](BUILD_AND_PUBLISH_DART.md).

## What DART does

- **Z-sleds for every supported A-10C munition**, including the GAU-8, rockets,
  unguided bombs and Paveway II LGBs.
- **Target elevation and temperature inputs.** Sleds are planned above the
  target; altitudes shown in MSL (what the altimeter reads) with AGL alongside.
  True airspeed, time of flight, mils, AOD, IHP/IPP and wind corrections are
  recalculated for the air at that elevation and temperature.
- **Default SEM by dive angle.** 30° or steeper → CLM (the 3-3 climbing safe
  escape maneuver). TRN/TLT are flagged if planned above 20° of dive (3-3 5.6).
  20° or shallower: CLM for low-drag weapons, TLT for high-drag. The planner
  can override.
- **Pop-up attack diagram** for each profile (direct and indirect) with side
  profile view.
- **PNG download of each Z-sled** and pop diagram, for attaching to the
  mission data card.
- **Export to JAFDTC.** Profile data (name, munition, SEM, min alt, DTOF,
  ripple qty/feet) plus the sled PNG, for JAFDTC to load into the jet's DSMS.

## Weapon calibration (DCS ballistics)

Every munition in DART has its DCS ballistics measured from live DCS test
flights (DART drop logger and/or Tacview ACMI recordings) or modeled directly
from the DCS `dcs-lua-datamine` numbers, then cross-checked against the
76 vFS A-10C Battle Book sleds. Validation notes live under `prototype/`.

| Weapon | Status | Validation source |
|---|---|---|
| Mk-82 LD / BDU-50LD | **Calibrated** — drag measured; sled matches 76 vFS Battle Book | DART drop logger + Tacview |
| Mk-82 LD w/ DSU-33 airburst (profile `X`) | **Calibrated** — same ballistics as Mk-82LD (airburst does not alter flight); terminal TOF solves to HOB | Derived from Mk-82LD |
| Mk-82 AIR / BDU-50HD / Mk-82 Snakeye | **Calibrated** — ballute drag measured (Cd·A 0.80 m², ~100× clean); trajectories reproduced to ~6 m position RMS over 8 drops | 8 Tacview drops (2026-11-23) |
| Mk-84 LDGP (2000 lb) | **Calibrated** — Cd(Mach) measured from logged coast phase; TOF RMS 0.03 s, range within 1% of DCS | DART drop logger (2026-11-30, 2 drops) |
| BDU-33 | **Calibrated** — drag measured | DART drop logger (2026-11-29) |
| GBU-12 / BDU-50LGB (Paveway II, 500 lb) | **Modeled from DCS datamine** — shared Mk-82 body + Paveway II drag curve; diving-CCIP release sled only (level/TOSS CCRP and LAR are separate problems) | DCS `dcs-lua-datamine` |
| GBU-10 (Paveway II, 2000 lb) | **Modeled from DCS datamine** — shared Mk-84 body + Paveway II drag curve; diving-CCIP release sled only | DCS `dcs-lua-datamine` |
| CBU-87 / CBU-97 | **Calibrated** — drag 0.189 confirmed from coast reconstruction; HOF function + DTOF within 0.2–0.6 s of DCS | DART drop logger (2026-12-01, 3 drops) |
| Hydra-70 rockets (Mk66 motor, M151 HE etc.) | **Calibrated** — body Cd(Mach) measured from Tacview; mils within ~4 of the book Z-diagrams | Tacview (Caddo gun session) |
| AGR-20A (APKWS) | **Calibrated for CCIP sight** — reuses the validated M151 rocket CCIP solution (per the note on these sleds that mils depict the Mk66 M151 solution); guided launch envelope flown doctrinally | Hydra-70 measured body + book AGR sleds |
| GAU-8/A (strafe) | **Calibrated** — bullet Cd(Mach) measured from Tacview; 8/9 book sleds within ~2 mils (12K LRS transonic drag the last gap) | Tacview 442 ETAR gun session |

JDAMs (GBU-31 / GBU-38 / GBU-54) and WCMD CBUs (CBU-103 / CBU-105) are **not
supported** by DART.

## Repository layout

- `DART/` — the Windows app source (C# / .NET 8 / WPF / WebView2) and
  `index.html` web app.
- `prototype/` — Python calculation engine used during development, including
  the per-munition `validation_*.md` notes cited above and the reference-case
  scripts.
- `tools/dcs/`, `tools/acmi/` — DART drop logger (DCS mission script) and
  Tacview ACMI parsers used to measure drag against logged DCS trajectories.
- `docs/` — TTP reference notes (pop-up geometry, strafe).

## License

DART is free software released under the **GNU General Public License v3.0**.
See [LICENSE](LICENSE) for the full license text, and
<https://www.gnu.org/licenses/gpl-3.0.html> for details.

With gratitude to Noodle for DAPS (the original Excel tool DART grew from),
the authors of the 476 TTP 3-3.A-10C
([www.476vfightergroup.com](https://www.476vfightergroup.com)), and the
76 vFS A-10C Battle Book.

## Author

Snoopy / 442 vWG
