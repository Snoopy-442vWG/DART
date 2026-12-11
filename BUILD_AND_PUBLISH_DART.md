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
  release branch — v1.0.1, v1.1.0 and every future tag point at commits
  on it; the branch name is historical and does not change with each
  release).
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
   every release tag (v1.0.1, v1.1.0 …) points at a commit on it.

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

**Every time you start a new release (v1.1.0, v1.1.1, …) do this pull first.**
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
3. Spot-check the carry-over v1.0.1 behavior:
   - Upper-right corner shows **v1.1.0** (or whatever version you are
     building) in **bold black** — the v1.1.0 chip was changed from the
     light-blue inherited colour to black for readability against the blue
     header. If you see a washed-out blue chip, you are running a stale
     build — redo 1A step 4 (delete `bin\` and `obj\`) and
     **Build → Rebuild Solution** again.
   - **ABOUT** (right side of the toolbar, under the window close button)
     — confirm it shows **v1.1.0** and **GPLv3**, and that the
     "Plan delivery parameters…" line links to **JAFDTC (442 vWG)**
     (the link should open `github.com/Snoopy-442vWG/JAFDTC` in your
     default browser).
   - **No red bar at the top of the window.** v1.0.1 removed the diagnostic
     error catcher that was on during testing.
   - Press **F12**. Nothing should happen. v1.0.1 disabled DevTools.
   - **Try to drag the window around by its title bar.** It should move
     freely. Also resize it smaller — the whole app should scale down
     without the title bar getting pushed off-screen.
   - **Hover any field label** (e.g. "FLOOR OVRD", "DTOF", "IHP") — a
     tooltip appears after about a second explaining what the field is.
   - Switch MUNITION to **MK-82LD** → pick TYPE **DB**, dive **45°**,
     qty **2**. Then switch TYPE to **HADB** — the sled altitudes should
     rise noticeably (recovery jumps to ~5900 MSL, track time changes
     from 3 s to 5 s).
   - With MK-82LD still selected, change ENTRY to **DIRECT POP**. The
     POP-UP DIAGRAM and SIDE PROFILE cards should appear on the right
     pane.
   - Click the **Pop-out** button on any of the three diagram cards.
   - Click **Z-SLED FAQ** in the header row of the Z-Sled card.
   - Switch MUNITION to **GAU-8/A**. A new **AMMO** field appears next to
     TYPE.

4. Spot-check the **new v1.1.0 behaviour**:
   - **Night-kneeboard mode.** Click **Night: Off** in the toolbar — it
     flips to **Night: On** and all three diagram cards invert colours
     (black lines become white on black, red target marker stays red).
     Click again to return to day colours. Choice persists across
     relaunches.
   - **G loading at each pop waypoint.** With MK-82LD + DIRECT POP still
     selected, look at the SIDE PROFILE card — each waypoint block
     (ACTION, PUP, PDP, APEX, RA, MRA) has a bold blue G reading beneath
     it (PUP/PDP read 3.0, APEX/RA 1.0, MRA 4.0).
   - **DSMS Profile FUZE select.** Look in the WEAPON CONFIGURATION card
     — there's a new **FUZE** dropdown next to TAIL FUZE WELL with
     options **N/T**, **N**, **T**. For MK-82LD it defaults to **N/T**.
     Switch MUNITION to **MK-82AIR** → TYPE **LAHD** — the FUZE dropdown
     auto-picks **N/T**. Now change TYPE to **LALD** — FUZE auto-picks
     **N**. Change it back manually to **N/T** — the FUZE dropdown
     borders yellow (INVALID FUZING warning — hover for the reason).
   - **Saved Profiles workflow.** On MK-82LD + LALD + 2 qty, click
     **Save Profile**. Toast confirms the save. Open **Saved Profiles**
     (top right). Click the row to reload it. Tick its checkbox, leave
     **INCLUDE DIAGRAMS** unchecked, click **Export Selected (CSV)** —
     downloads `DART_profiles_YYYYMMDDTHHMM.csv`. Open it in
     Excel / Notepad to confirm columns and rows parse cleanly.
   - **INCLUDE DIAGRAMS wraps BOTH exports.** Back in Saved Profiles,
     tick **INCLUDE DIAGRAMS** and click **Export Selected (CSV)** —
     downloads `DART_CSV_Export_DDMMMYY.zip` (e.g. `DART_CSV_Export_11DEC26.zip`)
     containing `DART_profiles.csv` plus Z-sled / Pop-up / Side Profile
     PNGs for the ticked profile. Now click **Export to JAFDTC** with
     INCLUDE DIAGRAMS still ticked — downloads
     `DART_EXPORT_JAFDTC_DDMMMYY.zip` with the `.jafdtc` JSON plus PNGs
     for every saved profile. Untick INCLUDE DIAGRAMS and click
     **Export to JAFDTC** again — downloads `DART_profiles.jafdtc` as a
     bare JSON file.
   - **Update modal rehearsal (optional).** DART checks GitHub Releases
     once every 24 hours and opens a one-shot modal when a newer tag is
     out. You can verify the modal UI without a real newer release:
     open DevTools *before* launching… wait, DevTools is disabled in
     release builds. Skip this check unless you've temporarily set
     `aboutVersionBuild` in the HTML back to a lower string for a
     dev build. In real use, testers running v1.1.0 will see the
     modal on their first launch after you publish the v1.1.1 (or
     later) release in PART 3.
5. Close the window when done.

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

> If you have an older DART version still installed (e.g. v1.0.1), the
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
  page icon).
- **Start Menu → DART** also shows the crosshair icon.
- **Windows Settings → Apps → Installed apps** lists **DART 1.1.0**,
  publisher **442 vWG by Snoopy**, with the DART crosshair icon.
- DART's window header reads **v1.1.0** in bold black.
- **ABOUT** (top right) shows v1.1.0 and GPLv3, with the "JAFDTC (442 vWG)"
  link visible in the body text.
- **Z-SLED FAQ / POP-UP FAQ / DEFINITION** buttons each open as a
  separate OS window (not an inline modal) with their reference image
  showing inside.
- Switch MUNITION to MK-82LD, TYPE to **HADB** — recovery altitude is
  around 5900 MSL (matches the HADB fix shipped in v1.0.1).
- Change ENTRY to **DIRECT POP**. The pop-up and side-profile cards
  appear. Pop-out buttons on all three diagram cards open their own OS
  windows while leaving the main DART window interactive. Each waypoint
  on the SIDE PROFILE card shows a bold blue G reading (new in v1.1.0).
- Hover any field label — tooltip appears.
- The WEAPON CONFIGURATION card shows a **FUZE** dropdown (N/T / N / T)
  next to TAIL FUZE WELL. Save a MK-82LD profile, open Saved Profiles,
  tick INCLUDE DIAGRAMS, and run both exports to confirm the
  `DART_CSV_Export_` and `DART_EXPORT_JAFDTC_` ZIP bundles download
  correctly.

If everything works, you're done with 2D. (You do NOT need to uninstall
your test install before publishing to GitHub — testers download the same
.exe from GitHub and install over their own old DART cleanly, same as
you just did.)

If something fails, see the Troubleshooting section at the end.

---

## PART 3 — Publish the GitHub release

The repository (`Snoopy-442vWG/DART`) and the `442-vWG-1.0.0` branch are
already on GitHub. Your `DART Installer.exe` from PART 2 is the only new
artifact that needs to get published.

### 3A. Draft the release and attach the installer

1. Open <https://github.com/Snoopy-442vWG/DART>. Click **Releases**
   (right side) → **Draft a new release** (or **Create a new release**).
2. **Choose a tag**: type **v1.1.0** exactly (lowercase **v**, then
   **1.1.0**). Click **Create new tag: v1.1.0 on publish**.
3. **Target**: choose **442-vWG-1.0.0** (yes — the same release branch
   that v1.0.0 and v1.0.1 sat on; the branch name is historical and
   does not change with each release. Releases are tags on that branch).
4. **Release title**: `DART 1.1.0`.
5. **Description**: open `CHANGELOG.md` from your clone in Notepad.
   Select and copy the entire **v1.1.0** section (from
   `## v1.1.0 — 2026-12-11` down to but NOT including the
   `## v1.0.1` line below it). Paste it in the Description box.
