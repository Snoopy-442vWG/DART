"""Build the DART v1.0.1 tester checklist as a PDF."""
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, black, white
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle,
    KeepTogether, ListFlowable, ListItem, HRFlowable,
)

# ---- Palette (DART silver + the title-bar blue) ----
DART_BLUE = HexColor("#0a1aa0")
DART_SILVER = HexColor("#c0c0c0")
TITLE_BG_TOP = HexColor("#1d6fb8")
HEADER_BG = HexColor("#dfe8f5")
MUTED = HexColor("#555555")
BOX_BORDER = HexColor("#808080")

PAGE_W, PAGE_H = LETTER

styles = getSampleStyleSheet()

H1 = ParagraphStyle(
    "H1", parent=styles["Heading1"], fontName="Helvetica-Bold",
    fontSize=16, leading=19, spaceBefore=14, spaceAfter=4,
    textColor=DART_BLUE,
)
H2 = ParagraphStyle(
    "H2", parent=styles["Heading2"], fontName="Helvetica-Bold",
    fontSize=12, leading=14, spaceBefore=10, spaceAfter=3,
    textColor=DART_BLUE,
)
BODY = ParagraphStyle(
    "Body", parent=styles["BodyText"], fontName="Helvetica",
    fontSize=10, leading=13, spaceBefore=0, spaceAfter=4,
    textColor=black, alignment=TA_LEFT,
)
MUTEDS = ParagraphStyle(
    "Muted", parent=BODY, fontSize=9, leading=11, textColor=MUTED,
)
CHECKBOX = ParagraphStyle(
    "Checkbox", parent=BODY, fontSize=10, leading=14, leftIndent=18,
    firstLineIndent=-18, spaceAfter=3,
)
# Sub-bullet under a checkbox item -- indented further, no square.
SUBBULLET = ParagraphStyle(
    "SubBullet", parent=BODY, fontSize=9.5, leading=12, leftIndent=42,
    firstLineIndent=-12, spaceAfter=2, textColor=HexColor("#333333"),
)
INTRO = ParagraphStyle(
    "Intro", parent=BODY, fontSize=10, leading=14, spaceAfter=6,
)
CALLOUT = ParagraphStyle(
    "Callout", parent=BODY, fontSize=10, leading=13, spaceAfter=0,
    textColor=black,
)

def cb(text):
    """One empty-square check item."""
    return Paragraph(f'<font face="Helvetica" size="12">&#9744;</font>&nbsp;&nbsp;{text}', CHECKBOX)

def sub(text):
    """Indented sub-bullet under the previous checkbox."""
    return Paragraph(f'&#8211;&nbsp;{text}', SUBBULLET)

def callout_box(title, body_para_list):
    """A boxed callout (title bar + body)."""
    inner = [[Paragraph(f'<b>{title}</b>', ParagraphStyle(
        "CalloutTitle", parent=BODY, fontSize=10.5, leading=13,
        textColor=white, fontName="Helvetica-Bold",
    ))]] + [[p] for p in body_para_list]
    t = Table(inner, colWidths=[6.5 * inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, 0), DART_BLUE),
        ("TEXTCOLOR", (0, 0), (0, 0), white),
        ("BACKGROUND", (0, 1), (-1, -1), HEADER_BG),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("BOX", (0, 0), (-1, -1), 0.75, BOX_BORDER),
        ("LINEBELOW", (0, 0), (-1, 0), 0.5, BOX_BORDER),
    ]))
    return t

# ---- Page header/footer ----
def on_page(canvas, doc):
    canvas.saveState()
    # Title bar across the top
    canvas.setFillColor(TITLE_BG_TOP)
    canvas.rect(0, PAGE_H - 0.55 * inch, PAGE_W, 0.55 * inch, stroke=0, fill=1)
    canvas.setFillColor(white)
    canvas.setFont("Helvetica-Bold", 14)
    canvas.drawString(0.6 * inch, PAGE_H - 0.37 * inch,
                      "DART v1.0.1  —  Tester Checklist")
    canvas.setFont("Helvetica", 9)
    canvas.drawRightString(PAGE_W - 0.6 * inch, PAGE_H - 0.37 * inch,
                           "Delivery Analysis & Reference Tool  —  A-10C")
    # Footer
    canvas.setFillColor(MUTED)
    canvas.setFont("Helvetica", 8.5)
    canvas.drawString(0.6 * inch, 0.4 * inch,
                      "DART is released under GPLv3  —  github.com/Snoopy-442vWG/DART")
    canvas.drawRightString(PAGE_W - 0.6 * inch, 0.4 * inch,
                           f"Page {doc.page}")
    canvas.restoreState()

