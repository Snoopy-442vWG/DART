# Pop-up attack — spec from 476TTP 3-3.A-10C (28 Aug 2022), §5.7.6

Authoritative source for the DART pop-up diagram. Terminology, geometry, and
labels below are taken directly from the 3-3 so the tool's pop-up images match
it. (Pop-up is not built in the engine yet — this is the build spec.)

Pop-up is a low-altitude maneuver to "unmask" and acquire a target visually,
used for free-fall, gun, rockets, or mavericks. Approach is straight-ahead or
offset — normally a 45° offset, which balances target acquisition, turning room
for the pull-down, and threat exposure. Tactical goal: ~3 s wings-level before
descending to mask.

## Parameters (3-3 glossary, verbatim intent)

- **Run-in Altitude** — altitude above or below target elevation.
- **Approach Course** — ground track flown until reaching the pull-up point.
- **Attack Heading** — final attack heading.
- **Angle-off (AO)** — angular difference between Approach Course and Attack Heading.
- **Pull-Up Point (PUP)** — point on the approach course where the pull-up to the climb angle begins.
- **PUP Aspect Angle (AA)** — angle between Approach Course and the line to the target from the PUP.
- **Climb Angle** — angle of climb achieved after pop-up initiation.
- **Pull-Down Point (PDP)** — where the aircraft transitions from climbing to diving.
- **PDP Aspect Angle (AA)** — angle between Approach Course and the line to the target from the PDP.
- **Pull-Down Target Placement (PTP)** — angle between the horizon and the line to the target at the PDP.
- **Apex** — highest altitude reached in the pop-up profile.
- **Dive Angle** — planned dive angle for weapons delivery.
- **Aim-Off Distance (AOD)** — distance from the target to the point on the ground beyond it that is the
  projected flight path of the aircraft in the dive. (Matches the engine's AOD: rel_agl/tan(dive) − bomb_range.)
- **Tracking** — portion of the dive devoted to final alignment of the sighting system with the target.
- **Minimum Attack Perimeter (MAP)** — circle centered on the target marking where tracking begins; radius =
  ground distance from the target to the track-altitude point.
- **Release Altitude** — altitude above the ground where release occurs.
- **Bomb Range** — distance the bomb travels over the ground from release to impact.

## Pull-up procedure (§5.7.6.1)

- At the PUP: throttles MAX, **3-g wings-level pull** to the desired climb angle.
- **Climb angle = planned delivery (dive) angle + 5°.**
- PUP distances assume constant ground elevation target-to-aircraft for the maneuver.
- After reaching climb angle, acquire the target visually — ~5–10 s depending on run-in altitude. Target drifts
  down and aft in the forward quarter panel; use angle off the nose (AON) at the PUP and PDP.
- Correct PUP is set by the desired delivery slant range and dive angle.

## Diagram set to reproduce (labels must match)

- **Vertical profile — indirect (Fig 5-29):** Pop-up point → On climb angle → Pull down / Roll in → Apex →
  Wings level / Roll out / Tracking → Release altitude → (Dive Angle) → target, with Aim-off distance marked
  beyond the target. This is the side-profile version of the DART pop diagram.
- **Lateral / overhead — indirect (Fig 5-30):** racetrack — Downwind Leg → ("BASE") → Crosswind Leg →
  Pull-up point ("UP") → Roll → Pull-down point → Apex → Release track → Final → SEM → target. This is the
  overhead ground-track version.
- **Direct pop (Fig 5-31):** IP → Action Point (Offset Angle) → Pop-up → Pull Down → Apex → Track → Release →
  target, with Angle-Off marked.
- **Direct vs Indirect (Fig 5-32):** indirect pops early and climbs gradually from near the IP; direct stays
  low, then pops late and close to the target with a sharper climb and steeper dive.

## Notes that affect the sled/abort math

- SEM: §5.7.5.8 — low-angle (≤20°) deliveries generally use **TLT**, anything over 20° uses **CLM**; execute the
  SEM immediately at release and hold minimum G for its duration. (Matches the engine's default-SEM rule.)
- CBU abort (§5.8.4.2): for **CBU-87/-97**, MRS/MRC with SEM NONE represents **submunition arming** (fuse +
  function), **not canister frag** — unlike Mk-82/-84 where NONE excludes frag. Confirms DART should not drive
  CBU abort off a general-purpose frag table; it is fuse/function + MALT.
