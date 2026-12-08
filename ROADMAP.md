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

(Add new items here as they come up.)
