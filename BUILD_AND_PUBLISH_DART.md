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

### Grab the source

1. **Make a backup.** Save `DART_Source.zip` somewhere safe (for example to
   your Desktop) before unzipping it.
2. **Unzip it.** Right-click `DART_Source.zip` → **Extract All…** → pick a
   folder, e.g. `C:\Users\YOURNAME\Source\DART`. When Windows finishes you
   should see this layout:

   ```
   DART_Source\
     DART.sln                       (the Visual Studio solution)
     README.md
     CHANGELOG.md
     VERSION.txt                    (what's currently "live" on GitHub)
     LICENSE                        (GPLv3 — see "License file" below)
     BUILD_AND_PUBLISH_DART.md      (this guide)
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
   ```

### License file (important for GPLv3)

The `LICENSE` file as shipped is a short stub. **Before you publish a release on
GitHub**, replace it with the real one:

1. Open <https://www.gnu.org/licenses/gpl-3.0.txt> in your browser.
2. Press **Ctrl+A** then **Ctrl+C** to copy everything.
3. Open `LICENSE` in Notepad, select all, paste in, save.
4. That's it. GPLv3 requires the full license text to travel with the binary,
   and GitHub will pick it up automatically and show "GPL-3.0" on the repo page.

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
2. A window opens titled **DART — Delivery Analysis and Reference Tool** and
   the tool loads.
3. Click through a couple of munitions and make sure the Z-sled and pop-up
   diagrams render. Open the **ABOUT** button (top-right under the window
   controls) and the two **…DIAGRAM DEFINITIONS** buttons next to Z-SLED and
   POP-UP DIAGRAM. Close the window when done.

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

### 2B. Add the DART output to the installer

1. In Solution Explorer, right-click **DART Installer** → **View → File System**
   (if the File System window closed).
2. Click **Application Folder** in the left list.
3. Right-click in the right pane → **Add → Project Output…**.
4. **Project**: `DART`. **Primary output** is already ticked.
   **Configuration**: `(Active)`. Click **OK**.
5. Right-click in the right pane again → **Add → Project Output…** → tick
   **Content Files** (this adds the whole `Resources` folder — `index.html`,
   the icons, the watermark, the FAQ reference images, the side-profile base
   image). Click **OK**.

### 2C. Add a Desktop shortcut and Start Menu shortcut

1. In the File System window, click **Application Folder**. In the right pane,
   right-click **Primary output from DART (Active)** →
   **Create Shortcut to Primary output from DART (Active)**.
2. Rename the shortcut to **DART** (click it once, pause, click again, type
   `DART`, press Enter).
3. Click the shortcut once → press **F4** to open Properties.
4. In Properties, find **Icon** → click **(Browse…)** → **Browse…** →
   **Add File…** → browse to your clone's `DART\Resources\DART.ico` →
   **Open** → **OK** → **OK**.
5. Drag the shortcut from the right pane onto **User's Desktop** in the left pane.
6. Repeat steps 1–4 to make another shortcut, name it **DART** too, and drag
   it onto **User's Programs Menu**.

### 2D. Set installer properties

