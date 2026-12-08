# DART Roadmap

Deferred items captured during v1.0.1 shakedown. Not ordered by priority —
re-prioritise when planning the next release.

## From 442 vWG tester feedback (8 Dec 2026)

### UX / cosmetic
- **Dark theme / night-friendly mode.** Both the app chrome and the Z-Sled
  / Pop-up / Side Profile diagrams, since pilots fly night sorties. Needs a
  theme toggle in the title bar and inverted-colour variants of the diagram
  SVGs. PNG exports should probably follow the current theme.
- **Zoom-out background.** When the user Ctrl-- zooms the WebView2 content,
  the area outside the laid-out body stays `#f0f0f0` grey. Either make it
  match the document background or re-centre the content block.
- **Mention Claude as contributor** in the About dialog (user call —
  currently credits Noodle / 476 vFG / 76 vFS, could add one line for the
  AI pair-programmer).

### Diagrams
- **Resize the Z-Sled with the window.** Currently fixed-aspect. Need a
  responsive SVG container (`viewBox` + `preserveAspectRatio` is already
  there; need to loosen max-width on `.side-solo` layout and let the SVG
  fill its container).
- **Hover tooltips on sled abbreviations.** `<title>` child on each tspan
  group (AOD → "Aim Off Distance", IHP → "Initial HUD Placement", etc.).
  SVG `<title>` renders as a native hover tooltip in WebView2.
- **Pop-up and Side Profile always visible**, with a placeholder graphic
  when the current entry isn't a pop. The tester's instinct was that these
  are part of the output you look at, so hiding them until POP is picked
  felt like a bug. Design change — consult more pilots first.
- **G loading at each pop waypoint.** Compute Gs at ACTION, PUP, PDP,
  APEX, RA from the dive/pullover geometry and show on the side-profile
  card. Useful for pilots trying to stay within parameters at tip-in.

### Features
- **Multi-profile selection → export to table.** From Saved Profiles,
  tick several profiles and export a comparison table (per-column:
  weapon, dive, type, release alt, release speed, MIL, DTOF, MALT…).
  Format: CSV + an Excel sheet. Could double as a mission card.
- **Click a saved profile to reload into the form.** Saved Profiles
  table currently shows profiles but doesn't let the user return to
  editing one. Needs a row click handler that fills every field from
  the saved JSON and triggers recompute.
- **Export the Definitions / FAQ page** as its own PDF. The user asked
  for this on both the Z-Sled FAQ and the Pop-up FAQ (and probably the
  Profile Name Convention). Could be a "Download PDF" button inside
  each pop-out window, using the same HTML already being rendered.

### Support
- **Icon cache workaround doc.** If a user sees a generic icon on an
  upgrade install, document the fix in the README: fully uninstall, then
  reinstall the fresh Inno Setup `.exe`, and if still generic run
  `ie4uinit.exe -show` to rebuild the Windows icon cache. Not a code
  change.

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