6. Drag **DART Installer.exe** (full path:
   `<clone>\installer\output\DART Installer.exe`) into the box that
   says "Attach binaries by dropping them here". Wait for the upload
   bar to finish. **Do not rename the file.** (GitHub shows it as
   `DART.Installer.exe`; that is expected — spaces become dots in URLs.)
7. Leave **Set as the latest release** ticked.
8. **Do not tick "Set as a pre-release"** — DART's in-app update checker
   uses GitHub's `releases/latest` API, which skips pre-releases. If you
   tick it, nobody will see the update prompt.
9. Click **Publish release**.
10. Check the download link works: on the release page right-click
    **DART.Installer.exe**, copy the link address; it should be
    `https://github.com/Snoopy-442vWG/DART/releases/download/v1.1.0/DART.Installer.exe`.

### 3B. Verify the update checker and launch modal pick it up

DART reads the latest release from
`https://api.github.com/repos/Snoopy-442vWG/DART/releases/latest` and
compares against the running version. v1.1.0 adds a 24-hour cache so
a single user restarting the app many times does not hit GitHub's
60-requests-per-hour rate limit, and a one-shot launch modal that opens
once per detected tag.

1. Install an older DART (v1.0.1) on a test machine, or on your own PC
   roll back once to an older build you still have the installer for.
