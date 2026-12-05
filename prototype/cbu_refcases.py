"""CBU-87 reference Z-sleds transcribed from the 76 vFS A-10C Battle Book
("CBU-87 Z Diagrams" page). These are the battle-book / real-world planning
numbers. They are kept as the reference target for CBU calibration; the DCS
dispenser drag is NOT yet fit, so the engine will not reproduce these exactly
until we fly CBU-87 test drops and reconstruct Cd(Mach) (same method as Mk-82).

Altitudes are AGL in thousands of feet (height above target). Distances NM.
Profile names are verbatim from the battle book (see note on the "E"/"HD"
segments at the bottom). HOF is NOT printed on the cards.

CBU-87 suggested DSMS settings (same book): HOF G (1800), SPIN 3 (1000),
TIMER S (2.23), Mode RS/2. No CBU-97 Z-diagram is published in this book.
"""

# name, dive, qty, base_k, base_dist_nm, base_kias, trk_k, rel_k, rel_kias,
# aod_ft, ihp_mils, iaa_deg, sem, malt_ft, dtof_s, qty_int_ft, ht, mils, ipp, xw
CBU87_REF = [
    dict(name="87E20HD2", dive=20, qty=2, base=4.1, base_dist=1.3, base_kias=275,
         trk=3.1, rel=2.5, rel_kias=325, aod=3000, ihp=215, iaa=10, sem="CLM",
         malt=1000, dtof=11.1, interval=60, ht=2.6, mils=274, ipp=59, xw=4.1),
    dict(name="87E20HD4", dive=20, qty=4, base=4.3, base_dist=1.4, base_kias=275,
         trk=3.3, rel=2.7, rel_kias=325, aod=3300, ihp=220, iaa=10, sem="CLM",
         malt=1000, dtof=11.4, interval=30, ht=2.5, mils=277, ipp=56, xw=3.9),
    dict(name="87E30HD2", dive=30, qty=2, base=5.7, base_dist=1.3, base_kias=250,
         trk=4.2, rel=3.3, rel_kias=350, aod=1800, ihp=175, iaa=8, sem="CLM",
         malt=1000, dtof=10.1, interval=60, ht=2.6, mils=219, ipp=44, xw=3.3),
    dict(name="87E30HD4", dive=30, qty=4, base=6.0, base_dist=1.4, base_kias=275,
         trk=4.5, rel=3.6, rel_kias=350, aod=2000, ihp=182, iaa=8, sem="CLM",
         malt=1000, dtof=10.5, interval=30, ht=2.5, mils=224, ipp=42, xw=3.2),
    dict(name="87E45HD2", dive=45, qty=2, base=14.3, base_dist=1.9, base_kias=250,
         trk=11.1, rel=8.8, rel_kias=350, aod=2900, ihp=191, iaa=9, sem="CLM",
         malt=4500, dtof=14.6, interval=60, ht=2.5, mils=239, ipp=44, xw=2.3),
    dict(name="87E45HD4", dive=45, qty=4, base=14.8, base_dist=1.9, base_kias=275,
         trk=11.6, rel=9.3, rel_kias=350, aod=3100, ihp=196, iaa=8, sem="CLM",
         malt=4500, dtof=15.1, interval=30, ht=2.5, mils=239, ipp=43, xw=2.3),
]

# Naming resolved (76 vFS Fig 3.1 + 476 TTP HOF table): "87E30HD2" =
#   "87"  CBU-87 (weapon code; official 3rd char is blank)
#   "E"   HOF setting letter (E = 1200 ft) inserted in that blank 3rd char
#   "30"  dive angle
#   "HD"  high-drag delivery category (blunt dispenser)
#   "2"   quantity
# The suggested-settings page lists HOF G(1800); these cards were built at
# E(1200). Both are TTP-sanctioned ("E-1200' or G-1800'"). HOF does not change the
# sled (ground-impact sight solution) -- only MALT/arming and pattern.
# engine.cbu_dsms_name() reproduces this naming.

if __name__ == "__main__":
    # Plumbing smoke test: the HOF-aware solver produces a CBU sled end-to-end.
    # NOTE: numbers are PROVISIONAL (drag not yet fit to DCS) — not a validation.
    from engine import Aircraft, SledInput, cbu_87, solve_sled, dsms_name
    ac = Aircraft(dcs=True)
    for c in CBU87_REF:
        w = cbu_87()  # HOF G(1800)
        inp = SledInput(w, c["dive"], c["rel"] * 1000, c["rel_kias"], c["rel_kias"] - 60,
                        c["base_kias"], c["qty"], c["interval"], tgt_elev=0,
                        min_alt=c["malt"], weapon_code="CBU87")
        r = solve_sled(inp, ac)
        print(f"{c['name']}: eng mils {r['mils']:.0f} (ref {c['mils']})  "
              f"ihp {r['ihp']:.0f} (ref {c['ihp']})  aod {r['aod']:.0f} (ref {c['aod']})  "
              f"base {r['base']/1000:.1f} (ref {c['base']})")
