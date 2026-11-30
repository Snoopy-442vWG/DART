"""Reconstruct GAU-8 bullet Cd(Mach) from a Tacview ACMI (shells = GAU8_30_*).

ACMI 2.x text: '#t' sets frame time; 'id,T=lon|lat|alt|roll|pitch|yaw|U|V|hdg,...'
updates an object (blank |fields| carry forward). U,V are native metres; alt is
metres ASL. Tacview reuses ids, so a new round starts at each line that
(re)declares Type=Projectile+Shell. Method as for the bombs: velocity by finite
difference, drag accel = a - g, Cd = 2(D/m)m/(rho V^2 A), binned by Mach.
"""
import sys, math
from collections import defaultdict

M_SHELL, CAL = 0.36, 0.030
A = math.pi / 4 * CAL ** 2
G = 9.80665
T0_C = 18.0                      # ACMI sea-level temperature

def isa(h):                      # 18 C sea level, standard lapse
    T = (273.15 + T0_C) - 0.0065 * h
    p = 101325.0 * (T / (273.15 + T0_C)) ** 5.25588
    return p / (287.05 * T), math.sqrt(1.4 * 287.05 * T)

def parse(path):
    tracks = []          # list of list of (t,x,y,z)
    cur = {}             # id -> current track index
    state = {}           # id -> [alt,U,V]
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
        head, _, rest = line.partition(',')
        oid = head
        if 'T=' not in rest: continue
        is_shell = 'Projectile+Shell' in rest and 'GAU8_30' in rest
        # extract T field
        tv = rest.split('T=', 1)[1].split(',', 1)[0].split('|')
        def f(i):
            return tv[i] if i < len(tv) and tv[i] != '' else None
        alt, U, V = f(2), f(6), f(7)
        st = state.setdefault(oid, [None, None, None])
        if alt is not None: st[0] = float(alt)
        if U is not None:   st[1] = float(U)
        if V is not None:   st[2] = float(V)
        if st[0] is None or st[1] is None or st[2] is None: continue
        if is_shell and (oid not in cur or 'Type=' in rest):
            tracks.append([]); cur[oid] = len(tracks) - 1
        if oid in cur:
            tracks[cur[oid]].append((t, st[1], st[0], st[2]))
    return [tr for tr in tracks if len(tr) >= 6]

def main(path):
    tracks = parse(path)
    print(f"{len(tracks)} shell tracks, {sum(len(t) for t in tracks)} samples")
    bins = defaultdict(list); v0s = []
    for tr in tracks:
        # muzzle speed estimate from first good pair
        for (t1,x1,y1,z1),(t2,x2,y2,z2) in zip(tr, tr[1:]):
            dt = t2 - t1
            if dt <= 0: continue
            vx,vy,vz = (x2-x1)/dt,(y2-y1)/dt,(z2-z1)/dt
            V = math.sqrt(vx*vx+vy*vy+vz*vz)
            if V > 1500 or V < 150: continue
            v0s.append(V); break
        for (t1,x1,y1,z1),(t2,x2,y2,z2),(t3,x3,y3,z3) in zip(tr,tr[1:],tr[2:]):
            dt1,dt2 = t2-t1, t3-t2
            if dt1<=0 or dt2<=0 or dt1>0.5 or dt2>0.5: continue
            v1=((x2-x1)/dt1,(y2-y1)/dt1,(z2-z1)/dt1)
            v2=((x3-x2)/dt2,(y3-y2)/dt2,(z3-z2)/dt2)
            tm=(dt1+dt2)/2
            vx,vy,vz=(v1[0]+v2[0])/2,(v1[1]+v2[1])/2,(v1[2]+v2[2])/2
            V=math.sqrt(vx*vx+vy*vy+vz*vz)
            ax,ay,az=(v2[0]-v1[0])/tm,(v2[1]-v1[1])/tm,(v2[2]-v1[2])/tm
            # drag = a - gravity (on y/alt)
            decel = -((ax)*vx + (ay+G)*vy + (az)*vz)/V
            rho,a = isa(y2)
            cd = 2*decel*M_SHELL/(rho*V*V*A)
            M = V/a
            if 0 < cd < 2 and 0.5 < M < 3.6:
                bins[round(M*10)/10].append(cd)
    if v0s:
        v0s.sort(); print(f"muzzle+ac speed: median {v0s[len(v0s)//2]:.0f} m/s  (n={len(v0s)})")
    print(f"{'Mach':>5} {'n':>4} {'Cd':>7}")
    for M in sorted(bins):
        v=bins[M]
        if len(v)>=8: print(f"{M:5.1f} {len(v):4d} {sum(v)/len(v):7.3f}")

if __name__ == "__main__":
    main(sys.argv[1])
