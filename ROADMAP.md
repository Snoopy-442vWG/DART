# DART Roadmap

Deferred items captured during v1.0.1 shakedown. Items get re-prioritised
as feedback comes in. Items that have shipped on `main` for the next
release are moved under "Done on main (awaiting next release tag)".

## Done on main (awaiting next release tag)

v1.0.2 WIP. Pushed to `main` only; cherry-picks to `442-vWG-1.0.0` happen
when the release is cut.

### Quick wins (items 1-5)
- [x] **Zoom-out background** — `html` now `var(--silver)` to match body
      so WebView2 zoom-out no longer exposes Chromium's `#f0f0f0`.
- [x] **Mention Claude in About** — folded inline with the 442 vWG
      Discord line.
- [x] **Icon cache workaround** — documented in the README's
      Troubleshooting section (uninstall + `ie4uinit.exe -show` +
      reinstall).
- [x] **Click a saved profile to reload into the form** — `captureFormSnapshot`
      / `applyFormSnapshot` pair; saved rows marked `.prow-click` with
      hover highlight; legacy v1.0.1 rows (no snapshot) stay in the
      list with a one-line note on click.
- [x] **Save toast** — refactored `showSaveToast` into generic `showToast`;
      profile saves and loads both toast now.

### Medium effort (item 6)
- [x] **Hover tooltips on sled abbreviations** — SVG `<title>` children
      attached at page load via a JS sweep over the Z-Sled / Pop-up /
      Side Profile `<text>` elements. Covers AOD, IHP, IPP, ITP, IAA,
      SEM, MTOF, DTOF, MIN ALT, FUZE, QTY/INT, H/T, MILS/IPP, XW, PUP,
      ACTION, PDP, PD, APEX, PICKLE, RA, MRA, TARGET. New abbreviations
      only need a single entry in the `SVG_TOOLTIPS` map at the bottom
      of the main script.

### Features (items 9, 10)
- [x] **Multi-profile selection → CSV export.** Saved Profiles rows now
      carry a checkbox; `Export Selected (CSV)` button in the overlay
      footer produces a one-row-per-profile mission card with munition,
      dive, type, entry, altitudes (BASE/TRACK/RELEASE/RECOVERY/ABORT
      MSL + MIN ALT AGL), speeds, MILS/IHP/IPP, AOD/IAA, DTOF/MTOF,
      H/T, XW, SEM, fuze, stick length, pop distances / time, and G
      loading at each pop waypoint. CSV opens directly in Excel / Google
      Sheets / Numbers. UTF-8 with BOM so Excel on Windows picks up
      encoding correctly. Legacy v1.0.1 profiles (no snapshot) show the
      checkbox disabled and get skipped with a note. XLSX export was in
      the original scope but deferred -- CSV covers the use case and a
      pure-client XLSX would mean bundling SheetJS (~200 kB) for little
      added value beyond what Excel does with a .csv.
- [x] **G loading at each pop waypoint.** Side-profile card now shows a
      bold blue G reading beneath each waypoint block (ACTION, PUP, PDP,
      APEX, RA, MRA). Values come from `solvePopup`: PUP and PDP G are
      the arc-design G (nPop = 3.0), ACTION is 1.5 G for indirect pop /
      1.0 G for direct, APEX and RA are 1.0 G (unloaded crest / unloaded
      pickle), MRA is 4.0 G per the CLM/TLT SEM definition.

### Design / UX (item 11)
- [x] **Night-kneeboard mode for diagrams.** Toolbar button `Night: Off`
      / `Night: On` toggles a `body.night-mode` class that inverts the
      Z-Sled / Pop-up / Side Profile cards via CSS `filter: invert(1)
      hue-rotate(180deg)` so red TARGET stays red. Setting persists in
      localStorage so the choice survives relaunches. PNG downloads
      apply the same filter when rendering to canvas, and pop-out
      windows carry the mode too -- so what ends up on the kneeboard
      (printed PNG or displayed pop-out) matches what is on screen.
      The form fields are intentionally unchanged (silver + green edit
      colors are important for accuracy during planning).

### Deferred to v1.1 or later
- [ ] **Pop-up and Side Profile always visible**, with a placeholder
      graphic when the current entry isn't a pop. The tester's instinct
      was that these are part of the output you look at, so hiding them
      until POP is picked felt like a bug. Design change -- consult more
      pilots first.
- [ ] **Full dark-theme app chrome.** v1.0.2 inverts the diagram cards
      for night-kneeboard use; a complete dark-theme pass (form fields,
      ABOUT, FAQ, title bar, pop-out and FAQ window backgrounds, saved-
      profile list) is a larger design exercise that we're deferring
      until pilots say the diagram-only mode is insufficient.

