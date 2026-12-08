# DART GitHub Actions workflows

## `release.yml` — the release pipeline (DORMANT)

> **Not active.** DART ships via the manual flow in
> `BUILD_AND_PUBLISH_DART.md`. This workflow is checked in as a
> ready-to-go pipeline we can turn on later if SmartScreen friction
> becomes a real problem for the user base. The trigger is set to
> `workflow_dispatch:` only, so tag pushes do not fire it. See
> `ROADMAP.md` under "Code signing via SignPath.io" for the decision
> and the activation checklist.

When active, the workflow fires on a tag push matching `v*` (e.g.
`v1.0.2`, `v1.1.0`). On every run it:

1. Validates the tag is `vX.Y.Z` semver.
2. Checks the version in `DART/DART.csproj`, `installer/DART.iss` and
   `DART/Resources/index.html` matches the tag; aborts if not.
3. Builds `DART.exe` via `dotnet publish`.
4. Installs Inno Setup via Chocolatey and compiles
   `installer/DART.iss`.
5. Uploads the unsigned `DART Installer.exe` as a workflow artifact.
6. Submits that artifact to SignPath for EV code signing and waits for
   the signed result.
7. Verifies the returned signature validates with
   `Get-AuthenticodeSignature`.
8. Extracts the `## vX.Y.Z` section from `CHANGELOG.md` as the GitHub
   Release body.
9. Creates the GitHub Release for the tag and attaches the signed
   `DART Installer.exe`.

### Required secrets and variables

The workflow needs these configured in the repository (Settings ->
Secrets and variables -> Actions):

**Secrets** (sensitive, never echoed in logs):

- `SIGNPATH_API_TOKEN` — API token minted in the SignPath portal,
  scoped to the DART project. Generated under User -> API tokens
  after SignPath approves the OSS application.

**Variables** (non-sensitive):

- `SIGNPATH_ORGANIZATION_ID` — the SignPath organisation UUID that
  owns the DART project.
- `SIGNPATH_PROJECT_SLUG` — the project slug SignPath assigns during
  project setup (usually `dart`).
- `SIGNPATH_SIGNING_POLICY` — the signing policy slug to apply
  (usually `release-signing`).

### Prerequisites outside this file

Before the workflow can succeed end-to-end:

- SignPath has approved the DART open-source application
  (`docs/SIGNPATH_APPLICATION.md`).
- The SignPath project is configured with a GitHub Actions trust
  policy pointing at this repo (`Snoopy-442vWG/DART`) and workflow
  file (`.github/workflows/release.yml`).
- The four secrets and variables above are set.

### Local-build fallback

The workflow does not replace local builds for development. You can
still open `DART.sln` in Visual Studio, build, and run DART on your
own machine; nothing about this pipeline touches the local
`BUILD_AND_PUBLISH_DART.md` PART 1 (build) or PART 2D (installer
smoke-test) workflow. What the pipeline replaces is PART 2C (ISCC
compile) and PART 3 (manual release page) — those happen
automatically now once a tag is pushed.

### Cutting a release going forward

1. Bump the version in the three files (see `BUILD_AND_PUBLISH_DART.md`
   PART 5 steps 1-3).
2. Add a `## vX.Y.Z — YYYY-MM-DD` section to the top of `CHANGELOG.md`.
3. Commit, push the `442-vWG-1.0.0` branch.
4. `git tag -a vX.Y.Z -m "DART vX.Y.Z"` and `git push origin vX.Y.Z`.
5. Watch the workflow run on github.com/Snoopy-442vWG/DART/actions.
   On success a new Release is created with the signed installer
   attached; the in-app update checker picks it up on every v1.0.1+
   user's next launch.
