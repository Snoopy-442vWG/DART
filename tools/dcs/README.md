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
