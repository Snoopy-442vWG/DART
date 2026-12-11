; DART (Delivery Analysis & Reference Tool) — Inno Setup installer script
;
; Build with Inno Setup Compiler: open this file in the Inno Setup Compiler
; app (installed from https://jrsoftware.org/isdl.php), then Build -> Compile
; (or F9). Output goes to .\output\DART Installer.exe.
;
; See BUILD_AND_PUBLISH_DART.md for the full build / publish walkthrough.

#define MyAppName         "DART"
#define MyAppVersion      "1.1.0"
#define MyAppPublisher    "442 vWG by Snoopy"
#define MyAppURL          "https://github.com/Snoopy-442vWG/DART"
#define MyAppExeName      "DART.exe"
#define MyBuildOutput     "..\DART\bin\x64\Release\net8.0-windows"
#define MyIcon            "..\DART\Resources\DART.ico"
#define MyLicenseFile     "..\LICENSE"

[Setup]
; Unique application identifier -- keep this GUID constant across versions
; so Windows recognizes 1.0.1 / 1.0.2 / etc. as the SAME application for
; upgrade and uninstall. Never change it after the first public release.
AppId={{B8F1A2E6-3D4C-4B5A-9E2F-7C3A1D5B9F8E}}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL={#MyAppURL}
AppSupportURL={#MyAppURL}
AppUpdatesURL={#MyAppURL}
VersionInfoVersion={#MyAppVersion}

; Per-user install by default (no admin required). The user can elevate to
; all-users via the install wizard if they want.
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog

DefaultDirName={autopf}\{#MyAppName}
DefaultGroupName={#MyAppName}
DisableProgramGroupPage=yes
LicenseFile={#MyLicenseFile}
OutputDir=output
OutputBaseFilename=DART Installer
SetupIconFile={#MyIcon}
; Icon shown in Windows Settings -> Apps -> Installed apps for DART.
; Points at the installed DART.exe, which carries DART.ico via its
; <ApplicationIcon> csproj setting -- Windows reads the icon from the exe.
UninstallDisplayIcon={app}\{#MyAppExeName}
UninstallDisplayName={#MyAppName}
WizardStyle=modern
Compression=lzma
SolidCompression=yes
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
; Desktop shortcut is a checkbox during install, ticked by default.
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
; Pull the whole build output (DART.exe, DART.dll, .runtimeconfig.json,
; .deps.json, the Microsoft.Web.WebView2 DLLs, WebView2Loader.dll, the
; Resources\ subfolder, and the runtimes\ subfolder). Exclude the non-x64
; native loader folders (DART.csproj is x64-only) and the .pdb debug
; symbols, which aren't needed by end users.
Source: "{#MyBuildOutput}\*"; DestDir: "{app}"; \
    Flags: ignoreversion recursesubdirs createallsubdirs; \
    Excludes: "runtimes\win-x86\*,runtimes\win-arm64\*,runtimes\arm64\*,*.pdb"

[Icons]
; Start Menu shortcut (always created). No IconFilename -- Windows pulls
; the icon from DART.exe itself, which has it embedded via
; <ApplicationIcon>Resources\DART.ico</ApplicationIcon> in DART.csproj.
; This is the whole reason we switched from VS Installer Projects, which
; created MSI "advertised" shortcuts whose icons didn't render on Win11.
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"

; Desktop shortcut (only if the user ticked the box in [Tasks]).
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
; Offer to launch DART at the end of install (ticked by default).
Filename: "{app}\{#MyAppExeName}"; \
    Description: "{cm:LaunchProgram,{#StringChange(MyAppName, '&', '&&')}}"; \
    Flags: nowait postinstall skipifsilent
