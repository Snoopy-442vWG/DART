# DART — Delivery Analysis & Reference Tool (A-10C, DCS World)

*Formerly WDP (Weapons Delivery Planner).*

A replacement for the DAPS spreadsheet. DART builds Z-sled delivery profiles for the DCS A-10C II for every
munition, including the GAU-8, and exports them for JAFDTC to load into the jet's DSMS.

## What DART will do
- **Z-sleds for every A-10C munition**, including the GAU-8, rockets, unguided bombs and guided weapons.
- **Target elevation and temperature inputs.** Sleds are planned above the target; altitudes are shown in MSL (what the
  altimeter reads) with AGL alongside. True airspeed, time of flight, mils, AOD, IHP/IPP and wind corrections are
  recalculated for the air at that elevation and temperature.
- **Default SEM by dive angle.** 30° or steeper → CLB (the jet's name for the 3-3 climbing SEM). TRN/TLT are flagged
  if planned above 20° of dive (3-3 5.6). 20° or shallower: CLB for low-drag weapons, TLT for high-drag. The planner
  can override.
- **Pop-up attack diagram** for each profile.
- **PNG download of each Z-sled** (and pop diagram), for attaching to the mission data card.
- **Export to JAFDTC.** Profile data (name, munition, SEM, min alt, DTOF, ripple qty/feet) plus the sled PNG, for
  JAFDTC to load into the jet's DSMS.

## Status

### Weapon calibration (DCS ballistics)

| Weapon | Status | Source |
|---|---|---|
| Mk-82 LD / BDU-50LD | **Calibrated** — drag from trajectories, TOF within 0.04 s | Tacview 2026-11-21 ETAR + 3 drop-logger sorties |
| BDU-33 | **Calibrated** — drag measured | Drop logger 2026-11-29 |
| CBU-87 / CBU-97 | **Calibrated** — drag measured (DCS-identical rounds) | Drop logger 2026-11-29 (4 CBU-87) |
| GAU-8 (strafe) | **Calibrated** — 8 of 9 book sleds within ~2 mils; 12K LRS still off (transonic drag) | Tacview 442 ETAR gun session |
| A-10C angle of attack | **Calibrated** — RMS 0.8 mils | Drop logger v2 |
| CBU-103 / CBU-105 | Settings in; ballistics not yet checked against DCS | — |
| Mk-84, Mk-82 AIR / BDU-50HD (high drag) | **Not yet** — no drops recorded; retarder not modelled | needs test drops |
| Rockets (Hydra / APKWS) | **Not yet** | needs test firings |
| LGBs / JDAMs | **Not yet** | needs test drops |

### Components
- `prototype/` — Python calculation engine (bombs, CBU, strafe), checked against the 23FG (CWDS) and 76 vFS battle
  book sleds. See `prototype/validation_mk82ld.md`. Will be ported to C# for the Windows app.
- `prototype/sled_png.py` — Z-sled PNG export (76 vFS battle book layout, all 23 legend fields).
- `tools/dcs/` — DCS mission script that logs weapon releases and impacts for calibration test drops.
- `tools/acmi/` — Tacview ACMI parsers: bomb releases and GAU-8 rounds (drag and gun geometry).
- Pop-up diagram — spec written (`docs/popup_3-3.md`), not built yet.
- Windows app (C#/WinUI, based on JAFDTC) — not started yet.

## Prototype
```
cd prototype
python run.py          # compare against the 23FG CWDS Mk-82 LD sleds
python strafe.py       # GAU-8 strafe sleds vs the 76 vFS book
python demo_elev.py    # target elevation / temperature / SEM examples
python sled_png.py     # render a sample Z-sled PNG (see samples/)
```

## Data sources
- 476TTP 3-3.A10C (sled definitions, SEM rules, pop-up geometry)
- 23FG A-10 Battle Book (CWDS reference sleds) and 76 vFS A-10C Battle Book
- DCS weapon data via dcs-lua-datamine (Quaggles)
- DCS test data: DART drop logger (`tools/dcs/`) and Tacview recordings (`tools/acmi/`)
