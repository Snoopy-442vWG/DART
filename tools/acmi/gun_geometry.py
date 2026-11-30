"""Measure the GAU-8 gun-sight depression (mils vs slant range) from a Tacview
ACMI that contains both the A-10 and its rounds.

For each round: bore direction = (round muzzle velocity - firing a/c velocity),
i.e. the gun-barrel line. Then along the round's path, the angle between that
bore and the line from the firing point to each position, at the slant range to
that position, is the sight depression (gun-cross-to-pipper) at that range.
Pooled over all rounds -> measured depression(slant). No model assumptions.
"""
import sys, math
from collections import defaultdict

FT = 3.28084

def parse(path):
    """Return (ac: id->sorted[(t,x,y,z)], rounds: list[list[(t,x,y,z)]])."""
    ac = defaultdict(list); ac_is = {}
    rounds = []; cur = {}; state = {}
    t = 0.0
    for line in open(path, encoding='utf-8', errors='replace'):
        line = line.rstrip('\n')
        if not line: continue
        if line[0] == '#':
            try: t = float(line[1:])
            except ValueError: pass
            continue
        if line[0] == '-':
            cur.pop(line[1:].strip(), None); continue
        oid, _, rest = line.partition(',')
        if 'T=' not in rest: continue
        tv = rest.split('T=', 1)[1].split(',', 1)[0].split('|')
        def f(i): return tv[i] if i < len(tv) and tv[i] != '' else None
        st = state.setdefault(oid, [None, None, None])
        if f(2) is not None: st[0] = float(f(2))   # alt
        if f(6) is not None: st[1] = float(f(6))   # U
        if f(7) is not None: st[2] = float(f(7))   # V
        if None in st: continue
        pos = (t, st[1], st[0], st[2])
        if 'Name=A-10C_2' in rest or 'Pilot=Snoopy' in rest or 'Pilot=Stash' in rest:
            ac_is[oid] = True
        if ac_is.get(oid):
            ac[oid].append(pos)
        if 'Projectile+Shell' in rest and 'GAU8_30' in rest:
            if oid not in cur or 'Type=' in rest:
                rounds.append([]); cur[oid] = len(rounds) - 1
            rounds[cur[oid]].append(pos)
        elif oid in cur:
            rounds[cur[oid]].append(pos)
    for k in ac: ac[k].sort()
    return ac, rounds

def vel_at(track, t):
    """Interpolated velocity (finite diff) of an a/c track at time t."""
    best = None
    for (t1,x1,y1,z1),(t2,x2,y2,z2) in zip(track, track[1:]):
        if t1 <= t <= t2 + 0.3 and t2 > t1:
            return ((x2-x1)/(t2-t1),(y2-y1)/(t2-t1),(z2-z1)/(t2-t1)), (x1,y1,z1)
        if best is None or abs(t1-t) < best[0]:
            best = (abs(t1-t), (t1,x1,y1,z1),(t2,x2,y2,z2))
    if best:
        _,(t1,x1,y1,z1),(t2,x2,y2,z2)=best
        if t2>t1: return ((x2-x1)/(t2-t1),(y2-y1)/(t2-t1),(z2-z1)/(t2-t1)),(x1,y1,z1)
    return None, None

def seedv(pts):
    n=len(pts); tm=sum(p[0] for p in pts)/n
    def sl(k):
        mk=sum(q[k] for q in pts)/n; den=sum((p[0]-tm)**2 for p in pts)
        return sum((p[0]-tm)*(p[k]-mk) for p in pts)/den if den else 0
    return (sl(1),sl(2),sl(3))

def main(path):
    ac, rounds = parse(path)
    print(f"{len(ac)} A-10 tracks, {len(rounds)} rounds")
    bins = defaultdict(list)
    used = 0
    for tr in rounds:
        if len(tr) < 8: continue
        if any(math.dist(a[1:],b[1:])>200 for a,b in zip(tr,tr[1:])): continue
        ft, fx, fy, fz = tr[0]
        v0 = seedv(tr[:4]); s0 = math.sqrt(sum(c*c for c in v0))
        if s0 < 900: continue                      # fresh muzzle
        # firing aircraft = nearest a/c at fire time
        best=None
        for aid, atr in ac.items():
            av, apos = vel_at(atr, ft)
            if av is None: continue
            d = math.dist((fx,fy,fz), apos)
            if best is None or d < best[0]: best=(d, av)
        if best is None or best[0] > 80: continue   # must be at the gun
        av = best[1]
        bore = (v0[0]-av[0], v0[1]-av[1], v0[2]-av[2])
        bl = math.sqrt(sum(c*c for c in bore))
        if not (900 < bl < 1250): continue          # ~muzzle magnitude
        bh = (bore[0]/bl, bore[1]/bl, bore[2]/bl)
        # "up" projected perpendicular to the bore -> vertical axis in the bore plane
        udot = bh[1]                               # up=(0,1,0) dot bore
        up_p = (-udot*bh[0], 1-udot*bh[1], -udot*bh[2])
        upl = math.sqrt(sum(c*c for c in up_p))
        uph = (up_p[0]/upl, up_p[1]/upl, up_p[2]/upl)
        used += 1
        for (t,x,y,z) in tr[1:]:
            rel=(x-fx,y-fy,z-fz); R=math.sqrt(sum(c*c for c in rel))
            if R < 150: continue
            along = rel[0]*bh[0]+rel[1]*bh[1]+rel[2]*bh[2]
            vert  = -(rel[0]*uph[0]+rel[1]*uph[1]+rel[2]*uph[2])  # +ve = below bore
            mils = math.atan2(vert, along)*1000      # vertical drop below bore
            slant_ft=R*FT
            if slant_ft>14000: break
            bins[round(slant_ft/500)*500].append(mils)
    print(f"used {used} rounds")
    print(f"{'slant_ft':>8} {'n':>4} {'mils':>6}")
    for s in sorted(bins):
        v=bins[s]
        if len(v)>=20: print(f"{s:8d} {len(v):4d} {sum(v)/len(v):6.1f}")

if __name__ == "__main__":
    main(sys.argv[1])