doc = SimpleDocTemplate(
    "/home/claude/wdp/docs/DART_v1.0.1_Tester_Checklist.pdf",
    pagesize=LETTER,
    leftMargin=0.6 * inch, rightMargin=0.6 * inch,
    topMargin=0.75 * inch, bottomMargin=0.6 * inch,
    title="DART v1.0.1 Tester Checklist",
    author="442 vWG / Snoopy",
)

story = []

# -------------------- Intro --------------------
story.append(Paragraph(
    "v1.0.1 is a big polish pass driven by last round's feedback. Please run through "
    "the checklist below and flag anything that looks off. The flight-validation section "
    "is the one that matters most — DART's numbers need to be flyable against proper "
    "476 TTP 3-3 §5.7 canopy references, not just internally consistent.",
    INTRO,
))

story.append(callout_box("Install", [
    Paragraph(
        "Download <b>DART Installer.exe</b> from the Releases page on GitHub. The installer "
        "upgrades v1.0.0 in place — no need to uninstall first. Per-user install, no admin. "
        "Requires Windows 10/11 and the Microsoft Edge WebView2 Runtime (pre-installed on "
        "Windows 11 and up-to-date Windows 10). SmartScreen may flag the installer on first "
        "download; click <b>More info → Run anyway</b>.",
        CALLOUT,
    ),
]))
story.append(Spacer(1, 10))

# -------------------- Part 1 --------------------
story.append(Paragraph("Part 1 — Install &amp; first look", H1))
story.append(Paragraph("<i>5 minutes, at your desk, no DCS needed.</i>", MUTEDS))
for item in [
    "Installer completes without any Windows errors after SmartScreen's \"Run anyway\".",
    "Desktop shortcut shows the <b>DART crosshair</b> icon (not a generic page).",
    "Start Menu → DART shows the crosshair.",
    "Windows Settings → Apps → Installed apps lists <b>DART 1.0.1</b> with the "
    "crosshair and publisher <b>442 vWG by Snoopy</b>.",
    "DART launches <b>maximized</b> (fills your monitor). Title bar is reachable; window is draggable.",
    "Upper-right shows <b>v1.0.1</b>; ABOUT shows v1.0.1 and GPLv3.",
    "Links in ABOUT (Discord, gnu.org, 476 vFG, GitHub release) open in your default browser, "
    "not inside DART.",
    "If you had v1.0.0 installed, the Saved Profiles list survived the upgrade.",
]:
    story.append(cb(item))

# -------------------- Part 2 --------------------
story.append(Paragraph("Part 2 — UI pass", H1))
story.append(Paragraph("<i>10 minutes, at your desk, no DCS needed.</i>", MUTEDS))

for item in [
    "<b>Tooltips.</b> Hover any field label (TYPE, DIVE ANGLE, FLOOR OVRD, IHP, DTOF, "
    "anything) — a tooltip appears explaining the field. Report any tooltip that reads wrong.",
    "<b>FAQ pop-outs.</b> Open the three reference windows: <b>Z-SLED FAQ</b>, "
    "<b>POP-UP FAQ</b> (header-row buttons on the Z-Sled and Pop-up cards), and "
    "<b>DEFINITION</b> (next to PROFILE NAME). Each should open as its own OS window "
    "you can drag to another monitor. Main DART stays interactive while they are open.",
    "<b>Diagram pop-outs.</b> Open the three diagram pop-outs: <b>Pop-out</b> buttons on "
    "the Z-Sled, Pop-up, and Side Profile cards. Separate windows, sized to each diagram's "
    "aspect ratio. Side Profile pop-out should show the aircraft/terrain base image, not "
    "just text.",
    "<b>Ghosted buttons.</b> With MK-82LD + BOX PATTERN entry, <b>Download Pop-up PNG</b> "
    "and <b>Download Side Profile PNG</b> should be greyed out. Switch to DIRECT POP "
    "— both go un-greyed. Switch back to BOX PATTERN and click a greyed button anyway "
    "— alert says “only available for pop-up entries”.",
    "<b>Pop-up card MSL labels.</b> Pop-up card shows PD, APEX, PICKLE all labeled "
    "<b>MSL</b>. (v1.0.0 had PD/APEX silently AGL and PICKLE silently MSL — report "
    "if you see any of them without a label.)",
    "<b>Z-sled altitudes.</b> BASE / TRACK / RELEASE / ABORT / RECOVERY all labeled "
    "<b>MSL</b>. MIN RECOVERY and RUN-IN ALT labeled <b>AGL</b>.",
    "<b>Live re-derive.</b> Set TARGET ELEV to 2000. Every MSL altitude re-derives live, "
    "no refresh needed.",
    "<b>Saved Profiles.</b> Save a profile, delete it, verify the count updates.",
    "<b>JAFDTC export.</b> Export a profile to JAFDTC, load it into A-10C DSMS, confirm "
    "MIN ALT / FUZE / TOF / munition match what DART showed.",
]:
    story.append(cb(item))

