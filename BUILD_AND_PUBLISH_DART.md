# DART — Beginner's Guide: Build the Installer, Put It on GitHub, Share It

Written for someone who has never done this. Do the parts in order. Take your
time; nothing here can break your working copy as long as you follow the
"make a backup" step in Part 0.

**Words you will see:**
- **Build** — turn the source code into a program you can run.
- **Installer / .msi** — one file people double-click to install DART.
- **GitHub** — a website that stores code and lets you share files.
- **Fork** — your own copy of someone else's project on GitHub.
- **Branch** — a named version of the project inside your fork (like a labeled folder).
- **Commit** — saving a snapshot of your changes with a note.
- **Release** — a page on GitHub where people download your installer.
- **Artifact (Claude)** — the live DART web app in Claude. The source file is `index.html`.

---

## PART 0 — Before you start (5 minutes)

### What you need installed

- **Visual Studio 2022** (17.14 or newer), with:
  - **.NET desktop development** workload (Visual Studio Installer → Modify → tick it)
  - **Microsoft Visual Studio Installer Projects** extension
    (Extensions → Manage Extensions → Online → search "Installer Projects" →
    Download → close VS → run the VSIX installer → reopen VS)
- **.NET 8 SDK** (bundled with the .NET desktop development workload above)
- **GitHub Desktop** (<https://desktop.github.com>)
- **Microsoft Edge WebView2 Runtime** (comes with Windows 11 and up-to-date
  Windows 10; otherwise grab the Evergreen Standalone Installer x64 from
  <https://developer.microsoft.com/microsoft-edge/webview2/>)

> If Visual Studio 2022 is already on your PC from building JAFDTC, you
> already have all of the above except maybe the Installer Projects extension.

### Clone the source from GitHub

1. Open **GitHub Desktop**. Menu **File → Clone repository…**.
2. Click the **GitHub.com** tab, find **Snoopy-442vWG/DART**, click it.
3. Under **Local path** pick an empty folder, e.g.
   `C:\Users\YOURNAME\Documents\GitHub\DART`. Click **Clone**.
4. Once the clone finishes, in GitHub Desktop click **Current branch**
   (top middle) → tick **442-vWG-1.0.0**. This is the release branch —
   the `v1.0.0` tag targets it, so you build from it.

Your clone folder should contain this layout:

   ```
   DART\
     DART.sln                       (the Visual Studio solution)
     README.md
     CHANGELOG.md
     LICENSE                        (full GNU GPLv3 text — ships as-is)
     BUILD_AND_PUBLISH_DART.md      (this guide)
     .gitignore                     (excludes bin/, obj/, .vs/, *.msi, etc.)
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

> `VERSION.txt` is not in the clone yet — you create it and commit it
> **last**, after the release goes live on GitHub (Part 3B below).

### License

`LICENSE` already contains the full, verbatim GNU GPLv3 text as published by
the Free Software Foundation. Do not edit it. The Installer Projects step in
Part 2 will pick it up automatically with the rest of the project, and GitHub
shows the **GPL-3.0** badge on the repo page.

---

## PART 1 — Build the application (first time only)

### 1A. Open the project

1. Start **Visual Studio 2022**.
2. On the start screen click **Open a project or solution**.
3. Browse to the unzipped folder, click **DART.sln**, click **Open**.
4. Wait until the bar at the bottom stops showing "Restoring…" or "Loading…"
   (first time it will download the WebView2 NuGet package; can take a minute).

### 1B. Choose Release and x64

1. Look at the toolbar across the top. Find the box that says **Debug**. Click
   its arrow and pick **Release**.
2. Next to it is a box that may already say **x64**. Make sure it is **x64**
   (it cannot be `Any CPU` — DART is x64-only).

### 1C. Build

1. Menu **Build → Rebuild Solution**.
2. Watch the **Output** window at the bottom (menu **View → Output** if hidden).
3. When it finishes it says something like `Rebuild All: 1 succeeded, 0 failed`.
   That is good.
4. **If it says "failed":** take a screenshot of the **Error List**
   (menu **View → Error List**) and send it to me.

### 1D. Try it from Visual Studio

1. Press **Ctrl+F5** (menu **Debug → Start Without Debugging**).
2. A window opens titled **DART — Delivery Analysis and Reference Tool**
   and the tool loads.
3. Click through a couple of munitions and make sure the Z-sled and
   pop-up diagrams render. Spot-check these buttons:
   - **ABOUT** (right side of the toolbar, under the window close button)
     — opens the About dialog; confirm it shows **GPLv3**.
   - **DEFINITION** (above the PROFILE NAME field in DELIVERY PARAMETERS)
     — opens the profile-naming-convention modal.
   - **Z-SLED DIAGRAM DEFINITIONS** and **POP-UP DIAGRAM DEFINITIONS**
     (next to the Z-SLED and POP-UP DIAGRAM headers) — each opens its
     reference-image modal.
4. Pick **CBU-87** from the MUNITION dropdown. PROFILE NAME should start
   `87G…` (default HOF G, 1800 ft, SPIN 3, 1000 RPM). Change the
   **HOF** dropdown in WEAPON CONFIGURATION to **E** — the profile name
   must update to `87E…` live. Pick **CBU-97** — profile defaults to
   `97E…` (HOF E, 1200 ft, SPIN 1, 0 RPM). Close the window when done.

> **If the window is blank or shows a WebView2 error:** install the
> Microsoft Edge WebView2 Runtime from
> <https://developer.microsoft.com/microsoft-edge/webview2/> (Evergreen
> Standalone Installer, x64). Relaunch DART.

---

## PART 2 — Add the Installer project (first time only)

The DART source does NOT include a `DART Installer` project because
Installer Projects files are generated by Visual Studio and are painful to
hand-write. You add one with the GUI, same as you did for JAFDTC.

### 2A. Add a new Setup Project

1. In **Solution Explorer** (menu **View → Solution Explorer** if hidden)
   right-click the top row **Solution 'DART'** → **Add → New Project…**.
2. In the search box type **Setup Project**.
3. Pick **Setup Project** (Visual Studio Installer). Click **Next**.
4. **Project name**: `DART Installer`.
5. **Location**: leave as the default (sibling of the `DART` folder).
6. Click **Create**.

A new project called `DART Installer` appears in Solution Explorer, with a
window titled **File System (DART Installer)** showing **Application Folder**,
**User's Desktop**, and **User's Programs Menu**.

### 2B. Add the DART files to the installer

> **Important:** do NOT use **Add → Project Output → Primary output** for a .NET 8
> project. In .NET 8 the "primary output" is `DART.dll` (the managed IL assembly),
> not the launcher `.exe` — any shortcut pointing at it fails to start the app
> and the installer can be missing the native WebView2 loader and the runtime
> config files. Drag the whole `bin\x64\Release\net8.0-windows\` folder instead, so
> the installer gets `DART.exe`, `DART.dll`, `DART.runtimeconfig.json`, the
> WebView2 DLLs, and the `Resources\` subfolder exactly as DART expects them.

1. In Visual Studio, build the DART project once in Release/x64 so the
   output exists: menu **Build → Rebuild Solution** (ignore the installer
   error for now if one appears — we're only after the `bin` folder).
2. Open **File Explorer** separately and navigate to
   `DART\bin\x64\Release\net8.0-windows\` inside your clone. **The `x64\`
   in the middle of the path matters** — `DART.csproj` pins
   `<PlatformTarget>x64</PlatformTarget>`, which makes the build output land
   under `bin\x64\...`, NOT under `bin\...`. A plain `bin\Release\net8.0-windows\`
   folder, if one exists, is leftover debris from an earlier build config and
   will contain a stale `DART.exe` that is missing its embedded icon — delete
   that plain folder outright so you never drag from it by mistake. You should
   see
   `DART.exe`, `DART.dll`, `DART.runtimeconfig.json`, `DART.deps.json`,
   several `Microsoft.Web.WebView2.*.dll` files, `WebView2Loader.dll`, a
   `Resources` subfolder, and a `runtimes` subfolder.
3. In Solution Explorer, right-click **DART Installer** → **View → File System**
   (if the File System window closed).
4. Click **Application Folder** in the left list of the File System window.
5. In File Explorer, **select every file AND both subfolders** (`Resources`
   and `runtimes`) in `bin\x64\Release\net8.0-windows\` (Ctrl+A). Drag the whole
   selection onto the **right pane** of the File System window (the one
   showing Application Folder's contents). Everything should appear there,
   with `Resources` and `runtimes` as folders (not flattened).
6. **Trim the `runtimes\` folder to x64 only.** In the File System window
   double-click **runtimes** → delete the `win-x86` and `win-arm64`
   subfolders (and `arm64` if it's a separate entry). Keep only `win-x64`.
   This matches `<PlatformTarget>x64</PlatformTarget>` in `DART.csproj` and
   trims 5–10 MB of unused native loaders from the installer.
7. **Do not** use **Add → Project Output…** for the DART project at all — the
   drag-drop above replaces it.

Your Application Folder should end up looking like:

```
DART.exe
DART.dll
DART.runtimeconfig.json
DART.deps.json
Microsoft.Web.WebView2.Core.dll
Microsoft.Web.WebView2.Wpf.dll
WebView2Loader.dll
Resources\           (index.html, DART.ico, FAQ images, side-profile base, …)
runtimes\win-x64\    (native WebView2 loader per platform — win-x64 only)
```

If you ever rebuild DART's source and files change under `bin\x64\Release\...`,
delete everything in Application Folder and drag it in again (and re-trim
`runtimes\` to x64). The installer packages whatever was dragged in, not
the live `bin` folder.

### 2C. Add a Desktop shortcut and Start Menu shortcut

> **Important:** create the shortcut from **`DART.exe` specifically**, not from
> any "Primary output" entry. `DART.exe` is the launcher that .NET 8 runs; a
> shortcut to `DART.dll` or to a "Primary output" alias either opens an empty
> folder or does nothing at all.

1. In the File System window, click **Application Folder**. In the right pane
   you should see `DART.exe` (from step 2B).
2. **Right-click `DART.exe`** → **Create Shortcut to DART.exe**.
3. Rename the new shortcut to **DART** (click it once, pause, click again, type
   `DART`, press Enter).
4. Click the shortcut once → press **F4** to open Properties.
5. In Properties, find **Icon** → click the **(…)** / Browse button → **Browse…**
   → **Add File…** → browse to your clone's `DART\Resources\DART.ico` →
   **Open** → **OK** → **OK**. The shortcut's icon preview in the right pane
   should switch to the DART icon.
6. Drag the shortcut from the right pane onto **User's Desktop** in the left pane.
7. Repeat steps 2–5 to make a second shortcut from `DART.exe`, name it **DART**,
   set its icon the same way, and drag it onto **User's Programs Menu**.

After both shortcuts are placed, your File System window should show:
- **Application Folder** → DART.exe, DART.dll, the WebView2 DLLs, Resources\, etc.
- **User's Desktop** → one **DART** shortcut with the DART icon
- **User's Programs Menu** → one **DART** shortcut with the DART icon

If a shortcut still shows a blank icon after step 5, open its Properties again,
set **Icon** to `(None)`, press OK, then set it back to the ico file. VS
sometimes caches an "Invalid icon file 'DART'" state and re-picking the file
clears it.

### 2D. Set installer properties

1. In Solution Explorer click **DART Installer** once.
2. Open Properties: **View → Properties Window** (or **F4**).
3. In the Properties list, set:
   - **AddRemoveProgramsIcon** → **(Browse…)** → `DART\Resources\DART.ico`
   - **Author** → `442 vWG by Snoopy`
   - **Manufacturer** → `442 vWG by Snoopy` (no `/` in the name)
   - **Manufacturer URL** → `https://github.com/Snoopy-442vWG/DART`
   - **ProductName** → `DART`
   - **Title** → `DART Installer`
   - **Version** → match `DART.csproj` (`1.0.0` for this first release)
   - When Visual Studio asks about **ProductCode** / **PackageCode**,
     click **Yes**.
4. Leave **InstallAllUsers** at `False` (per-user install; no admin needed).
   Set it to `True` only if you want admin-required installs.

### 2E. Make sure the installer builds in Release

1. Menu **Build → Configuration Manager**.
2. In the row for **DART Installer**, make sure **Build** is ticked under
   Release / x64 (or `Any CPU`, whichever shows).
3. Click **Close**.

### 2F. Build the installer

1. Menu **Build → Rebuild Solution**.
2. In Solution Explorer, right-click **DART Installer** →
   **Open Folder in File Explorer**.
3. Open the **Release** folder. You should see **DART Installer.msi**.
   That is the installer. Its full path on disk will be something like
   `<clone>\DART Installer\Release\DART Installer.msi` — jot that path
   down, you'll attach that file to the GitHub release in Part 3.

### 2G. Test the installer yourself

1. Double-click **DART Installer.msi** and click through the wizard.
2. A **DART** shortcut appears on your desktop. Double-click it. DART opens.
3. Click **ABOUT** (top-right in the toolbar, below the window close button).
   Confirm it says **GPLv3**. Click the two **…DIAGRAM DEFINITIONS** buttons —
   each should open a reference-image modal.
4. If everything works, uninstall it
   (Windows **Add or remove programs** → DART → Uninstall).
5. If it does not, send me a screenshot of the error and tell me which step
   failed.

> **Expected cosmetic glitch (v1.0.x):** the desktop and Start-Menu DART
> shortcuts come up with a generic page icon instead of the DART crosshair.
> Known issue, documented in `CHANGELOG.md` → **Known issues**. The app
> launches and runs normally — `DART.exe` itself has the proper icon
> embedded (you can verify in Explorer under
> `C:\Program Files\442 vWG\DART\DART.exe` after install). Fix planned for
> v1.0.1 by switching the installer to Inno Setup.

---

## PART 3 — Publish the GitHub release

The repository (`Snoopy-442vWG/DART`), the `442-vWG-1.0.0` branch, and all the
source are already on GitHub. Your `.msi` from Part 2 is the only new
artifact that needs to get published.

### 3A. Draft the release and attach the installer

1. Open <https://github.com/Snoopy-442vWG/DART>. Click **Releases** (right
   side) → **Draft a new release** (or **Create a new release**).
2. **Choose a tag**: type **v1.0.0** exactly (lowercase **v**, then
   **1.0.0**). Click **Create new tag: v1.0.0 on publish**.
3. **Target**: choose **442-vWG-1.0.0**.
4. **Release title**: `DART 1.0.0`.
5. **Description**: open `CHANGELOG.md` from your clone in Notepad, copy
   everything, paste it in. (The CHANGELOG's Packaging section already
   states the GPLv3 license.)
6. Drag **DART Installer.msi** (full path from Part 2F — usually
   `<clone>\DART Installer\Release\DART Installer.msi`) into the box that
   says "Attach binaries by dropping them here". Wait for the upload bar to
   finish. **Do not rename the file.** (GitHub shows it as
   `DART.Installer.msi`; that is expected — spaces become dots in URLs.)
7. Leave **Set as the latest release** ticked.
8. Click **Publish release**.
9. Check the download link works: on the release page right-click
   **DART.Installer.msi**, copy the link address; it should be
   `https://github.com/Snoopy-442vWG/DART/releases/download/v1.0.0/DART.Installer.msi`.

### 3B. Create and commit VERSION.txt LAST

DART does not have an auto-update check yet (we can add one later like
JAFDTC's), but keeping `VERSION.txt` on the branch makes it easy to tell at
a glance what is live.

1. In your clone folder, open Notepad, type `v1.0.0`, and **Save As**
   `VERSION.txt` at the top of the clone (next to `DART.sln`). Set
   "Save as type" to **All Files** so Notepad doesn't add `.txt.txt`.
2. Back in GitHub Desktop, confirm **Current branch** says
   **442-vWG-1.0.0**.
3. In Changes, tick **VERSION.txt** (it will show as a new file).
4. In **Summary** type: `Version 1.0.0`.
5. Click the blue **Commit to 442-vWG-1.0.0**, then **Push origin**.

---

## PART 4 — Message to send testers (copy and paste)

> **DART 1.0.0** — <paste release URL>
>
> Download `DART Installer.msi` from the release page and double-click it to
> install. Click through the wizard — no admin needed, per-user install.
> A **DART** shortcut appears on your desktop and in the Start Menu.
>
> **Known cosmetic quirk:** the shortcut icon comes up as a generic page
> icon instead of the DART crosshair. The app itself works normally — this
> is a cosmetic-only installer bug being fixed in v1.0.1. The DART icon IS
> correct on `DART.exe` itself under `C:\Program Files\442 vWG\DART\` and
> on the window titlebar after launch.
>
> Requires Windows 10/11 and the Microsoft Edge WebView2 Runtime
> (pre-installed on Windows 11 and up-to-date Windows 10 — grab the standalone
> installer from <https://developer.microsoft.com/microsoft-edge/webview2/> if
> DART opens blank).
>
> Report bugs with a screenshot of what you clicked and what the tool showed.

---

## PART 5 — Releasing version 1.0.1, 1.0.2, etc.

1. Open `DART\DART.csproj` in Notepad and change `<Version>`,
   `<FileVersion>`, `<AssemblyVersion>` (e.g. `1.0.1`).
2. In Visual Studio, click **DART Installer** in Solution Explorer, press
   **F4**, change **Version** to **1.0.1**, and answer **Yes** to the new
   ProductCode prompt.
3. Update `CHANGELOG.md` with a new section at the top:
   `## v1.0.1 — YYYY-MM-DD` and a bullet list of what changed.
4. Build **Release/x64 → Rebuild Solution**.
5. In GitHub Desktop commit everything **except VERSION.txt**, push.
6. On GitHub, **Draft a new release** → tag `v1.0.1` → paste the new
   changelog → attach the new `DART Installer.msi` → **Publish release**.
7. **Last**: edit `VERSION.txt` so it says `v1.0.1`, commit, push.

---

## PART 6 — When I send you a new `index.html` from Claude

Most updates between releases are just changes to the web app
(`DART\Resources\index.html`) — the C# shell around it rarely changes.
To roll in a new `index.html`:

1. Save the new file over the top of `DART\Resources\index.html`.
2. If the update added any NEW image or resource file (e.g. a new reference
   diagram), drop it into `DART\Resources\` too. The `.csproj` copies
   everything in `Resources\**` automatically, so you do not have to edit
   the project file.
3. In Visual Studio: **Build → Rebuild Solution**. Press **Ctrl+F5** to spot-
   check it. Then rebuild the Installer and follow Part 5 if you want to cut
   a new release, or just keep the fresh binary for local use.

> You do NOT need to touch `DART.csproj`, `MainWindow.xaml`, or anything in
> the `DART\` folder outside of `Resources\` for a plain web-app refresh.

---

## Troubleshooting

- **WebView2 missing** — install from
  <https://developer.microsoft.com/microsoft-edge/webview2/> (Evergreen
  Standalone).
- **Blank window after install** — the installer did not copy the `Resources`
  folder. In Part 2B, go back to the Installer's File System → Application
  Folder and confirm that a `Resources\` subfolder is there with
  `index.html`, `DART.ico`, the FAQ reference PNGs, and the side-profile
  base image. If it's missing, re-drag the full contents of
  `DART\bin\x64\Release\net8.0-windows\` (including the `Resources\`
  subfolder) in and rebuild the installer.
- **DART.exe not in the installed folder / empty install** — Primary Output
  was used instead of the drag-drop in Part 2B. Primary Output on .NET 8
  gives you `DART.dll`, not the launcher `DART.exe`. Delete the Primary
  Output reference and do the drag-drop procedure in Part 2B.
- **Shortcut shows a generic page icon instead of the DART crosshair** —
  Known v1.0.x issue with Visual Studio Installer Projects advertised
  shortcuts on Windows 11. Not caused by anything you did. Documented in
  `CHANGELOG.md` under "Known issues". Fix (swap to Inno Setup) ships in
  v1.0.1. Not a reason to block the release.
- **`DART Installer` is greyed out in Solution Explorer** — the Installer
  Projects extension is missing. Extensions → Manage Extensions → search
  "Microsoft Visual Studio Installer Projects" → Download → close Visual
  Studio → run the installer → reopen.
- **"Unable to find .NET 8 SDK"** — Visual Studio Installer → Modify →
  **.NET desktop development** workload ticked → Install → relaunch Visual
  Studio.
- **Build error about Microsoft.Web.WebView2** — right-click the DART project
  in Solution Explorer → Manage NuGet Packages → make sure
  `Microsoft.Web.WebView2` is installed (any 1.0.* version).
- **GitHub Desktop shows hundreds of changed files** — line-ending issue.
  **Repository → Open in Command Prompt**, type
  `git config core.autocrlf true`, press Enter, reopen GitHub Desktop.
- **GitHub repo does not show "GPL-3.0" badge** — the shipped `LICENSE` is
  already the full FSF-published GPLv3 text and GitHub auto-detects it. If
  the badge is gone, `LICENSE` has been overwritten or truncated locally —
  restore it from an unmodified copy of the source zip (or any commit on
  `main`) and commit.
- **FAQ images don't show in the modal** — `zsled_ref.png` or `popup_ref.png`
  missing from `DART\Resources\`. Check the folder, re-paste from the
  source zip if needed, rebuild.
- **Anything else** — send me a screenshot and tell me which step number
  you're on.
