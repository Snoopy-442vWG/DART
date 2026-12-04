# DART — Delivery Analysis & Reference Tool (A-10C, DCS World)

*Formerly WDP (Weapons Delivery Planner).*

A standalone Windows planning tool that replaces the DAPS Excel spreadsheet.
DART builds Z-sled delivery profiles for the DCS A-10C II for every munition
— including the GAU-8 — and exports them to JAFDTC for loading into the jet's
DSMS.

## Install the Windows app

Download `DART Installer.msi` from the **Releases** page and double-click it.
Requires Windows 10/11 and the Microsoft Edge WebView2 Runtime (pre-installed
on Windows 11 and up-to-date Windows 10). If DART opens blank, install the
Evergreen Standalone WebView2 Runtime from
<https://developer.microsoft.com/microsoft-edge/webview2/>.

Build from source: see [BUILD_AND_PUBLISH_DART.md](BUILD_AND_PUBLISH_DART.md).

## What DART does

- **Z-sleds for every A-10C munition**, including the GAU-8, rockets,
  unguided bombs and guided weapons.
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

## Repository layout

- `DART/` — the Windows app source (C# / .NET 8 / WPF / WebView2) and
  `index.html` web app.
- `prototype/` — Python calculation engine used during development, including
  reference cases and validation notes checked against the 76 vFS A-10C Battle
  Book.
- `tools/dcs/`, `tools/acmi/` — DCS mission script and Tacview ACMI parsers
  used during development.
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
