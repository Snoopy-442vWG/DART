# WDP drop logger — calibration test drops

`wdp_droplog.lua` records every weapon release and impact into DCS's own log file. No Tacview or DKS needed.
For each weapon it records:

- **At release:** position, altitude, terrain height, true velocity vector (so the real flight-path angle, not pitch),
  true airspeed, groundspeed, pitch, roll, heading, angle of attack, temperature, pressure and wind.
- **In flight:** the weapon's position every 0.5 s.
- **At impact:** the impact point and terrain height, time of flight, and range/cross-track from the release point.

## Setting up the test mission

1. Mission Editor → new mission → any map with **flat ground** (a dry lake bed or desert works well).
2. Weather: **15 °C, no wind, no turbulence**. Note the QNH.
3. Add an A-10C II (Player or Client) with Mk-82 LD / BDU-50LD on parent stations (3, 4, 8, 9 or 5, 7), ~36,000 lb.
4. Triggers → **ONCE** → condition **TIME MORE (1)** → action **DO SCRIPT FILE** → `wdp_droplog.lua`.
5. Save, then fly. A message appears at mission start: *"WDP drop logger running"*.

## What to drop (singles unless noted)

You don't need to hit anything, and you don't need to fly the profiles perfectly. The logger records the actual
release conditions.

| # | Delivery | Release (above ground) | Airspeed |
|---|----------|-------------------------|----------|
| 1–3 | Level | ~1,000 / 3,000 / 5,000 ft | 300 KIAS |
| 4–5 | 30° dive | ~2,800 ft | 350 KIAS |
| 6–7 | 45° dive | ~4,200 ft | 350 KIAS |
| 8 | 2-bomb ripple, 70 ft | 30° dive, ~3,200 ft | 350 KIAS |

Wings level and 1 G at release (no pulling).

## Sending the results

Quit DCS (so the log is complete), then send `Saved Games\DCS\Logs\dcs.log`
(or `Saved Games\DCS.openbeta\Logs\dcs.log`). All the logger's lines start with `WDP,`.

The same script works for rockets and the gun later (it logs any weapon release).

## Results — 2026-11-29 test flight (DCS 2.9.32, Caucasus, ISA day), logger v1

12 releases (6 Mk-82, 6 BDU-33; 30° and 45° singles and 2-bomb ripples). 10 with impacts — the last BDU-33 ripple
was still falling when the mission ended. Analysis: `python analyse_droplog.py dcs.log`.

| | Result |
|---|---|
| Ejection | **< 1 ft/s.** In DCS the bomb leaves with the jet's velocity, ~2–3 ft below and a few feet beside the jet. |
| Mk-82 drag | scale **0.84** → every impact predicted from the jet's release state within 16 ft (RMS 7.9 ft), ranges 3,300–10,200 ft. |
| BDU-33 drag | scale **0.66** (11.3 kg, 0.1 m) → within 8 ft (RMS 5.5 ft). |
| AoA | Provisional fit: AoA (mils) = 9.8 + 43.3 × G / (KCAS/300)², RMS 4.8 mils. Not final: G and weight weren't logged in v1, and one ripple release was flown while pulling. |

Effect: DCS sight depressions come out ~20 mils lower than the CWDS/battle-book values (82 30DB1 172 vs 191,
82 45DB2 157 vs 177, 82 60DB1 115 vs 136) — no ejector kick, plus lower AoA.

## Next flight (logger v2 — adds G and gross weight)

Purpose: pin down AoA. Fly each release **wings level, steady 1 G (no pull or push)**, and **let every bomb hit the
ground before ending the mission**. BDU-33s are fine.

| Dive | Release airspeeds |
|---|---|
| 30° | 300, 350, 400 KIAS |
| 45° | 300, 350, 400 KIAS |

Fly half the drops with a light jet (low fuel) and half heavy (full fuel), if convenient.

## Update — 2026-11-29 second sortie + drag reconstructed from trajectories

A second Mk-82 sortie (6 drops, 30°/45°, releases to 11,000+ ft AGL) disagreed with the first on a single drag
scale — because the real issue was the drag *curve shape*, not its level. So drag is now reconstructed directly
from each bomb's logged velocity trace (differentiate velocity, remove gravity, solve Cd), rather than scaling an
assumed curve.

- **Mk-82 Cd(Mach):** 0.138 flat while subsonic, rising to 0.144 / 0.164 / 0.192 / 0.214 at Mach 0.75 / 0.80 /
  0.85 / 0.90. Matches the Mk-82 DCS data file base drag (~0.14).
- **BDU-33 Cd:** ~0.141, flat over its whole (subsonic) speed range.
- **Validation:** 12 Mk-82 drops predicted from the release state with the measured curve (no scale) — time of
  flight within 0.04 s everywhere, along-track RMS ~22 ft (within ~20 ft at normal release altitudes; the two
  11-13k ft AGL drops are the outliers, at the sparsely-sampled top of the curve).
- Both logger sorties so far were **v1** (no load factor / gross weight). AoA refit across 18 wings-level drops:
  4.4 + 47.9 x nz/(KCAS/300)^2, RMS 5.6 mils — still provisional until the v2 logger supplies logged G.

## Update — 2026-11-29 third sortie (logger v2): AoA locked, Mk-82 calibrated

Logger v2 (load factor + gross weight at release). 12 Mk-82 drops, 30° and 45°, KCAS 291-465, nz 0.55-1.08.

- **AoA model:** 8.2 + 43.0 x nz x (GW/36,000 lb) / (KCAS/300)^2 mils. Fit to the logged load factor and weight:
  **RMS 0.8 mils, max 1.3 mils.** (Previous ~5.6 mils came from approximating nz as cos(dive); logged nz fixed it.)
- **Drag cross-check:** measured curve, no scale, on this sortie's 6 impacts -> RMS 13 ft, including 12-15k ft AGL
  / 11,500 ft range drops.
- Gross weight was ~constant (~36,650 lb) across the test, so the linear weight term is physical but not yet
  exercised across a wide weight range — an optional light-jet pass would confirm it. Not required for release.

**Mk-82 LD / BDU-50LD is now calibrated for DCS:** drag measured from trajectories (3 sorties, 18 drops, TOF
within 0.04 s), AoA to under 1 mil. BDU-33 drag measured; its AoA uses the same A-10 model.