1. In Solution Explorer click **DART Installer** once.
2. Open Properties: **View → Properties Window** (or **F4**).
3. In the Properties list, set:
   - **AddRemoveProgramsIcon** → **(Browse…)** → `DART\Resources\DART.ico`
   - **Author** → `442 vWG by Snoopy`
   - **Manufacturer** → `442 vWG by Snoopy` (no `/` in the name)
   - **Manufacturer URL** → `https://github.com/Snoopy-442vWG/DART`
     (change to your fork's URL)
   - **ProductName** → `DART`
   - **Title** → `DART Installer`
   - **Version** → match `VERSION.txt` and `DART.csproj` (start at `1.0.0`)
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
   That is the installer.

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

---

## PART 3 — Put DART on GitHub (first time only)

If you already have a `Snoopy-442vWG/DART` repository from an earlier try,
skip to **3E**. GitHub Desktop should already be installed from your JAFDTC
work.

### 3A. Create an empty repository on GitHub

1. In your browser go to <https://github.com/new>.
2. **Repository name**: `DART`.
3. **Owner**: your `Snoopy-442vWG` organization (or your personal account).
4. **Description**:
   `DART — Delivery Analysis & Reference Tool — DCS A-10C II weapons delivery planning`
5. Pick **Public**.
6. Do NOT tick **Add a README** / **Add .gitignore** / **Choose a license** —
   we already have those files (and GitHub will detect `LICENSE` as GPL-3.0
   automatically).
7. Click **Create repository**.

### 3B. Clone it to your computer

1. Open **GitHub Desktop**. Menu **File → Clone repository…**.
2. Click the **GitHub.com** tab, find **Snoopy-442vWG/DART**, click it.
3. Under **Local path** pick a new empty folder, e.g.
   `C:\Users\YOURNAME\Documents\GitHub\DART`. Click **Clone**.

### 3C. Create the release branch

1. In GitHub Desktop click **Current branch** (top middle) → **New branch**.
2. Name: **442-vWG-1.0.0** (same convention as JAFDTC). Click **Create branch**.

### 3D. Copy the source into the clone

1. **Confirm you dropped the real GPLv3 text into `LICENSE`** (see Part 0).
2. Open the extracted source folder (the one that contains `DART.sln`).
3. Select everything inside it with **Ctrl+A**, copy with **Ctrl+C**.
4. Open the GitHub clone folder
   (GitHub Desktop: **Repository → Show in Explorer**).
5. Paste with **Ctrl+V**. When Windows asks, click
   **Replace the files in the destination**.
6. **Do NOT copy any `bin`, `obj`, `.vs` folders or the built `.msi`.** If
   GitHub Desktop shows them in the Changes list in the next step, untick
   their checkboxes. (The `.gitignore` shipped with the source already
   excludes them.)

### 3E. Commit the code (without VERSION.txt)

1. Go to GitHub Desktop. The left side lists **Changed files** (code, project
   files, Resources folder with `index.html`, icons, reference images, this
   guide, `LICENSE`, `README.md`, `CHANGELOG.md`).
2. Click a few files to see what changed. Make sure **no** files from folders
   named **bin**, **obj**, **.vs** and no **.msi** are in the list.
3. Make sure **Current branch** (top) says **442-vWG-1.0.0**.
4. If **VERSION.txt** is in the list, **untick its checkbox for now** — it
   goes up last, after the installer is on GitHub (Part 3G).
5. Bottom left, in **Summary** type: `DART 1.0.0: initial release`.
6. Click the blue **Commit to 442-vWG-1.0.0** button, then **Publish branch**
   (or **Push origin** on later versions).

### 3F. Create the release that holds the installer

This is what the "Download" button downloads, so it has to exist before
VERSION.txt.

1. Open `https://github.com/Snoopy-442vWG/DART`. Click **Releases** (right
   side) → **Draft a new release** (or **Create a new release**).
2. **Choose a tag**: type **v1.0.0** exactly (lowercase **v**, then **1.0.0**).
   Click **Create new tag: v1.0.0 on publish**.
3. **Target**: choose **442-vWG-1.0.0**.
4. **Release title**: `DART 1.0.0`.
5. **Description**: open `CHANGELOG.md` in Notepad, copy everything, paste it
   in. Add a line at the bottom: `License: GPLv3 — see LICENSE in the source tree.`
6. Drag **DART Installer.msi** (from Part 2F) into the box that says
   "Attach binaries by dropping them here". Wait for the upload bar to
   finish. **Do not rename the file.** (GitHub shows it as
   `DART.Installer.msi`; that is expected — spaces become dots in URLs.)
7. Leave **Set as the latest release** ticked.
8. Click **Publish release**.
9. Check the download link works: on the release page right-click
   **DART.Installer.msi**, copy the link address; it should be
   `https://github.com/Snoopy-442vWG/DART/releases/download/v1.0.0/DART.Installer.msi`.

### 3G. Upload VERSION.txt LAST

DART does not have an auto-update check yet (we can add one later like
JAFDTC's), but keeping `VERSION.txt` on the branch makes it easy to tell at a
glance what is live.

1. Make sure **Current branch** says **442-vWG-1.0.0**.
2. In Changes, tick **VERSION.txt**.
3. In **Summary** type: `Version 1.0.0`.
4. Click the blue **Commit to 442-vWG-1.0.0**, then **Push origin**.

---

## PART 4 — Message to send testers (copy and paste)

> **DART 1.0.0** — <paste release URL>
> Download `DART Installer.msi` from the release page and double-click it to
> install. A **DART** shortcut appears on your desktop and in the Start Menu.
> Requires Windows 10/11 and the Microsoft Edge WebView2 Runtime
> (pre-installed on Windows 11 and up-to-date Windows 10 — grab the standalone
> installer from <https://developer.microsoft.com/microsoft-edge/webview2/> if
> DART opens blank). Report bugs with a screenshot of what you clicked and
> what the tool showed.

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
- **Blank window after install** — the installer did not copy `Resources`.
  In Part 2B make sure you added both **Primary output** AND **Content Files**
  from the DART project.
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
- **GitHub repo does not show "GPL-3.0" badge** — the `LICENSE` file is the
  stub, not the real text. Replace it with the full GPLv3 text from
  <https://www.gnu.org/licenses/gpl-3.0.txt> and commit.
- **FAQ images don't show in the modal** — `zsled_ref.png` or `popup_ref.png`
  missing from `DART\Resources\`. Check the folder, re-paste from the
  source zip if needed, rebuild.
- **Anything else** — send me a screenshot and tell me which step number
  you're on.
