"""Reconstruct a bomb's Cd(Mach) directly from DART drop-logger velocity traces.

usage: python reconstruct_cd.py dcs.log [WEAPON_NAME]

Method (same as the Mk-82 curve reconstruction): between consecutive TRK samples,
acceleration a = dv/dt. Drag acceleration = a - g (g = 9.80665 m/s^2 down). The
component along -v is the drag deceleration D/m = 0.5 rho V^2 Cd A / m, so
  Cd = 2 (D/m) m / (rho V^2 A).
rho, speed of sound from ISA (mission was a standard day). Results binned by Mach.
No assumed curve shape -- this measures the shape.
"""
import sys, os, math
from collections import defaultdict

G = 9.80665
MASS = {"CBU_87": 420.0, "CBU_97": 420.0, "Mk_82": 228.0, "BDU_33": 11.3}
CAL  = {"CBU_87": 0.406, "CBU_97": 0.406, "Mk_82": 0.273, "BDU_33": 0.1}

def isa(h):  # h metres -> (rho kg/m3, a m/s) ISA troposphere
    T = 288.15 - 0.0065 * h
    p = 101325.0 * (T / 288.15) ** 5.25588
    rho = p / (287.05 * T)
    a = math.sqrt(1.4 * 287.05 * T)
    return rho, a

def read_trk(path):
    trk = defaultdict(list)
    weap = {}
    for line in open(path, encoding="utf-8", errors="replace"):
        i = line.find("WDP,")
        if i < 0: continue
        p = line[i:].strip().split(",")
        if p[1] == "REL":
            weap[int(p[2])] = p[6]
        elif p[1] == "TRK":
            s = int(p[2]); t, x, y, z, vx, vy, vz = map(float, p[3:10])
            trk[s].append((t, x, y, z, vx, vy, vz))
    return trk, weap

def main(path, want=None):
    trk, weap = read_trk(path)
    name = want or sorted({w for w in weap.values()})[0]
    m = MASS[name]; A = math.pi / 4 * CAL[name] ** 2
    print(f"{name}: mass {m} kg, area {A:.4f} m^2")
    bins = defaultdict(list)
    pts = 0
    for s, rows in sorted(trk.items()):
        if weap.get(s) != name: continue
        for (t1, x1, y1, z1, vx1, vy1, vz1), (t2, x2, y2, z2, vx2, vy2, vz2) in zip(rows, rows[1:]):
            dt = t2 - t1
            if dt <= 0 or dt > 0.8: continue
            # midpoint velocity and altitude
            vx, vy, vz = (vx1 + vx2) / 2, (vy1 + vy2) / 2, (vz1 + vz2) / 2
            V = math.sqrt(vx * vx + vy * vy + vz * vz)
            h = (y1 + y2) / 2
            ax, ay, az = (vx2 - vx1) / dt, (vy2 - vy1) / dt, (vz2 - vz1) / dt
            # drag accel = a - gravity (gravity on y = up)
            dax, day, daz = ax, ay + G, az
            # component along -v (drag opposes velocity)
            decel = -(dax * vx + day * vy + daz * vz) / V
            rho, a_snd = isa(h)
            M = V / a_snd
            cd = 2 * decel * m / (rho * V * V * A)
            if 0 < cd < 1 and 0.2 < M < 1.2:
                bins[round(M * 20) / 20].append(cd)   # 0.05 Mach bins
                pts += 1
    print(f"{pts} usable segments")
    print(f"{'Mach':>5} {'n':>3} {'Cd':>6}")
    for M in sorted(bins):
        v = bins[M]
        print(f"{M:5.2f} {len(v):3d} {sum(v) / len(v):6.3f}")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
