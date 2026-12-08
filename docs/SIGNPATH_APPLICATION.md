# SignPath.io Open-Source Code Signing Application — DART

> **DORMANT — not currently submitted.** DART is shipping unsigned for
> v1.0.x and testers have been installing fine through SmartScreen's
> "Run anyway" click-through. This draft is kept on disk so that *if*
> SmartScreen friction becomes a real problem for the user base later
> (or if we just decide the ergonomics are worth the setup cost), the
> work is already done and the application can be submitted in a few
> minutes. See `ROADMAP.md` under "v1.0.2+ — Code signing via
> SignPath.io" for the decision and the `.github/workflows/release.yml`
> header for how to activate the pipeline when the time comes.

Draft text for the SignPath application form at
<https://signpath.io/open-source>. Copy the relevant fields into the form
when applying. SignPath approval typically takes 1-2 weeks.

---

## Project name

DART — Delivery Analysis & Reference Tool

## Project URL (GitHub repository)

<https://github.com/Snoopy-442vWG/DART>

## Licence

GNU General Public License v3.0 (GPL-3.0) — verbatim FSF text at
<https://github.com/Snoopy-442vWG/DART/blob/main/LICENSE>, flagged on the
repository's GitHub badge.

## Project description (short — ~1 paragraph)

DART is a standalone Windows desktop tool for planning A-10C Warthog
weapons deliveries in Digital Combat Simulator (DCS World). It replaces
an Excel-based planning spreadsheet (DAPS) that the virtual A-10
community has relied on for years, with a live point-mass solver that
re-derives every altitude and sight picture when the planner changes
target elevation, dive angle, airspeed or run-in. It produces
printable Z-sleds and pop-up diagrams that pilots take into the cockpit
on a kneeboard, and exports profiles into the open-source JAFDTC tool
for upload to the jet's DSMS.

## Who maintains it

Primary maintainer: Paul (call-sign "Snoopy"), 442nd Virtual Wing
(442 vWG), a long-running DCS A-10C community of flight-simulator
enthusiasts. The 442 vWG runs weekly training sorties and multi-day
scheduled events; DART is used by that community and shared with the
wider A-10 DCS community (notably the 76th Virtual Fighter Squadron /
76 vFS, whose Battle Book conventions DART follows). GitHub user:
<https://github.com/Snoopy-442vWG>.

## Why code signing matters for this project

DART is distributed as a Windows installer (`DART Installer.exe`, built
with Inno Setup). An unsigned installer triggers a full-screen
Microsoft Defender SmartScreen warning ("Windows protected your PC")
on every fresh download, requiring the user to click through
"More info -> Run anyway". For a hobbyist flight-sim community, this
reads as a red flag: new pilots assume the file is malware and refuse
to install. A signed installer removes the warning entirely and lets
the tool reach the audience it is built for without that friction.

## What is being signed

A single Windows executable per release:

- **`DART Installer.exe`** — an Inno Setup installer (~60-80 MB) built
  from the project's own `installer/DART.iss` script. Contains the
  .NET 8 application files (`DART.exe`, the WebView2 runtime loader,
  `index.html` + resources) and installs them to the user's profile.

The DART application itself is a WPF + WebView2 app; its entire logic
(solvers, UI, exports) is open and reviewable at the repository above.

## Build and release process

1. Developer bumps the version in `DART/DART.csproj`,
   `installer/DART.iss`, and `DART/Resources/index.html` (single-line
   edits each).
2. Commits to the `442-vWG-1.0.0` release branch and tags `vX.Y.Z`.
3. Pushing the tag triggers `.github/workflows/release.yml`, which:
   - Builds DART (`dotnet publish` against `DART.csproj`).
   - Compiles the Inno Setup installer with ISCC.
   - Uploads the unsigned installer as a workflow artifact.
   - Submits it to SignPath via `SignPath/github-action-submit-signing-request`.
   - Downloads the signed installer and attaches it to the auto-created
     GitHub Release for the tag.

The workflow runs entirely on GitHub-hosted runners; no local build is
in the release path, so there is no local signing key or
ambient-credential story to manage.

## Why we need an EV certificate (not standard)

Standard code signing certificates do not grant instant SmartScreen
reputation; the warning still appears until enough installs accumulate
in Microsoft's reputation database. DART's user base (dozens to low
hundreds of installs per release across a small community) will never
hit the reputation threshold on a standard cert. An EV cert grants
immediate SmartScreen trust, which is the specific friction SignPath's
OSS programme solves for projects at our scale.

## Non-commercial confirmation

DART is non-commercial. No part of the project is sold, licensed for
money, or ad-supported. The GitHub repository is public and the
installer is distributed free of charge from the Releases page. The
442 vWG itself is an unincorporated group of hobbyist flight-sim
pilots; it has no revenue, no corporate parent, and no commercial
affiliation with Microsoft, Eagle Dynamics (DCS), or any defence
contractor.

## Expected release cadence

Approximately one release every 2-6 weeks during active development
(v1.0.0 shipped early December 2026; v1.0.1 followed within a week with
tester feedback; v1.0.2 is planned for mid-December 2026). Long-term
cadence will settle to roughly monthly as the feature surface
stabilises.

## Additional notes

Happy to add SignPath attribution to the README, the About dialog, or
the installer wizard (whichever SignPath's OSS programme typically asks
for). The About dialog already has a visible credits section it can go
into.
