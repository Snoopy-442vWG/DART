# DART — Beginner's Guide: Build the Installer, Put It on GitHub, Share It

Written for someone who has never done this. Do the parts in order. Take your
time; nothing here can break your working copy as long as you do not run the
destructive git commands mentioned in PART 5.

**Words you will see:**
- **Build** — turn the source code into a program you can run.
- **Installer / `.exe`** — one file people double-click to install DART.
  (DART v1.0.1 and later use an Inno Setup `.exe` installer. v1.0.0 used
  a Visual Studio Installer Projects `.msi`; we switched because the MSI
  version had shortcut-icon bugs on Windows 11 that could not be fixed
  without changing installer technology.)
- **GitHub** — a website that stores code and lets you share files.
- **Branch** — a named version of the project inside the repo
  (like a labeled folder). For releases we use `442-vWG-1.0.0` (the
  release branch — v1.0.1, v1.0.2 and so on are tagged on it).
- **Commit** — saving a snapshot of your changes with a note.
- **Release** — a page on GitHub where people download your installer.
- **Artifact (Claude)** — the live DART web app in Claude. The source
  file is `index.html`.

---

## PART 0 — Before you start (5 minutes)

### What you need installed

- **Visual Studio 2022** (17.14 or newer), with:
  - **.NET desktop development** workload (Visual Studio Installer →
    Modify → tick it)
- **.NET 8 SDK** (bundled with the .NET desktop development workload
  above)
- **Inno Setup 6** — free installer builder. Get it from
  <https://jrsoftware.org/isdl.php> (download the latest **Inno Setup
  Stable Release**, run the file, click through with defaults). First-
  time one-off install; nothing to configure after.
