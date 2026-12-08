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

## Next up — Medium effort (items 6-8)

- [ ] **Hover tooltips on sled abbreviations** — add `<title>` children
      to each `<text>` in the Z-Sled / Pop-up / Side Profile SVGs so
      hovering AOD, IHP, IPP, ITP, IAA, MRA, PUP, PDP, etc. shows the
      acronym expansion. Mechanical but repetitive — one pass per card,
      roughly 20-30 abbreviations across the three cards.
- [ ] **Resize the Z-Sled with the window** — relax max-width on the
      Z-Sled container when the window is wide; let the SVG fill its
      slot (the `viewBox` + `preserveAspectRatio` already handle the
      scaling). Mostly a CSS layout change.
- [ ] **Export FAQ page as PDF** — "Download PDF" button inside each
      FAQ pop-out window that renders the current page as a PDF. Could
      use `window.print()` to the PDF printer, or a client-side PDF
      library (jsPDF or similar).

## Bigger projects (v1.0.2 stretch or v1.1 material)

### Features
- [ ] **Multi-profile selection → export to table.** From Saved Profiles,
      tick several profiles and export a comparison table (per-column:
      weapon, dive, type, release alt, release speed, MIL, DTOF, MALT…).
      Format: CSV + an XLSX. Could double as a mission card.
- [ ] **G loading at each pop waypoint.** Compute Gs at ACTION, PUP,
      PDP, APEX, RA from the dive / pullover geometry and show on the
      side-profile card. Useful for pilots trying to stay within
      parameters at tip-in.

### Design / UX
- [ ] **Dark theme / night-friendly mode.** Both the app chrome and the
      Z-Sled / Pop-up / Side Profile diagrams, since pilots fly night
      sorties. Needs a theme toggle in the title bar and inverted-colour
      variants of the diagram SVGs. PNG exports should probably follow
      the current theme.
- [ ] **Pop-up and Side Profile always visible**, with a placeholder
      graphic when the current entry isn't a pop. The tester's instinct
      was that these are part of the output you look at, so hiding them
      until POP is picked felt like a bug. Design change — consult more
      pilots first.

## From Paul / other sources

### v1.0.2+ — Code signing via SignPath.io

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

1. **Apply to SignPath** at signpath.io/open-source. Approval typically takes
   1-2 weeks. Needs a short write-up of the project (what DART does, who the
   442 vWG is, why pilots need a signed installer) and confirmation of the
   licence + repo URL. Paul does this when he wants to kick it off; the
   checklist agent can draft the application text on request.

2. **Convert the manual Inno Setup compile into a GitHub Actions workflow.**
   Current PART 2 of `BUILD_AND_PUBLISH_DART.md` has the user double-click
   `installer\DART.iss` and press F9. For signing to be in the loop, the
   build has to run on a GitHub-hosted runner (so the SignPath integration
   can pick up the unsigned exe from the workflow's artifact store, sign
   it, and push the signed exe back into the release). The workflow:

   - Triggered by pushing a tag like `v1.0.2`
   - Builds `DART.exe` (`dotnet publish -c Release -r win-x64 --self-contained false`)
   - Runs the Inno Setup compiler against `installer\DART.iss` (there is an
     Inno Setup GitHub Action available)
   - Uploads the unsigned installer as a workflow artifact
   - SignPath picks up the artifact, signs it, and uploads the signed exe
     as a release asset on the triggering tag

   Net change for Paul once set up: push a tag, wait a few minutes, the
   signed `DART Installer.exe` lands on the release page automatically.
   No more local VS + Inno Setup compile for releases. (Local builds still
   work for day-to-day development; they just won't be signed.)

3. **Update `BUILD_AND_PUBLISH_DART.md`** to document the new workflow. PART
   1 (local build for testing) stays as-is. PART 2 (installer compile) is
   replaced by "push a tag; the signed installer lands on the release page".
   PART 3 (publish) collapses into a verify-step. PART 5 (release cycle)
   simplifies to: bump version strings, commit, tag, push.

4. **Add a "First-time install" note to the tester message** once the first
   signed release is out, so users expect the no-warning install and know
   it is intentional (not the installer being replaced with something
   dodgy).

(Add new items here as they come up.)