## From Paul / other sources

### v1.0.2+ — Code signing via SignPath.io (in progress)

**Status (2026-12-08):** workflow + application draft committed on `main`.
Awaiting Paul to submit the SignPath OSS application, SignPath approval
(1-2 weeks), and SignPath portal setup. Once secrets are configured in
GitHub, the next `vX.Y.Z` tag ships signed automatically.

**Decision (2026-12-08):** v1.0.1 ships unsigned. Code signing comes in for
v1.0.2 and every release after.

Context: a fresh install of `DART Installer.exe` triggers Windows SmartScreen's
"Windows protected your PC" warning because the file is unsigned and has no
download reputation. Testers click "More info -> Run anyway" to get past it,
but it is a scary dialog for new users and will stay that way indefinitely at
DART's current user-base size (reputation builds from aggregate downloads).

The fix is an Extended Validation (EV) code-signing certificate. EV certs
grant instant SmartScreen reputation, so a signed `DART Installer.exe`
installs with no warning on any Windows machine. The commercial market
price is $300-700/year.

**SignPath.io** runs a free code-signing service for open-source projects.
DART qualifies on all three of their criteria: GPLv3 licence, public repo
at github.com/Snoopy-442vWG/DART, non-commercial hobby project. SignPath
signs with their own EV cert and provides a signing API that plugs into
GitHub Actions.

Work to do:

1. [x] **Draft the SignPath application text.** Committed as
   `docs/SIGNPATH_APPLICATION.md` — copy into the signpath.io/open-source
   form when ready.

2. [x] **GitHub Actions workflow.** Committed as
   `.github/workflows/release.yml` with a brief overview in
   `.github/workflows/README.md`. Triggers on a `vX.Y.Z` tag push:
   validates versions match the tag, builds DART, compiles the Inno
   Setup installer, submits it to SignPath, waits for the signed
   artifact, creates the GitHub Release with the signed installer
   attached, and auto-populates the release body from the matching
   CHANGELOG section.

3. [x] **Update `BUILD_AND_PUBLISH_DART.md`.** PART 3 now carries an
   "AUTOMATIC in v1.0.2+" note at the top pointing to PART 5. PART 5
   rewritten for the tag-push flow (bump versions in three files,
   commit, tag, push, watch the Actions run). New PART 6 walks through
   the one-time SignPath application + portal setup + GitHub secrets.

4. [ ] **Paul: submit the SignPath application** at
   signpath.io/open-source using the draft text. Approval 1-2 weeks.

5. [ ] **Paul: SignPath portal setup after approval** — create the
   DART project, create a `release-signing` policy, link the GitHub
   repo, generate an API token. All documented in PART 6 of the
   build guide.

6. [ ] **Paul: set the four GitHub secrets/variables** (SIGNPATH_API_TOKEN
   secret; SIGNPATH_ORGANIZATION_ID / SIGNPATH_PROJECT_SLUG /
   SIGNPATH_SIGNING_POLICY variables). Also documented in PART 6.

7. [ ] **Test with `v1.0.2-test1` tag** once everything is wired. Delete
   the test release and tag before the real `v1.0.2`.

8. [ ] **Add a "First-time install" note to the tester message** once the
   first signed release is out, so users expect the no-warning install
   and know it is intentional (not the installer being replaced with
   something dodgy).

(Add new items here as they come up.)

## Unlikely to pursue

Items considered during v1.0.2 planning but set aside as not worth the
engineering cost vs. payoff. Not deleted outright -- if the need comes up
again from testers or pilots, they can be revived from here.

- **Resize the Z-Sled with the window** (was item 7 of the v1.0.2 queue).
  Current behaviour caps the Z-SLED container at 540 px wide when it is
  the only diagram visible, so the sled sits in the top-left of the right
  pane rather than filling it on a wide monitor. A responsive variant
  would let the SVG grow to fill the pane width capped by viewport height.
  Set aside because the 540 px cap keeps the sled readable at sensible
  sizes on every monitor we have seen, and growing it introduces its own
  trade-offs (very tall sled on small monitors, awkward aspect on
  ultra-wide). Revisit only if pilots on 4K / ultra-wide monitors ask for
  it specifically.
- **Export FAQ page as PDF** (was item 8 of the v1.0.2 queue). A "Download
  PDF" button inside each FAQ pop-out window that renders the current page
  as a PDF. Set aside because the FAQ pop-out windows are already open in
  WebView2 and the user can Ctrl-P to print to any PDF printer they have
  installed; a dedicated button would only save them one keystroke, at the
  cost of a client-side PDF library in the bundle. Revisit if pilots ask
  for it, or if we need a standalone FAQ handout that bundles the
  reference images at known sizes.