- **GitHub Desktop** (<https://desktop.github.com>)
- **Microsoft Edge WebView2 Runtime** (comes with Windows 11 and
  up-to-date Windows 10; otherwise grab the Evergreen Standalone
  Installer x64 from
  <https://developer.microsoft.com/microsoft-edge/webview2/>)

> If Visual Studio 2022 is already on your PC from building JAFDTC, you
> already have the Visual Studio and .NET 8 parts. You still need Inno
> Setup — it is a separate tool, not a VS extension.
>
> **The old Visual Studio Installer Projects extension is NOT needed anymore.**
> If you had it installed for building DART v1.0.0, you can leave it in
> place — it does no harm — but we no longer use it.

### Clone the source from GitHub

1. Open **GitHub Desktop**. Menu **File → Clone repository…**.
2. Click the **GitHub.com** tab, find **Snoopy-442vWG/DART**, click it.
3. Under **Local path** pick an empty folder, e.g.
   `C:\Users\YOURNAME\Documents\GitHub\DART`. Click **Clone**.
4. Once the clone finishes, in GitHub Desktop click **Current branch**
   (top middle) → tick **442-vWG-1.0.0**. This is the release branch —
   every release tag (v1.0.1, v1.0.2 …) points at a commit on it.

Your clone folder should contain this layout:

   ```
   DART\
     DART.sln                       (the Visual Studio solution)
     README.md
     CHANGELOG.md
     LICENSE                        (full GNU GPLv3 text — ships as-is)
     BUILD_AND_PUBLISH_DART.md      (this guide)
     .gitignore                     (excludes bin/, obj/, .vs/, *.exe, etc.)
     installer\
       DART.iss                     (the Inno Setup script — PART 2 builds from this)
       .gitignore                   (ignores the installer\output\ build folder)
     DART\
       DART.csproj                  (the .NET project file)
       App.xaml, App.xaml.cs
       MainWindow.xaml, MainWindow.xaml.cs
       Resources\
         index.html                 (the DART web app — the heart of the tool)
         DART.ico                   (window and installer icon)
         dart_icon.png              (title bar icon, 128×128)
         dart_icon_128.png          (ABOUT dialog icon, 128×128)
         dart_icon_sm.png           (small icon)
         dart_wm.png                (silver-form watermark)
         zsled_ref.png              (Z-sled reference diagram in the FAQ)
         popup_ref.png              (pop-up reference diagram in the FAQ)
         side_profile_base.png      (base image under the SIDE PROFILE card)
     docs\ , prototype\ , tools\    (research and TTP notes — not built into the app)
   ```

> There is no `VERSION.txt` file — v1.0.1 added an in-app update
> checker that reads the latest release directly from the GitHub API,
> so a static `VERSION.txt` on the branch is no longer needed.

### License

`LICENSE` already contains the full, verbatim GNU GPLv3 text as published by
the Free Software Foundation. Do not edit it. Inno Setup's install wizard
shows it to the user automatically (PART 2 picks it up from the `.iss`
script), and GitHub shows the **GPL-3.0** badge on the repo page.

---

## PART 1 — Build the application

### 1A. Pull the latest code, then open the project

**Every time you start a new release (v1.0.1, v1.0.2, …) do this pull first.**
Otherwise you will build a stale copy and the installer will not carry the
latest changes.

1. Open **GitHub Desktop**. Confirm **Current branch** (top middle) says
   **442-vWG-1.0.0**. If it says something else, click it and pick
   **442-vWG-1.0.0**.
2. Click **Fetch origin** (top right). If it changes to **Pull origin** with
   a count ("Pull 3 commits"), click it. If it stays on **Fetch origin**,
   you are already up to date.
3. **Close OneDrive** (right-click the OneDrive cloud icon in your taskbar →
   gear → **Pause syncing** → **8 hours**) **if your clone sits in a OneDrive
   folder**. OneDrive touching build files mid-compile has caused stale builds
   in past sessions. If your clone is outside OneDrive (e.g. a plain
   `C:\Users\…\Documents\GitHub\DART`) this does not apply.
4. In File Explorer, go to `DART\` inside your clone (the inner `DART\`
   folder next to `DART.csproj`). Delete the `bin\` and `obj\` folders if
   they exist. This forces a clean build; it removes nothing you need
   (they are regenerated on every build).
5. Start **Visual Studio 2022**.
6. On the start screen click **Open a project or solution**.
7. Browse to your clone, click **DART.sln**, click **Open**.
8. Wait until the bar at the bottom stops showing "Restoring…" or "Loading…"
   (first time it will download the WebView2 NuGet package; can take a minute).

### 1B. Choose Release and x64

1. Look at the toolbar across the top. Find the box that says **Debug**. Click
   its arrow and pick **Release**.
2. Next to it is a box that may already say **x64**. Make sure it is **x64**
   (it cannot be `Any CPU` — DART is x64-only).

### 1C. Build

1. Menu **Build → Clean Solution** (wipes anything stale from an older build).
2. Menu **Build → Rebuild Solution**.
3. Watch the **Output** window at the bottom (menu **View → Output** if hidden).
4. When it finishes it says something like `Rebuild All: 1 succeeded, 0 failed`.
   That is good.
5. **If it says "failed":** take a screenshot of the **Error List**
   (menu **View → Error List**) and send it to me.

The build output lands at `DART\bin\x64\Release\net8.0-windows\` inside your
clone. The `x64\` in the middle matters — `DART.csproj` pins
`<PlatformTarget>x64</PlatformTarget>`, which puts the output there and NOT
under a plain `bin\Release\`. If a plain `bin\Release\` folder exists from an
old build, delete it so you can't accidentally pick it up later.

### 1D. Try it from Visual Studio

1. Press **Ctrl+F5** (menu **Debug → Start Without Debugging**).
2. A window opens titled **DART — Delivery Analysis and Reference Tool**
   and the tool loads.
3. Spot-check:
   - Upper-right corner shows **v1.0.1** (or whatever version you are
     building).
   - **ABOUT** (right side of the toolbar, under the window close button)
     — confirm it shows **v1.0.1** and **GPLv3**.
   - **No red bar at the top of the window.** v1.0.1 removed the diagnostic
     error catcher that was on during testing. If you see one, you are
     running a stale build — redo 1A step 4 (delete `bin\` and `obj\`) and
     **Build → Rebuild Solution** again.
   - Press **F12**. Nothing should happen. v1.0.1 disabled DevTools; if
     DevTools opens, you are on a stale build — same fix as above.
   - **Try to drag the window around by its title bar.** It should move
     freely. Also resize it smaller — the whole app should scale down
     without the title bar getting pushed off-screen (v1.0.1 clamps the
     window to your monitor's work area).
   - **Hover any field label** (e.g. "FLOOR OVRD", "DTOF", "IHP") — a
     tooltip appears after about a second explaining what the field is.
     v1.0.1 added tooltips to every field and button (62 total).
   - Switch MUNITION to **MK-82LD** → pick TYPE **DB**, dive **45°**,
     qty **2**. Then switch TYPE to **HADB** — the sled altitudes should
     rise noticeably (recovery jumps to ~5900 MSL, track time changes
     from 3 s to 5 s). This is the HADB fix from v1.0.1.
   - With MK-82LD still selected, change ENTRY to **DIRECT POP**. The
     POP-UP DIAGRAM and SIDE PROFILE cards should appear on the right
     pane. The POP-UP card should show `PD : xxxx' MSL`,
     `APEX : xxxx' MSL`, `PICKLE : xxxx' MSL` (all three labeled MSL).
   - Click the **Pop-out** button on any of the three diagram cards
     (Z-Sled, Pop-up, Side Profile). It should open the diagram in its
     own separate window that you can drag to another monitor. The main
     DART window should stay interactive — you should be able to click
     back in the main window and keep changing fields while the pop-out
     stays open.
   - Click **Z-SLED FAQ** in the header row of the Z-Sled card. It too
     should open as a separate window (not an inline modal), and the
     Z-sled reference image should display inside it.
   - Change ENTRY back to **BOX PATTERN**. The **Download Pop-up PNG**
     and **Download Side Profile PNG** buttons at the top should go
     grey. Click one anyway — you should get a "only available for
     pop-up entries" alert.
   - Switch MUNITION to **GAU-8/A**. A new **AMMO** field appears next to
     TYPE. Change AMMO from TP to HEI — the sled mils change. Default is
     **TP** with a light-blue title band (training-round convention).
   - Click any link in the **ABOUT** dialog (e.g. the Discord link). It
     should open in your default web browser, not inside DART.
4. Close the window when done.

> **If the window is blank or shows a WebView2 error:** install the
> Microsoft Edge WebView2 Runtime from
> <https://developer.microsoft.com/microsoft-edge/webview2/> (Evergreen
> Standalone Installer, x64). Relaunch DART.

---

## PART 2 — Build the installer (Inno Setup)

DART uses **Inno Setup** to produce `DART Installer.exe`. The script that
drives it is checked into the repo at `installer\DART.iss`; you do not
edit it by hand.

### 2A. Install Inno Setup Compiler (first time only)

1. Open a browser and go to <https://jrsoftware.org/isdl.php>.
2. Download the latest **Inno Setup Stable Release** (a file named
   something like `innosetup-6.5.1.exe`).
3. Run the downloaded file. Click through the installer with defaults
   (accept the agreement, keep the default install location, let it
   create Start Menu icons, let it install everything).
4. When it finishes you can leave "Launch Inno Setup Compiler" ticked
   and click **Finish**. The Inno Setup Compiler window opens — you can
   close it; we'll open the DART script directly in a moment.

### 2B. Make sure DART is freshly built

The installer packages whatever is sitting in `DART\bin\x64\Release\net8.0-windows\`.
If that folder is stale (or missing), the installer will too.

1. If you just finished PART 1, the build is fresh — skip to **2C**.
2. Otherwise, in Visual Studio: **Build → Clean Solution**, then
   **Build → Rebuild Solution**. Confirm `1 succeeded, 0 failed`.
3. Open File Explorer, go to `DART\bin\x64\Release\net8.0-windows\`
   inside your clone. You should see **DART.exe** with the DART
   crosshair icon in Explorer. If you see a generic page icon on
   `DART.exe`, the build didn't embed the icon — redo **2B**.

### 2C. Compile the installer

1. In File Explorer, go to `installer\` inside your clone.
2. Double-click **DART.iss**. The Inno Setup Compiler app opens with
   the script loaded (you'll see colored text in the editor pane).
3. Menu **Build → Compile** (or press **F9**).
4. The output pane at the bottom shows progress ("Preparing Setup…",
   "Compressing…"). When it finishes it says something like
   **Successful compile** with the finished file size in bytes.
5. In File Explorer, go to `installer\output\`. You'll see
   **DART Installer.exe**. That is the installer — one file, roughly
   60–80 MB, with the DART crosshair icon.

### 2D. Test the installer on your own PC

> If you have an older DART version still installed (e.g. v1.0.0), the
> Inno Setup installer will offer to upgrade it in place. That's fine for
> your own testing. If you want a completely fresh test, uninstall the
> older version first via Windows Settings → Apps → Installed apps.

1. Double-click **DART Installer.exe**. Click **Yes** if Windows asks
   whether to allow it to run.
2. The install wizard opens with the DART crosshair icon in the corner.
3. Click **Next**. Accept the GPLv3 license. Click **Next** again.
4. Leave the install location at the default (per-user Programs folder;
   no admin required). Click **Next**.
5. Leave "Create a desktop icon" ticked. Click **Next**.
6. Click **Install**. The progress bar runs for a second or two.
7. Leave "Launch DART" ticked and click **Finish**. DART opens.

Now verify every part of the install:

- **Desktop shortcut shows the DART crosshair icon** (not a generic
  page icon). This is the headline fix from switching to Inno Setup.
- **Start Menu → DART** also shows the crosshair icon.
- **Windows Settings → Apps → Installed apps** lists **DART 1.0.1**,
  publisher **442 vWG by Snoopy**, with the DART crosshair icon.
- DART's window header reads **v1.0.1**.
- **ABOUT** (top right) shows v1.0.1 and GPLv3.
- **Z-SLED FAQ / POP-UP FAQ / DEFINITION** buttons each open as a
  separate OS window (not an inline modal) with their reference image
  showing inside.
- Switch MUNITION to MK-82LD, TYPE to **HADB** — recovery altitude is
  around 5900 MSL (NOT ~2244 MSL as in v1.0.0; that was the bug this
  release fixes).
- Change ENTRY to **DIRECT POP**. The pop-up and side-profile cards
  appear. Pop-out buttons on all three diagram cards open their own OS
  windows while leaving the main DART window interactive.
- Hover any field label — tooltip appears.

If everything works, you're done with 2D. (You do NOT need to uninstall
your test install before publishing to GitHub — testers download the same
.exe from GitHub and install over their own old DART cleanly, same as
you just did.)

If something fails, see the Troubleshooting section at the end.

---

## PART 3 — Publish the GitHub release

> **v1.0.2+: this part is now AUTOMATIC.** Once SignPath code-signing is
> live, pushing a `vX.Y.Z` tag (see PART 5 step 4) runs
> `.github/workflows/release.yml`, which builds DART, compiles the
> installer with Inno Setup, submits it to SignPath for an EV signature,
> and creates the GitHub Release with the signed `DART Installer.exe`
> attached — no manual drag-and-drop. Skip this whole part and read
> PART 5 instead.
>
> The manual procedure below still works for v1.0.1 (unsigned) and as a
> fallback if the Actions workflow is unavailable (SignPath outage, API
> token expired, etc.).

The repository (`Snoopy-442vWG/DART`) and the `442-vWG-1.0.0` branch are
already on GitHub. Your `DART Installer.exe` from PART 2 is the only new
artifact that needs to get published.

### 3A. Draft the release and attach the installer

1. Open <https://github.com/Snoopy-442vWG/DART>. Click **Releases**
   (right side) → **Draft a new release** (or **Create a new release**).
2. **Choose a tag**: type **v1.0.1** exactly (lowercase **v**, then
   **1.0.1**). Click **Create new tag: v1.0.1 on publish**.
3. **Target**: choose **442-vWG-1.0.0** (yes — the same release branch
   that v1.0.0 sits on; releases are tags on that branch).
4. **Release title**: `DART 1.0.1`.
5. **Description**: open `CHANGELOG.md` from your clone in Notepad.
   Select and copy the entire **v1.0.1** section (from
   `## v1.0.1 — 2026-12-08` down to but NOT including the
   `## v1.0.0` line below it). Paste it in the Description box.
