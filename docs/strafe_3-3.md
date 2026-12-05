# STRAFE (GAU-8) — spec from 476TTP 3-3 §5.11 + DCS data

Reference for the DART strafe model. Reference sleds are in
`prototype/strafe_refcases.py` (9 from the 76 vFS GAU-8 Z Diagrams).

## DCS projectile (dcs-lua-datamine 2.9.32)

- **AP (PGU-14, combat-mix primary):** v0 **1080 m/s**, mass 0.36 kg, caliber 30 mm
- **HE (PGU-13):** v0 950 m/s. **TP:** v0 1080 m/s. All share the drag curve.
- Shell drag `cx = {0.5, 0.8, 0.9, 0.08, 2.15}` = {Cd0 subsonic, peak Cd0 transonic, steepness
  before, **Cd0 supersonic = 0.08**, steepness after}. The bullet leaves at ~Mach 3.2 and flies
  supersonic almost the whole way, so the 0.08 supersonic branch dominates.
- The exact ED function that blends these 5 params is **unpublished** (ED: small-caliber drag is
  "tuned to match time of flight and terminal velocity"). So we MEASURE Cd(Mach) from a gun-burst
  trace rather than compute it from the anchors.

## Doctrine (3-3 §5.11)

- GAU-8, 1,150 rounds, HEI/API/TP. Clearing cycle ~0.5 s; auto cooling cycles at 24/60/100/150 s.
- **Delivery types (5.11.2):** LAS (low-angle strafe, <=15, hard targets), LRS (long-range strafe,
  standoff, soft/light armor), HAS (high-angle strafe, >=30), TTS (two-target strafe). Avoid 15-30
  for hard targets (limited effects).
- **Cease fire:** soft 2,000 ft, hard 3,000 ft. Breaking the 3/9 line risks frag/ricochet.
- **Manual sights:** standby pipper, HARS fixed gun cross, wind-corrected 4,000 ft gun cross, and
  the 4/8/12 reticle (top pipper = 4,000 ft fixed at **41 mils**). PAC-1 (track) then PAC-2 (shoot);
  track-shoot-track, 2-second bursts.
- **Wind (mils):** crosswind ~0.5 mil/kt (or 1 ft/kt per 2,000 ft slant range); 1:6 ratio vs armor
  (<=4,000 ft), 1:4 LRS (4,000-10,000), 1:2 very long range (>10,000). Head/tailwind 0.5 mil/kt for
  HAS >=30; minimal for LAS/LRS.

## Model

Bullet leaves at muzzle velocity along the gun line plus the aircraft velocity, then flies
ballistic (gravity + drag). The sled's **Mils/IPP** is the gun-sight depression that puts the
pipper on the target at the planned slant range; **DTOF** is the bullet time of flight. AOD/IHP/IAA
and FUZ are NA for guns; the sled geometry (base/track/release, SEM, MALT) is as for bombs.

## Test plan (differs from bombs)

The DART drop logger hooks weapon-release events and tracks the weapon object to impact. **Gun rounds
are not trackable that way** (not scriptable weapon objects), so strafe uses **Tacview**, which
records individual rounds. Fire 2-second bursts at a couple of dive angles / slant ranges with
Tacview recording rounds, export the .acmi, and we reconstruct the bullet Cd(Mach) from the tracer
positions (same method as the bomb drag), anchored to v0 1080 and mass 0.36. Then validate the sled
Mils/IPP and DTOF against the reference sleds (expecting a DCS-vs-reference offset).
