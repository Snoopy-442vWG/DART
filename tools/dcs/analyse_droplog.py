"""Analyse DART drop-logger lines from dcs.log.

usage: python analyse_droplog.py dcs.log

For each weapon it checks:
  drag      - fly the model from the first in-flight sample (0.5 s after release) to impact, compare
  ejection  - ejector velocity that best reproduces the bomb's position/velocity 0.5 s after release
  full      - fly the model from the jet's release state (velocity + ejection) to impact, compare
  AoA       - logged angle of attack vs DART's A-10 model
"""
import sys, os, math, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "prototype"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "acmi"))
from engine import Atmos, Weapon, MK82_CD, Aircraft, KT, MIL_PER_DEG
from calibrate import fly

FT = 3.28084
REL_F = ("shot t pilot aircraft weapon x y z lat lon alt_msl gnd_elev vx vy vz tas_air gs fpa_deg trk_deg "
         "pitch_deg roll_deg hdg_deg aoa_deg nz temp_k press_pa wind_x wind_z wvx wvy wvz mass_kg").split()
TRK_F = "shot t x y z vx vy vz".split()
IMP_F = "shot t tof x y z lat lon gnd_elev range_m cross_m last_vx last_vy last_vz".split()

WEAPONS = {  # DCS data (dcs-lua-datamine): mass kg, caliber m
    "Mk_82": (228.0, 0.273), "BDU_50LD": (228.0, 0.273), "BDU_33": (11.3, 0.1),
    "CBU_87": (420.0, 0.406), "CBU_97": (420.0, 0.406),  # SUU-65 dispenser (CBU-87 == CBU-97 in DCS)
}


def num(v):
    try: return float(v)
    except ValueError: return v


def read(path):
    rel, trk, imp = {}, {}, {}
    for line in open(path, encoding="utf-8", errors="replace"):
        i = line.find("WDP,")
        if i < 0: continue
        parts = line[i:].strip().split(",")
        kind = parts[1]
        if kind == "REL": d = dict(zip(REL_F, map(num, parts[2:]))); rel[int(d["shot"])] = d
        elif kind == "TRK": d = dict(zip(TRK_F, map(num, parts[2:]))); trk.setdefault(int(d["shot"]), []).append(d)
        elif kind == "IMP": d = dict(zip(IMP_F, map(num, parts[2:]))); imp[int(d["shot"])] = d
    return rel, trk, imp


def to_ft(x, y, z):            # DCS (x north, y up, z east) metres -> (east, north, up) feet
    return (z * FT, x * FT, y * FT)


def weapon(name, cd_scale, vej=0.0):
    m, c = WEAPONS[name]
    return Weapon(name, m, c, MK82_CD, cd_scale=cd_scale, v_eject_fps=vej)


def flyfrom(w, atm, p, v, gnd_ft):
    tof, e, n = fly(w, atm, p, v, (0.0, 0.0), gnd_ft, dt=0.005)
    return tof, e, n


def release_velocity(r, vej):
    """aircraft ground velocity (ft/s, e/n/u) + ejection along body-down (pitch/roll from log)"""
    ve, vn, vu = r["vz"] * FT, r["vx"] * FT, r["vy"] * FT
    th, ph, ps = math.radians(r["pitch_deg"]), math.radians(r["roll_deg"]), math.radians(r["hdg_deg"])
    # body 'down' unit vector in e/n/u
    nose = (math.cos(th) * math.sin(ps), math.cos(th) * math.cos(ps), math.sin(th))
    right = (math.cos(ph) * math.cos(ps) + math.sin(ph) * math.sin(th) * math.sin(ps) * 0,  # small-angle ok
             -math.cos(ph) * math.sin(ps), -math.sin(ph))
    right = (math.cos(ps), -math.sin(ps), 0.0)
    # up = right x nose, rotated by roll
    up0 = (right[1] * nose[2] - right[2] * nose[1], right[2] * nose[0] - right[0] * nose[2],
           right[0] * nose[1] - right[1] * nose[0])
    up = tuple(math.cos(ph) * u - math.sin(ph) * rr for u, rr in zip(up0, right))
    return (ve - vej * up[0], vn - vej * up[1], vu - vej * up[2])


