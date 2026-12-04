"""GAU-8 strafe ballistics for DART.

Bullet: DCS GAU8_30_AP -- muzzle 1080 m/s, mass 0.36 kg, caliber 30 mm. Drag uses
the DCS shell cx law {Cd0_sub, Cd0_peak, steep_before, Cd0_super, steep_after} =
{0.5, 0.8, 0.9, 0.08, 2.15}, reconstructed to hit those anchors (the exact ED
blend is unpublished; this is validated against the 76 vFS strafe DTOF below).

Geometry: the round leaves along the gun bore (aircraft waterline, = flight path
+ AoA) with the aircraft's velocity added. DTOF is the bullet time of flight to
the planned slant range.

STATUS: essentially complete. Bullet DRAG is MEASURED from a Tacview recording
(GAU8_CD below). The sight MILS = GUN_MOUNT_MILS (the gun's fixed harmonization
offset below the gun cross, ~31 mils) + the measured-drag ballistic drop below
the bore. Validated against all nine 76 vFS strafe sleds: 8 of 9 match within
~2 mils (DTOF and mils both). The lone miss is the 12,000 ft LRS, where the
bullet slows into the lightly-sampled transonic band and the drag is
overestimated (inflates both its TOF and mils); all employment <=9,000 ft is
accurate. The ~31 mil mount offset was fit to the book (consistent 30-33 across
7 sleds) and cross-checked against the Tacview near-range bore-to-impact drop
(~3.5 mils at 3,000 ft -> mount ~= book 44 minus that). A longer-range in-sim
gun run would let the transonic drag and the DCS mount offset be measured
directly rather than book-anchored.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from engine import Atmos, Aircraft, KT, MIL_PER_DEG

V0 = 1080.0           # muzzle, m/s (AP / PGU-14)
M_SHELL = 0.36        # kg
CAL = 0.030           # m
A = math.pi / 4 * CAL ** 2
FT = 3.28084

# GAU-8 harmonization: the barrel is mounted ~31 mils below the gun cross (ADL),
# so the sight depression = this fixed offset + the bullet's drop below the bore.
# Fit from the 76 vFS strafe sleds (book mils - measured-drag ballistic drop came
# out a constant 30-33 mils across 7 of 9 sleds; anchors near the 3-3 4,000 ft =
# 41 mils). Cross-checked against the Tacview near-range drop (~3.5 mils at 3,000 ft).
GUN_MOUNT_MILS = 31.0

# GAU-8 bullet Cd(Mach), MEASURED from a Tacview recording (442 ETAR session,
# 395 GAU8_30_TP rounds / 24k velocity samples; tools/acmi/reconstruct_gau8.py).
# Supersonic 0.24-0.42 (densely sampled M2.5-3.6), subsonic plateau 0.40; the
# transonic peak M1.1-2.3 is bridged (bullet whips through it, few samples).
# This supersedes the earlier datamine-anchor guess, which implied ~0.08
# supersonic and was badly wrong. Normalized to 30 mm / 0.36 kg.
GAU8_CD = [(0.0, 0.40), (0.80, 0.40), (0.95, 0.43), (1.00, 0.44), (1.30, 0.58),
           (1.80, 0.52), (2.40, 0.42), (2.55, 0.35), (2.70, 0.32), (2.85, 0.30),
           (3.00, 0.285), (3.20, 0.266), (3.40, 0.248), (3.60, 0.237)]

def gau8_cd(M):
    if M <= GAU8_CD[0][0]: return GAU8_CD[0][1]
    for (m0, c0), (m1, c1) in zip(GAU8_CD, GAU8_CD[1:]):
        if M <= m1: return c0 + (c1 - c0) * (M - m0) / (m1 - m0)
    return GAU8_CD[-1][1]

def _isa(h_m):
    T = 288.15 - 0.0065 * h_m
    p = 101325.0 * (T / 288.15) ** 5.25588
    return p / (287.05 * T), math.sqrt(1.4 * 287.05 * T)   # rho, a

def solve_strafe(dive_deg, kias, alt_ft, slant_ft, ac=None):
    """Return (dtof_s, mils) for a gun pass: dive, release IAS, release altitude
    AGL (for air density ~ release), target slant range."""
    ac = ac or Aircraft(dcs=True)
    h = alt_ft / FT
    atm = Atmos(0.0)
    Vac = atm.tas(kias, alt_ft) / FT                       # m/s TAS
    nz = math.cos(math.radians(dive_deg))
    aoa = ac.aoa_mils(kias, alt_ft, nz) / MIL_PER_DEG      # deg
    d = math.radians(dive_deg); bore = math.radians(dive_deg - aoa)
    # 2D dive plane: x horizontal, y up
    fp = (math.cos(d), -math.sin(d))                       # flight path (down)
    bd = (math.cos(bore), -math.sin(bore))                 # bore (nose above fp by AoA)
    vx = Vac * fp[0] + V0 * bd[0]
    vy = Vac * fp[1] + V0 * bd[1]
    x = y = t = 0.0; dt = 0.0005; R = slant_ft / FT
    while True:
        V = math.hypot(vx, vy); rho, a = _isa(h + y)
        k = 0.5 * rho * V * gau8_cd(V / a) * A / M_SHELL
        ax, ay = -k * vx, -k * vy - 9.80665
        vx += ax * dt; vy += ay * dt; x += vx * dt; y += vy * dt; t += dt
        if math.hypot(x, y) >= R or t > 12: break
    # sight depression below the gun cross = fixed mount offset + ballistic drop
    ang = math.acos(max(-1, min(1, (x * bd[0] + y * bd[1]) / math.hypot(x, y))))
    return t, GUN_MOUNT_MILS + ang * 1000.0   # seconds, mils

if __name__ == "__main__":
    from strafe_refcases import STRAFE_REF
    ac = Aircraft(dcs=True)
    print(f"{'name':13} {'dive':>4} {'slant':>6} {'DTOFm':>6} {'DTOFref':>7} {'milsM':>6} {'milsRef':>7}")
    for c in STRAFE_REF:
        # slant range: given for LRS; else from release alt / sin(dive)
        slant = c["slant"] or (c["rel"] * 1000 / math.sin(math.radians(c["dive"])))
        tof, mils = solve_strafe(c["dive"], c["rel_kias"], c["rel"] * 1000, slant, ac)
        print(f"{c['name']:13} {c['dive']:4d} {slant:6.0f} {tof:6.2f} {c['dtof']:7.1f} {mils:6.0f} {c['mils']:7d}")