story.append(PageBreak())

# -------------------- Part 3 --------------------
story.append(Paragraph("Part 3 — Flight validation", H1))
story.append(Paragraph("<i>One or two DCS sorties. This is the one that matters most.</i>", MUTEDS))

story.append(Paragraph(
    "Fly the DART sled and pop numbers against <b>476 TTP 3-3 §5.7 canopy references</b>. "
    "The goal is to confirm that what DART tells you to fly is actually flyable with good pilot "
    "technique using the TTP's Figure 5-25 canopy rail references, Figure 5-26 roll-in target "
    "placement, Figure 5-33/34 base-leg pop-up canopy references, and Figure 5-35 10° LAHD "
    "canopy references.",
    BODY,
))
story.append(Paragraph(
    "Use BDU-33 (inert training round) or a BDU-50 variant against a known range target with "
    "known elevation. <b>For each profile below, set TARGET ELEV in DART to the actual range "
    "target elevation, fly the profile as DART describes it, and record hit location and any "
    "mismatches.</b>",
    BODY,
))
story.append(Spacer(1, 4))

# Flight profiles
story.append(Paragraph("Bombs", H2))

story.append(cb(
    "<b>BDU-33 10° LAHD</b> (the default profile). Use the canopy references from TTP "
    "Figure 5-35. Confirm:"
))
for s in [
    "PUP altitude + distance match where you can first see the target with the correct "
    "AON per the figure.",
    "Pull 3G wings-level to climb angle = 5° higher than planned dive (per §5.7.6.1).",
    "APEX altitude roughly matches what DART shows.",
    "PDP target placement (PTP) picture matches Figure 5-35.",
    "Roll out on dive line at TRACK altitude matches DART's TRACK ALT.",
    "DRC placement 2–5 mils above target at track altitude (§5.7.5.5) gives a hit near PICKLE.",
    "MILS/IPP in DART matches your DSMS profile's computed IPP.",
]:
    story.append(sub(s))

story.append(cb(
    "<b>BDU-50LD 20° LALD</b> straight-in. Roll in from BASE at the DART-stated altitude, "
    "confirm:"
))
for s in [
    "AOD places the AOP where TTP Figure 5-26 says it should land in the HUD.",
    "IHP and IPP match DART.",
    "Pickle at RELEASE ALT lands within normal bombing error of target.",
]:
    story.append(sub(s))

story.append(cb(
    "<b>HADB 45° DB</b> (the HADB sled fix). Confirm MIN RECOVERY shows ~4500 AGL and the "
    "sled altitudes are higher than they were in v1.0.0. If you still see HADB with recovery "
    "around 2000 MSL on a sea-level target, that is the old bug returning."
))

story.append(Paragraph("Guns", H2))

story.append(cb(
    "<b>GAU-8 10 LRS strafe</b> (TP ammo). Fly the pass at DART's base altitude and airspeed. "
    "Confirm:"
))
for s in [
    "MILS/IPP on sled matches DSMS.",
    "Open-fire slant range per Hawgsmoke convention produces hits on target.",
    "Abort altitude cue aligns with DART's ABORT ALT (should be ~75 ft AGL per §5.5.1.2 for LRS).",
]:
    story.append(sub(s))

story.append(cb("<b>GAU-8 30 HAS</b> at 45° dive. Verify:"))
for s in [
    "MIN RECOVERY = 1500 ft AGL per §5.5.1.4 (dive &gt; 30°).",
    "MRA ~1500 agrees with what DART shows.",
    "Track time 4.5 sec for the 3-second mils check per §5.5.1.4.",
]:
    story.append(sub(s))

story.append(Paragraph("Rockets", H2))

story.append(cb(
    "<b>Hydra-70 CRV-7 LAR 10°</b>. Fly to DART's release parameters, verify pipper placement "
    "and hits."
))
story.append(cb(
    "<b>APKWS AGR-20A LAR</b>. Sight picture reuses the validated M151 CCIP solution; verify "
    "the sight sits where expected and the guided launch envelope closes to a hit."
))

story.append(Paragraph("Pop-up patterns", H2))

