"""GAU-8 strafe ballistics for WDP.

Bullet: DCS GAU8_30_AP -- muzzle 1080 m/s, mass 0.36 kg, caliber 30 mm. Drag uses
the DCS shell cx law {Cd0_sub, Cd0_peak, steep_before, Cd0_super, steep_after} =
{0.5, 0.8, 0.9, 0.08, 2.15}, reconstructed to hit those anchors (the exact ED
blend is unpublished; this is validated against the 76 vFS strafe DTOF below).

Geometry: the round leaves along the gun bore (aircraft waterline, = flight path
+ AoA) with the aircraft's velocity added. DTOF is the bullet time of flight to
the planned slant range.

STATUS: the bullet FLIGHT (DTOF, drop) is built from the DCS data and runs ~30%
under the real-world book DTOF -- the expected direction (DCS muzzle 1080 > real
~1010; book is real-world). The sight MILS is NOT yet grounded: the pure
ballistic depression below the bore (what solve_strafe returns) is ~12-20 mils,
but the book sight (and the A-10 HUD) is 44-62 mils, because the gun-cross-to-
pipper depression includes the GAU-8 harmonization/mount geometry, not just
drop. That offset needs one grounding input -- the DCS A-10 gun-mount depression,
or a single in-sim read of the gun pipper mils at a known slant range (e.g. the
3-3 anchor: 4,000 ft -> 41 mils). No in-sim capture was available (the drop
logger cannot trace bullets; Tacview was discarding recordings at 0.00 s).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from engine import Atmos, Aircraft, KT, MIL_PER_DEG

V0 = 1080.0           # muzzle, m/s (AP / PGU-14)
M_SHELL = 0.36        # kg
CAL = 0.030           # m
A = math.pi / 4 * CAL ** 2
FT = 3.28084

def gau8_cd(M):
    """DCS cx {0.5,0.8,0.9,0.08,2.15}: subsonic 0.5, transonic peak 0.8 at M~1,
    supersonic 0.08, steepness before/after. Continuous, anchor-matching."""
    sub, peak, k2, sup, k4 = 0.5, 0.8, 0.9, 0.08, 2.15
    if M <= 0: return sub
    if M <= 1.0:
        return sub + (peak - sub) * M ** k2            # -> peak at M=1
    return sup + (peak - sup) * math.exp(-k4 * (M - 1.0))  # -> sup as M grows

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
    # sight depression: angle of the target line below the bore
    ang = math.acos(max(-1, min(1, (x * bd[0] + y * bd[1]) / math.hypot(x, y))))
    return t, ang * 1000.0   # seconds, mils (true mils = rad*1000)

if __name__ == "__main__":
    from strafe_refcases import STRAFE_REF
    ac = Aircraft(dcs=True)
    print(f"{'name':13} {'dive':>4} {'slant':>6} {'DTOFm':>6} {'DTOFref':>7} {'milsM':>6} {'milsRef':>7}")
    for c in STRAFE_REF:
        # slant range: given for LRS; else from release alt / sin(dive)
        slant = c["slant"] or (c["rel"] * 1000 / math.sin(math.radians(c["dive"])))
        tof, mils = solve_strafe(c["dive"], c["rel_kias"], c["rel"] * 1000, slant, ac)
        print(f"{c['name']:13} {c['dive']:4d} {slant:6.0f} {tof:6.2f} {c['dtof']:7.1f} {mils:6.0f} {c['mils']:7d}")