6. Drag **DART Installer.exe** (full path:
   `<clone>\installer\output\DART Installer.exe`) into the box that
   says "Attach binaries by dropping them here". Wait for the upload
   bar to finish. **Do not rename the file.** (GitHub shows it as
   `DART.Installer.exe`; that is expected — spaces become dots in URLs.)
7. Leave **Set as the latest release** ticked.
8. Click **Publish release**.
9. Check the download link works: on the release page right-click
   **DART.Installer.exe**, copy the link address; it should be
   `https://github.com/Snoopy-442vWG/DART/releases/download/v1.0.1/DART.Installer.exe`.

### 3B. Verify the update checker picks it up

v1.0.1 added an in-app update checker. On launch, DART reads the latest
release from `https://api.github.com/repos/Snoopy-442vWG/DART/releases/latest`
and compares against the running version.

1. Install an older DART (v1.0.0) on a test machine, or on your own PC
   roll back once to an older build you still have the installer for.
2. Launch DART. Within a few seconds, a small yellow **Update available:
   v1.0.1** link should appear next to the version chip in the upper-right.
   Clicking it should open the v1.0.1 release page in your default browser.
3. The ABOUT dialog should also show **Update available: v1.0.1 on
   GitHub.** on its own line under the build line.

If the check fails silently (no link, ABOUT shows nothing) and your test
machine has internet, check Windows Firewall isn't blocking DART's outbound
HTTPS. If the API request is rate-limited (unlikely for one user) the
check is silent by design — no error popups.