story.append(cb(
    "<b>BDU-33 10° LAHD DIRECT POP</b>. Set DART to DIRECT POP, RUN-IN ALT 300. Fly from "
    "DART's stated IP distance at RUN-IN ALT, hit ACTION point with 3G pull per §5.7.6.1:"
))
for s in [
    "Climb angle = planned dive + 5° (DART's “CLIMB” degrees should match this convention).",
    "APEX altitude in DART is flyable.",
    "PDP canopy picture per Figure 5-35 (nose comes down to establish the planned dive).",
    "Roll out on final dive line, pickle at DART's RELEASE ALT.",
    "SEM CLM per Figure 5-37 — 4 G in 2 sec, reduce G at 20° climb, egress at 30°.",
]:
    story.append(sub(s))

story.append(cb(
    "<b>BDU-33 10° LAHD INDIRECT POP</b> with 45° OFFSET DIR LEFT. Fly from IP at "
    "RUN-IN ALT:"
))
for s in [
    "ACTION heading change matches DART's OFFSET HEADING.",
    "ACTION → PUP distance matches DART's <b>ACTION NM</b>.",
    "After PUP, roll back right onto attack heading (DART's ATTACK HEADING).",
    "Rest of the profile flies like the direct pop.",
]:
    story.append(sub(s))

story.append(PageBreak())

# -------------------- Part 4 --------------------
story.append(Paragraph("Part 4 — AGL / MSL cross-check against the Z-Sled FAQ", H1))
story.append(Paragraph(
    "Pick any sled. Compare what the Z-Sled card shows against the Z-Sled FAQ definitions "
    "(open the FAQ pop-out and keep it on a second monitor). <b>Flag any field where the "
    "card unit doesn't match the FAQ's stated unit.</b> We did a full sweep for v1.0.1, but "
    "a fresh set of eyes will catch what we missed.",
    BODY,
))
story.append(Spacer(1, 4))
story.append(cb(
    "Scan the Z-Sled card for AGL/MSL mismatches against the FAQ. Note any you find."
))
story.append(cb(
    "Scan the Pop-up card for AGL/MSL mismatches against the Pop-up FAQ."
))
story.append(cb(
    "Scan the Side Profile card. Each waypoint should show AGL on one line and MSL in "
    "red on the next line."
))

# -------------------- Part 5 --------------------
story.append(Paragraph("Part 5 — Bug reporting", H1))
story.append(Paragraph(
    "When reporting a bug, please include:",
    BODY,
))
story.append(Spacer(1, 2))
numbered = [
    "<b>What you did</b> — step by step, including munition / dive angle / entry / "
    "target elev / any field you changed.",
    "<b>What DART showed</b> — screenshot of the Z-sled card AND the delivery-parameters "
    "section.",
    "<b>What you expected</b> — ideally with a TTP section or Hawgsmoke / Battle Book "
    "card reference.",
    "<b>Flight validation (if applicable)</b> — what the hit looked like, canopy picture "
    "at each waypoint.",
    "<b>Tacview recording</b> — attach the <b>.acmi</b> file from the sortie. Tacview is "
    "far more useful than a screenshot for flight-validation bugs: it lets us replay the "
    "attack, drop the exact ballistic trajectory into a timeline, and compare the released "
    "weapon's track to what DART said it should be. If the file is too big to upload to Discord "
    "directly, zip it or drop it in a cloud share and post the link.",
]
for i, text in enumerate(numbered, 1):
    p = Paragraph(f"<b>{i}.</b>&nbsp;&nbsp;{text}", ParagraphStyle(
        "Num", parent=BODY, leftIndent=18, firstLineIndent=-18, spaceAfter=4,
    ))
    story.append(p)

story.append(Spacer(1, 4))
story.append(Paragraph(
    "Screenshots &gt; descriptions. Tacview &gt; screenshots for flight-validation bugs. If "
    "DART is doing the wrong thing, I need to see the inputs AND the outputs to reproduce.",
    BODY,
))
story.append(Spacer(1, 4))

story.append(callout_box("DevTools", [
    Paragraph(
        "v1.0.1 ships with WebView2 DevTools disabled and the diagnostic error strip removed. "
        "If you hit a reproducible bug where you'd want to inspect the page yourself, ping "
        "<b>Snoopy</b> on Discord and a diagnostic build with DevTools re-enabled can be sent.",
        CALLOUT,
    ),
]))

story.append(Spacer(1, 10))
story.append(HRFlowable(width="100%", thickness=0.5, color=BOX_BORDER))
story.append(Spacer(1, 6))
story.append(Paragraph(
    "<b>Thanks for flying the beta.</b> The more pilots run this against real DCS sorties "
    "with proper TTP technique, the faster we find the spots where the math doesn't match "
    "the jet.",
    BODY,
))
story.append(Paragraph(
    "— Snoopy / 442 vWG",
    ParagraphStyle("Sig", parent=BODY, alignment=TA_LEFT, textColor=MUTED,
                   fontSize=9, spaceBefore=2),
))

doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print("OK")