2. **Clear the cache from any previous check** before launching — in
   File Explorer navigate to
   `%LOCALAPPDATA%\Programs\DART\EBWebView\Default\Local Storage\` and
   delete the folder (DART recreates it on next launch). This forces a
   fresh GitHub API call instead of a cached verdict. (You can skip
   this if the test machine has never launched DART before.)
3. Launch DART. Within a few seconds:
   - A small yellow **Update v1.1.0 available** link should appear next
     to the version chip in the upper-right. Clicking it opens the
     v1.1.0 release page in your default browser.
   - The **Update Available** modal pops up with the DART icon, the new
     version tag, the currently installed version, and a "What's new"
     preview built from the CHANGELOG body you pasted in 3A step 5.
     Clicking **Download Now** opens the release page; **Later** closes
     the modal without opening anything; the **X** does the same.
     Either way, the modal does not re-pop for v1.1.0 on subsequent
     launches (the dismissal is tag-pinned in localStorage).
4. The ABOUT dialog should also show **Update available: v1.1.0 on
   GitHub.** on its own line under the build line.

If the modal doesn't appear and the yellow badge doesn't show, check
that ABOUT reads something other than "You are on the latest version."
or "Could not reach GitHub to check for updates." — the first means
the cache still has a valid "up to date" verdict (clear it as in
step 2), the second means the test machine has no internet or
GitHub is unreachable. No error popups: the check is silent by design.

(There is no `VERSION.txt` file to update. Earlier guide revisions
mentioned one; it was dropped in v1.0.1 in favour of this live GitHub
check.)

---

## PART 4 — Message to send testers (copy and paste)

> **DART 1.1.0** — <paste release URL>
>
> Download `DART Installer.exe` from the release page and double-click
> it to install. Click **Yes** if Windows asks whether to allow it. The
> installer walks you through the wizard — no admin needed, per-user
> install. A **DART** shortcut appears on your desktop and in the Start
> Menu.
>
> If you already have DART 1.0.x installed, this installer upgrades it
> in place — you don't need to uninstall the old one first. An **Update
> Available** modal will pop at the first launch telling you about this
> release; clicking **Later** or **X** closes it (the badge in the top
> toolbar stays visible as a reminder).
>
> New in v1.1.0: night-kneeboard mode toggle in the toolbar;
> G-loading numbers on every pop waypoint; multi-profile CSV mission-card
> export with per-row checkboxes; INCLUDE DIAGRAMS checkbox bundles
> Z-sled / Pop-up / Side Profile PNGs into both CSV and JAFDTC exports;
> DSMS Profile FUZE select (N/T · N · T) in Weapon Configuration with
> auto-pick on MK-82 Air by release type and live INVALID FUZING warnings;
> Saved Profiles → JAFDTC now exports MinAlt / DesTOF / HDTOF / LDTOF /
> MinTOF correctly (prior builds wrote those empty). See the release
> notes for the complete list.
>
> Requires Windows 10 or 11 and the Microsoft Edge WebView2 Runtime
> (pre-installed on Windows 11 and up-to-date Windows 10 — if DART opens
> to a blank window, grab the standalone installer from
> <https://developer.microsoft.com/microsoft-edge/webview2/>).
>
> Report bugs with a screenshot of what you clicked and what the tool
> showed.

---

## PART 5 — Releasing version 1.1.1, 1.2.0, etc.

Each new release repeats a short cycle. Everything stays on the
`442-vWG-1.0.0` release branch; only the tag changes.

1. **Bump the version** in TWO files (both are in your clone):

   **a. `DART\DART.csproj`** — change the three `<Version>` /
   `<FileVersion>` / `<AssemblyVersion>` lines (e.g. `1.1.0` → `1.1.1`).

   **b. `installer\DART.iss`** — change the single line that reads
   `#define MyAppVersion  "1.1.0"` to the new version (e.g. `"1.1.1"`).
   The `AppId` GUID stays the same — DO NOT change it, or Windows will
   treat the new version as a separate product and leave the old one
   behind.

