"""GAU-8 strafe reference sleds, transcribed from the 76 vFS A-10C Battle Book
("GAU-8 Z Diagrams"). Real-world / CWDS planning numbers -- the DCS gun will
differ (muzzle velocity and drag), the same way DCS bombs ran ~20-40 mils below
the book. Kept as the reference target for the strafe model.

Guns differ from bombs on the card: AOD / IHP / IAA = NA (the pipper is the
sight, there is no bomb aim-off), FUZ = NA, Qty/Int = 0. The key outputs are the
SIGHT DEPRESSION (Mils/IPP) and the bullet DTOF. Altitudes AGL in thousands of
feet; BASE/PUP and base distance in NM; H/T and XW are in mils.

DCS GAU-8 (dcs-lua-datamine 2.9.32, _G/.../shells/GAU8_30_*):
  AP (PGU-14, combat-mix primary): v0 1080 m/s, mass 0.36 kg, caliber 30 mm
  HE (PGU-13): v0 950 m/s;  TP: v0 1080 m/s;  all share the drag curve
  Shell drag cx = {0.5, 0.8, 0.9, 0.08, 2.15} =
    {Cd0 subsonic(M<<1), peak Cd0(transonic), steepness before, Cd0 supersonic(M>>1), steepness after}
    -> subsonic 0.5, transonic peak 0.8, SUPERSONIC 0.08 (bullet flies supersonic most of the way).
  The exact ED analytic form is unpublished (tuned to match TOF + terminal
  velocity), so the bullet Cd(Mach) is MEASURED from a Tacview gun-burst trace,
  not computed from these anchors. (The DART drop logger cannot trace bullets --
  gun rounds are not scriptable weapon objects; Tacview records them.)

Delivery types (3-3 5.11.2): LAS low-angle strafe (<=15, hard targets, cease 3000 ft),
LRS long-range strafe (standoff, soft/light armor), HAS high-angle strafe (>=30),
TTS two-target strafe. Cease fire 2000 ft soft / 3000 ft hard; breaking 3/9 risks frag.
Name = "GN" + dive + type (+ slant range for LRS). Gun has no DSMS profile; these are card names.
"""

# name, dive, type, base_k, base_dist_nm, base_kias, trk_k, rel_k, rel_kias, sem,
# malt_ft, dtof_s, mils, ipp, ht_mils, xw_mils, pup_nm, slant_ft
STRAFE_REF = [
    dict(name="GN 5LRS",       dive=5,  typ="LRS", base=0.9, base_dist=1.7, base_kias=275, trk=0.7, rel=0.5, rel_kias=300, sem="TLT", malt=75,   dtof=2.3, mils=47, ipp=46, ht=0.1, xw=0.8, pup=2.0, slant=None),
    dict(name="GN 5LAS",       dive=5,  typ="LAS", base=0.7, base_dist=1.4, base_kias=275, trk=0.5, rel=0.3, rel_kias=300, sem="TLT", malt=75,   dtof=1.4, mils=44, ipp=44, ht=0.1, xw=0.9, pup=1.7, slant=None),
    dict(name="GN 5TTS",       dive=5,  typ="TTS", base=1.0, base_dist=1.9, base_kias=275, trk=0.8, rel=0.6, rel_kias=300, sem="TLT", malt=75,   dtof=2.8, mils=49, ipp=48, ht=0.1, xw=0.8, pup=2.2, slant=None),
    dict(name="GN 10LRS 6K SR", dive=10, typ="LRS", base=2.0, base_dist=1.6, base_kias=275, trk=1.3, rel=1.0, rel_kias=325, sem="TLT", malt=100, dtof=1.9, mils=46, ipp=45, ht=0.1, xw=0.5, pup=1.6, slant=6000),
    dict(name="GN 10LRS 9K SR", dive=10, typ="LRS", base=2.6, base_dist=2.1, base_kias=275, trk=1.9, rel=1.6, rel_kias=325, sem="TLT", malt=100, dtof=3.3, mils=55, ipp=54, ht=0.1, xw=0.6, pup=2.1, slant=9000),
    dict(name="GN 10LRS 12K SR", dive=10, typ="LRS", base=3.3, base_dist=2.5, base_kias=250, trk=2.5, rel=2.2, rel_kias=350, sem="TLT", malt=100, dtof=5.1, mils=62, ipp=61, ht=0.1, xw=0.7, pup=2.5, slant=12000),
    dict(name="GN 20HAS",      dive=20, typ="HAS", base=4.1, base_dist=1.8, base_kias=275, trk=3.1, rel=2.5, rel_kias=325, sem="CLM", malt=1000, dtof=2.7, mils=48, ipp=47, ht=0.3, xw=0.6, pup=None, slant=None),
    dict(name="GN 30HAS",      dive=30, typ="HAS", base=6.0, base_dist=1.7, base_kias=275, trk=4.5, rel=3.6, rel_kias=310, sem="CLM", malt=1000, dtof=2.6, mils=46, ipp=45, ht=0.4, xw=0.6, pup=None, slant=None),
    dict(name="GN 45HAS",      dive=45, typ="HAS", base=9.5, base_dist=1.5, base_kias=250, trk=7.2, rel=5.9, rel_kias=350, sem="CLM", malt=1000, dtof=3.1, mils=45, ipp=44, ht=0.5, xw=0.6, pup=None, slant=None),
]
# Note: Mils/IPP (sight depression) rises with slant range for LRS (6K->46, 9K->55,
# 12K->62). HAS mils ~45-48. These are the numbers the DCS gun model must reproduce
# (expect a DCS-vs-CWDS offset, pending the Tacview measurement).