(There is no `VERSION.txt` file to update. Earlier guide revisions
mentioned one; it was dropped in favour of this live GitHub check.)

---

## PART 4 — Message to send testers (copy and paste)

> **DART 1.0.1** — <paste release URL>
>
> Download `DART Installer.exe` from the release page and double-click
> it to install. Click **Yes** if Windows asks whether to allow it. The
> installer walks you through the wizard — no admin needed, per-user
> install. A **DART** shortcut appears on your desktop and in the Start
> Menu.
>
> If you already have DART 1.0.0 installed, this installer upgrades it
> in place — you don't need to uninstall the old one first.
>
> Requires Windows 10 or 11 and the Microsoft Edge WebView2 Runtime
> (pre-installed on Windows 11 and up-to-date Windows 10 — if DART opens
> to a blank window, grab the standalone installer from
> <https://developer.microsoft.com/microsoft-edge/webview2/>).
>
> Report bugs with a screenshot of what you clicked and what the tool
> showed.

---

## PART 5 — Releasing version 1.0.2, 1.0.3, etc. (with signing)

Each new release repeats a short cycle. Everything stays on the
`442-vWG-1.0.0` release branch; only the tag changes. Once SignPath is
set up (see PART 6), the build-and-publish half of this cycle is
automatic — all you do is bump versions, commit, tag, push.

**One-time, before your first signed release:** complete PART 6
(SignPath setup). You only do that once. After that, every subsequent
`vX.Y.Z` tag just works.

### The release cycle

1. **Bump the version in THREE files** (all are in your clone):

   **a. `DART\DART.csproj`** — change the three `<Version>` /
   `<FileVersion>` / `<AssemblyVersion>` lines (e.g. `1.0.1` → `1.0.2`).

   **b. `installer\DART.iss`** — change the single line that reads
   `#define MyAppVersion  "1.0.1"` to the new version (e.g. `"1.0.2"`).
   The `AppId` GUID stays the same — DO NOT change it, or Windows will
   treat the new version as a separate product and leave the old one
   behind.

   **c. `DART\Resources\index.html`** — search for `DART_VERSION='`
   (near the top of the second `<script>` block) and change the value
   (e.g. `'1.0.1'` → `'1.0.2'`). This one line drives the upper-right
   version chip, the ABOUT dialog header, and the ABOUT dialog build
   line — JavaScript populates all three on page load. DO NOT change
   any other `v1.0.1` text you find in the HTML (the fallback
   placeholders don't need editing).

   The GitHub Actions workflow fails the build if these three don't
   match the tag, so a typo here will stop the release early instead
   of shipping a mislabelled binary.

2. **Add a new CHANGELOG entry** at the top of `CHANGELOG.md`:
   `## v1.0.2 — YYYY-MM-DD` followed by a bullet list of what changed.
   Leave the existing v1.0.1 and v1.0.0 sections below it untouched.
   The workflow extracts this section verbatim as the GitHub Release
   body.

3. **(Recommended) Smoke-test locally** by rebuilding in Visual Studio
   as in PART 1 and running the installer once as in PART 2. This
   catches any build break or basic UI regression before the tag goes
   out.

4. **Commit everything** in GitHub Desktop (summary: `Bump to 1.0.2`)
   and push to `442-vWG-1.0.0`.

5. **Tag the release and push the tag.** In GitHub Desktop: top menu
   **Repository → Create Tag…** → enter `v1.0.2` → Create. Then
   **Repository → Push**. Or from a terminal in your clone:
   ```
   git checkout 442-vWG-1.0.0
   git pull
   git tag -a v1.0.2 -m "DART v1.0.2"
   git push origin v1.0.2
   ```

6. **Watch the workflow run.** Open
   <https://github.com/Snoopy-442vWG/DART/actions> and click the run
   that just started (named "Release"). It takes ~4-6 minutes end to
   end:
   - Version sanity check
   - .NET build
   - Inno Setup compile
   - Upload unsigned installer
   - Submit to SignPath for signing
   - SignPath returns the signed `DART Installer.exe`
   - GitHub Release created with the signed `.exe` attached

   On success, a new Release appears on
   <https://github.com/Snoopy-442vWG/DART/releases> with the signed
   installer attached. The in-app update checker picks up the new tag
   within a minute and shows every v1.0.1+ user the yellow "Update
   available" link on their next launch.

7. **If the workflow fails**, the Actions UI shows which step. The
   most common failure modes:
   - **Version mismatch** → one of the three files (step 1) is out of
     sync with the tag. Fix the file, commit, delete the local and
     remote tag, retag. (Deleting a tag: `git tag -d v1.0.2` locally,
     `git push origin :refs/tags/v1.0.2` on remote.)
   - **SignPath API token invalid / expired** → regenerate in the
     SignPath portal and update the `SIGNPATH_API_TOKEN` secret in
     GitHub Settings → Secrets.
   - **Signing policy mismatch** → the `SIGNPATH_SIGNING_POLICY`
     variable doesn't match a policy in the DART project on SignPath.
     Check the SignPath portal for the policy slug.

   After fixing, re-push the tag to re-run the workflow (`git tag -d
   v1.0.2 && git push origin :refs/tags/v1.0.2 && git tag -a v1.0.2
   -m "DART v1.0.2" && git push origin v1.0.2`). The old failed run
   stays in the Actions history for reference.

---

## PART 6 — One-time SignPath setup for signed releases

Done once, before your first signed release. Covers applying to
SignPath's open-source programme, wiring their service into this repo,
and setting the GitHub secrets the workflow expects.

### 6A. Apply to SignPath's OSS programme

1. Open `docs/SIGNPATH_APPLICATION.md` in your clone. It is already
   drafted for DART — project name, description, licence, why signing
   matters, release process, EV-cert rationale.
2. Go to <https://signpath.io/open-source> and fill in the application
   form, copying from the drafted file.
3. Submit. Approval typically takes 1-2 weeks; SignPath may ask follow
   up questions by email.

### 6B. SignPath portal setup (after approval)

When SignPath approves, they will create an organisation for you and
walk you through:

1. **Creating the DART project.** Note the **project slug** (usually
   `dart`) — the workflow passes this as `SIGNPATH_PROJECT_SLUG`.
2. **Creating a signing policy** (usually `release-signing`). Note
   the policy slug — the workflow passes this as
   `SIGNPATH_SIGNING_POLICY`.
3. **Linking the GitHub repository.** SignPath needs a trust policy
   that references this repo (`Snoopy-442vWG/DART`) and workflow file
   (`.github/workflows/release.yml`). They provide the setup UI; just
   point it at this repo.
4. **Generating an API token.** Under User → API tokens, create a
   token scoped to the DART project. Copy it — you won't see it again.

### 6C. Configure the GitHub secrets and variables

In this repo on github.com:

1. **Settings → Secrets and variables → Actions → New repository secret**:
   - Name: `SIGNPATH_API_TOKEN`
   - Value: the API token from step 6B.4.
2. **Settings → Secrets and variables → Actions → Variables tab →
   New repository variable** (three of them):
   - Name: `SIGNPATH_ORGANIZATION_ID` — Value: your SignPath org UUID
     from the portal.
   - Name: `SIGNPATH_PROJECT_SLUG` — Value: the project slug
     (usually `dart`).
   - Name: `SIGNPATH_SIGNING_POLICY` — Value: the policy slug
     (usually `release-signing`).

### 6D. Test it

Push a test tag (e.g. `v1.0.2-test1`) and watch the Actions run. On
success, delete the test release and test tag before proceeding with
the real `v1.0.2`.

Once everything checks out, the rest of DART's life is just PART 5
(bump versions, commit, tag, push) — SignPath and GitHub Actions
handle the rest.

---

## PART 6 — When I send you a new `index.html` from Claude

Most updates between releases are just changes to the web app
(`DART\Resources\index.html`) — the C# shell around it rarely changes.
To roll in a new `index.html`:

1. Save the new file over the top of `DART\Resources\index.html`.
2. If the update added any NEW image or resource file (e.g. a new
   reference diagram), drop it into `DART\Resources\` too. The `.csproj`
   copies everything in `Resources\**` automatically, so you do not have
   to edit the project file.
3. In Visual Studio: **Build → Rebuild Solution**. Press **Ctrl+F5** to
   spot-check the change. If you want to cut a new release, follow
   PART 5 from step 1 onward; otherwise just keep the fresh binary for
   local use.

> You do NOT need to touch `DART.csproj`, `MainWindow.xaml`,
> `installer\DART.iss`, or anything in the `DART\` folder outside of
> `Resources\` for a plain web-app refresh.

---

## Troubleshooting

- **WebView2 missing / DART opens blank** — install from
  <https://developer.microsoft.com/microsoft-edge/webview2/> (Evergreen
  Standalone Installer, x64). Relaunch DART.

- **"Unable to find .NET 8 SDK"** — Visual Studio Installer → Modify →
  **.NET desktop development** workload ticked → Install → relaunch
  Visual Studio.

- **Build error about Microsoft.Web.WebView2** — right-click the DART
  project in Solution Explorer → **Manage NuGet Packages** → **Restore**
  (if the yellow banner is up) → try **Build → Rebuild Solution** again.

- **Inno Setup compile fails with `Source file not found`** — DART
  wasn't built yet, or its build output isn't where the `.iss` expects
  it. In Visual Studio: confirm Release / x64 is selected,
  **Build → Rebuild Solution**, then check File Explorer for
  `DART\bin\x64\Release\net8.0-windows\DART.exe`. If that file is
  missing the build didn't complete.

- **Inno Setup compile fails with `cannot create output file` or
  `cannot open file for writing`** — the previous `DART Installer.exe`
  is still open or running. Close any running installer window and try
  F9 again.

- **`DART.exe` in `bin\x64\Release\net8.0-windows\` shows a generic
  page icon** in File Explorer — the icon didn't get embedded during
  build. In VS: right-click the **DART** project → **Properties** →
  **Application** tab → confirm **Icon** reads `Resources\DART.ico`
  (if empty, Browse → pick it from `DART\Resources\DART.ico`). Then
  **Build → Clean Solution** → **Build → Rebuild Solution**.

- **Installed DART shortcut shows a generic page icon** — this bug was
  specific to the Visual Studio Installer Projects (`.msi`) approach
  used in v1.0.0. The Inno Setup `.exe` installer shipping in v1.0.1+
  fixes it. If you are still seeing it after installing from the
  Inno Setup installer, confirm that you are actually running
  `DART Installer.exe` (not an older `.msi`), and that `DART.exe` in
  the install folder shows the correct icon in Explorer. If the exe is
  correct but the shortcut is not, Windows is holding a stale icon
  cache — reboot, or delete the shortcut and reinstall.

- **"Windows protected your PC" SmartScreen warning when installing** —
  normal for a brand-new unsigned installer with no download history.
  Click **More info** → **Run anyway**. SmartScreen reputation builds
  up as more people download the same file; it will go away on its own
  after enough downloads.