def main(path):
    rel, trk, imp = read(path)
    atm = Atmos(0.0)   # ISA (mission was a standard day: release temps back out to 15 C at sea level)
    rows = []
    for s, r in sorted(rel.items()):
        if s not in imp or s not in trk: continue
        rows.append((s, r, trk[s], imp[s]))
    print(f"{len(rel)} releases, {len(rows)} with impact data")
    out = {}
    for name in sorted({r["weapon"] for _, r, _, _ in rows}):
        sub = [x for x in rows if x[1]["weapon"] == name]
        # ---- drag fit: from the first TRK sample to impact
        def drag_err(cd):
            errs = []
            for s, r, tk, im in sub:
                t0 = tk[0]
                p = to_ft(t0["x"], t0["y"], t0["z"]); v = to_ft(t0["vx"], t0["vy"], t0["vz"])
                tof, e, n = flyfrom(weapon(name, cd), atm, p, v, im["y"] * FT)
                ie, inn, _ = to_ft(im["x"], im["y"], im["z"])
                errs.append((math.hypot(e - ie, n - inn), (t0["t"] + tof) - im["t"], e - ie, n - inn))
            return errs
        best = None
        for cd in [x / 100 for x in range(30, 201, 5)]:
            e = drag_err(cd); rms = math.sqrt(sum(x[0] ** 2 for x in e) / len(e))
            if best is None or rms < best[1]: best = (cd, rms, e)
        lo = max(0.05, best[0] - 0.05)
        for cd in [lo + i * 0.005 for i in range(21)]:
            e = drag_err(cd); rms = math.sqrt(sum(x[0] ** 2 for x in e) / len(e))
            if rms < best[1]: best = (cd, rms, e)
        cd, rms, errs = best
        print(f"\n=== {name}: {len(sub)} drops")
        print(f"drag scale {cd:.3f}  impact miss RMS {rms:.1f} ft (model started 0.5 s after release)")
        # ---- ejection: match the first TRK sample from the release state
        ejs = []
        for s, r, tk, im in sub:
            t0 = tk[0]; dt = t0["t"] - r["t"]
            target = to_ft(t0["x"], t0["y"], t0["z"])
            def pos_err(vej):
                v = release_velocity(r, vej)
                w = weapon(name, cd); p0 = to_ft(r["x"], r["y"], r["z"])
                # short integration (dt) with drag + gravity
                x, y, z = p0; vx, vy, vz = v; h = 0.002; t = 0.0
                while t < dt - 1e-9:
                    V = math.sqrt(vx * vx + vy * vy + vz * vz)
                    k = 0.5 * atm.rho(z) * V * w.cd(V / atm.a(z)) * w.area_ft2 / w.mass_slug
                    vx -= k * vx * h; vy -= k * vy * h; vz -= (k * vz + 32.174) * h
                    x += vx * h; y += vy * h; z += vz * h; t += h
                return math.dist((x, y, z), target)
            bestv = min((pos_err(v / 2), v / 2) for v in range(-10, 61))
            ejs.append(bestv[1])
        print("ejection ft/s per drop:", [round(v, 1) for v in ejs], " mean", round(sum(ejs) / len(ejs), 1))
        vej = sum(ejs) / len(ejs)
        # ---- full prediction from the jet's release state
        print(f"{'shot':>4} {'rel AGL':>7} {'KTAS':>4} {'dive':>5} {'AoA':>5} {'TOF':>5} {'pred':>5} {'range':>6} "
              f"{'miss(drag)':>10} {'miss(full)':>10}")
        for (s, r, tk, im), de in zip(sub, errs):
            p0 = to_ft(r["x"], r["y"], r["z"]); v = release_velocity(r, vej)
            tof, e, n = flyfrom(weapon(name, cd), atm, p0, v, im["y"] * FT)
            ie, inn, _ = to_ft(im["x"], im["y"], im["z"])
            miss = math.hypot(e - ie, n - inn)
            agl = (r["y"] - im["y"]) * FT
            print(f"{s:4d} {agl:7.0f} {r['tas_air'] * 1.94384:4.0f} {-r['fpa_deg']:5.1f} {r['aoa_deg']:5.2f} "
                  f"{im['tof']:5.2f} {tof:5.2f} {im['range_m'] * FT:6.0f} {de[0]:10.1f} {miss:10.1f}")
        out[name] = dict(cd_scale=cd, eject=vej, drag_rms=rms)
    # ---- AoA vs model
    print("\n=== AoA (logged) vs DART model at nz = cos(dive), 36,000 lb reference")
    ac = Aircraft(aoa_bias=20, aoa_scale=0.8)
    for s, r in sorted(rel.items()):
        T, P = r["temp_k"], r["press_pa"]
        a = 20.0468 * math.sqrt(T); M = r["tas_air"] / a
        qc = P * ((1 + 0.2 * M * M) ** 3.5 - 1)
        cas = 340.294 * math.sqrt(5 * ((qc / 101325 + 1) ** (2 / 7) - 1)) * 1.94384
        dive = -r["fpa_deg"]; nz = math.cos(math.radians(dive))
        model = ac.aoa_mils(cas, r["y"] * FT, nz)
        print(f"shot {s:2d} {r['weapon']:6s} KCAS {cas:4.0f} dive {dive:4.1f} alt {r['y'] * FT:6.0f}  "
              f"AoA logged {r['aoa_deg'] * MIL_PER_DEG:5.1f} mils  model {model:5.1f}  pitch-fpa "
              f"{(r['pitch_deg'] - r['fpa_deg']) * MIL_PER_DEG:5.1f}")
    json.dump(out, open("droplog_calibration.json", "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1])
