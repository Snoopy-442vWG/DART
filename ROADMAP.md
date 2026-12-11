# DART Roadmap

Deferred items captured during v1.0.1 shakedown. Items get re-prioritised
as feedback comes in. Items that have shipped on `main` for the next
release are moved under "Done on main (awaiting next release tag)".

## Done on main (awaiting next release tag)

Everything previously accumulating as v1.0.2 WIP has shipped as **v1.1.0**
(2026-12-11). Both `main` and `442-vWG-1.0.0` carry it.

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

### Code signing via SignPath.io (dormant -- parked, not scheduled)

**Status (2026-12-08):** infrastructure ready, deliberately not activated.
Workflow is checked in at `.github/workflows/release.yml` with a
`workflow_dispatch`-only trigger so it does not fire on tag pushes.
Application draft is at `docs/SIGNPATH_APPLICATION.md`. Both carry
"DORMANT" headers explaining the current state.

**Decision (2026-12-08):** DART ships unsigned for v1.0.x, with the
"Run anyway" click-through documented in the tester comms. Rationale:

- v1.0.0 and v1.0.1 both shipped unsigned; testers have been installing
  fine. SmartScreen is a one-click annoyance, not a blocker.
- DART's user base (small, motivated A-10 DCS community) is seeking the
  tool out; they are not drive-by downloads where SmartScreen actually
  deters.
- CI-gated releases add a failure surface during a phase where we want
  to iterate fast on tester feedback.
- SignPath OSS approval has a 1-2 week wall-clock lag.
- The infrastructure cost (debug the YAML when it breaks, maintain the
  SignPath project + token, keep three files in version sync so the
  sanity-check does not fail) exceeds the current payoff.

Revisit if: DART's user base grows past the SmartScreen-friction
threshold (hundreds of installs per release), or testers start reporting
that the warning is actually blocking adoption rather than just being
annoying.

When revisited, the flip-to-active work is: submit the application
(`docs/SIGNPATH_APPLICATION.md`), portal setup after SignPath approves,
set 1 secret + 3 variables in GitHub repo settings, change the workflow
trigger from `workflow_dispatch:` to `push: tags: ['v*']`. All
documented in the workflow file's header comment.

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

Already done and parked (ready for a future reactivation):

- [x] SignPath OSS application text drafted in
      `docs/SIGNPATH_APPLICATION.md`.
- [x] GitHub Actions release pipeline drafted in
      `.github/workflows/release.yml` (tag-validation, dotnet build,
      ISCC compile, SignPath submission, signed-release publish).
      Currently `workflow_dispatch`-only so it does not fire on tag
      pushes.
- [x] `.github/workflows/README.md` with the required secrets /
      variables and the activation checklist.

What would need to happen to activate signing later:

- [ ] Submit `docs/SIGNPATH_APPLICATION.md` to signpath.io/open-source.
- [ ] After SignPath approves, set up the DART project + signing policy
      in the SignPath portal, link the GitHub repo, generate an API
      token.
- [ ] In this repo on github.com: set `SIGNPATH_API_TOKEN` (secret),
      `SIGNPATH_ORGANIZATION_ID`, `SIGNPATH_PROJECT_SLUG` and
      `SIGNPATH_SIGNING_POLICY` (variables).
- [ ] Flip the workflow trigger from `workflow_dispatch:` to
      `push: tags: ['v*']` (one-line edit in
      `.github/workflows/release.yml`).
- [ ] Push a `vX.Y.Z-test1` tag end-to-end.
- [ ] Rewrite PARTs 3, 5 of `BUILD_AND_PUBLISH_DART.md` for the new
      automated flow, add a PART 6 for the SignPath/portal setup.
- [ ] Note in the next release's tester comms that the installer is
      now signed and SmartScreen should not appear.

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