2. **Update the UI version** in `DART\Resources\index.html`. Search for
   `DART_VERSION='` (one line near the top of the second `<script>`
   block) and change the value (e.g. `'1.1.0'` → `'1.1.1'`). This one
   line drives the upper-right version chip, the ABOUT dialog header,
   and the ABOUT dialog build line — JavaScript populates all three on
   page load. DO NOT change any other `v1.1.0` text you find in the
   HTML (there are two literal `v1.1.0` fallbacks the JS overrides on
   launch; editing them is optional and only affects the split-second
   between DOM load and JS execution).

3. **Add a new CHANGELOG entry** at the top of `CHANGELOG.md`:
   `## v1.1.1 — YYYY-MM-DD` followed by a bullet list of what changed.
   Leave the existing v1.1.0, v1.0.1 and v1.0.0 sections below it
   untouched.

4. **Build DART**: VS → **Build → Clean Solution** → **Build → Rebuild
   Solution**. Confirm `1 succeeded, 0 failed`.

5. **Compile the installer**: open `installer\DART.iss` in the Inno
   Setup Compiler → **F9**. Confirm `Successful compile`.

6. **Test the fresh `DART Installer.exe`** from `installer\output\`:
   install it, confirm the version strings and desktop icon.

7. **Commit everything** in GitHub Desktop (summary: `Bump to 1.1.1`),
   push.

8. **Draft a new GitHub release** → tag `v1.1.1` → target
   **442-vWG-1.0.0** → title `DART 1.1.1` → paste the new CHANGELOG
   section → attach the new `DART Installer.exe` → **Publish release**.
   The in-app update checker will pick up the new tag at the next
   launch (24h cache; up to one day stale per user) and show every
   v1.0.1+ user the yellow "Update available" link along with the
   one-shot **Update Available** modal.

> **Hotfixes.** If a published release has a bug and you need to
> replace the installer on the SAME version tag without bumping, you
> can edit the release and swap the attached `.exe` — the download URL
> stays identical. The update checker won't re-prompt users already on
> that tag (dismissal is tag-pinned), so this works only for issues
> you spot before most testers download. If testers already have the
> broken build, cut v1.1.2 and let the update-check modal pull them
> forward.

> **Future: automated signed releases.** `.github/workflows/release.yml`
> and `docs/SIGNPATH_APPLICATION.md` are checked in as a ready-to-go
> SignPath + GitHub Actions pipeline we can activate later. See the
> workflow file's header for how to flip it on. The manual flow above
> is the primary release path for now.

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

- **The Update Available modal keeps popping on every launch** — the
  dismissal didn't get recorded in localStorage. WebView2 stores it
  under `%LOCALAPPDATA%\Programs\DART\EBWebView\Default\Local Storage\`;
  if that folder is read-only or cleaned by an AV tool, the dismissal
  gets wiped between launches. Check permissions on the folder, or
  turn off any "clear web data on exit" setting your AV has for the
  DART folder. The yellow toolbar badge is harmless to leave visible.

- **The yellow Update Available badge is stuck on the latest version**
  — DART caches the GitHub answer for 24 hours. If you just published
  a new release and the badge still shows the old tag (or vice versa),
  wait up to a day for the next launch to re-fetch, or delete the
  localStorage folder above to force an immediate re-check.

- **"Windows protected your PC" SmartScreen warning when installing** —
  normal for a brand-new unsigned installer with no download history.
  Click **More info** → **Run anyway**. SmartScreen reputation builds
  up as more people download the same file; it will go away on its own
  after enough downloads.
