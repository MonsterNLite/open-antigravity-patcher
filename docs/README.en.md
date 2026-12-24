<a name="top"></a>

<p align="center">
  <a href="../README.md">简体中文</a> &nbsp;&middot;&nbsp;
  <a href="README.zh-TW.md">繁體中文</a> &nbsp;&middot;&nbsp;
  <strong>English</strong> &nbsp;&middot;&nbsp;
  <a href="README.ru.md">Русский</a>
</p>

<h1 align="center">
  <img src="assets/banner.svg" width="100%" alt="Open AG Patcher">
</h1>

<p align="center">
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest">
    <img src="https://img.shields.io/github/v/release/MonsterNLite/open-antigravity-patcher?style=for-the-badge&color=0b1433&label=RELEASE" alt="Latest Release">
  </a>
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases">
    <img src="https://img.shields.io/github/downloads/MonsterNLite/open-antigravity-patcher/total?style=for-the-badge&color=2854ad&label=TOTAL%20DOWNLOADS" alt="Total Downloads">
  </a>
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest">
    <img src="https://img.shields.io/github/downloads/MonsterNLite/open-antigravity-patcher/latest/total?style=for-the-badge&color=0d9488&label=LATEST%20DOWNLOADS" alt="Latest Release Downloads">
  </a>
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/stargazers">
    <img src="https://img.shields.io/github/stars/MonsterNLite/open-antigravity-patcher?style=for-the-badge&color=1e293b&label=STARS" alt="GitHub Stars">
  </a>
  <a href="../LICENSE">
    <img src="https://img.shields.io/github/license/MonsterNLite/open-antigravity-patcher?style=for-the-badge&color=0f172a&label=LICENSE" alt="GPL-3.0 License">
  </a>
</p>

<p align="center">
  <strong>Unofficial open-source local maintenance tool</strong> &mdash; Inspect, patch, and restore <strong>Antigravity App / IDE / CLI / VS Code extension</strong>
</p>

<p align="center">
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows.exe"><img src="assets/windows.svg" height="36" alt="Windows x64"></a>
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.1"><img src="assets/release.svg" height="36" alt="Release 1.4.1"></a>
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/SHA256SUMS.txt"><img src="assets/sha256.svg" height="36" alt="SHA-256"></a>
  <a href="../LICENSE"><img src="assets/license.svg" height="36" alt="GPL-3.0"></a>
</p>

> [!TIP]
> **Latest stable `v1.4.1` supports Antigravity App `2.42.0–2.43.1` and CLI `1.6.2 / 1.6.3`.** All six official 2.43.1 builds (Windows / Linux / macOS × x64 / ARM64) match the existing rules. The interface supports four languages, detected at startup; enter `13` in the main menu to switch for the current session.

<p align="center">
  <a href="#downloads">Downloads</a> &nbsp;&middot;&nbsp;
  <a href="#releases">Releases &amp; Counts</a> &nbsp;&middot;&nbsp;
  <a href="#verify">Verify &amp; Source</a> &nbsp;&middot;&nbsp;
  <a href="#languages">Languages</a> &nbsp;&middot;&nbsp;
  <a href="#check">Check Report</a> &nbsp;&middot;&nbsp;
  <a href="#components">Menu</a> &nbsp;&middot;&nbsp;
  <a href="#design">Detection</a> &nbsp;&middot;&nbsp;
  <a href="#restore">Backup &amp; Restore</a> &nbsp;&middot;&nbsp;
  <a href="#faq">FAQ</a> &nbsp;&middot;&nbsp;
  <a href="#dev">Develop</a> &nbsp;&middot;&nbsp;
  <a href="#credits">License</a>
</p>

---

<a name="downloads"></a>

## Downloads · Latest Stable `v1.4.1`

Both installers and portable builds bundle Python. On Linux, run `uname -m`: pick x64 for `x86_64`, ARM64 for `arm64` / `aarch64` (requires glibc 2.35 or newer).

| System | Architecture | Installer | Portable | Checksums |
| --- | --- | --- | --- | --- |
| Windows | x64 | [Open_AG_Patcher_Windows_x64.msi](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows_x64.msi) (9.25 MiB) | [Open_AG_Patcher_Windows.exe](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows.exe) (9.31 MiB) | [SHA256SUMS.txt](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/SHA256SUMS.txt) |
| macOS | Apple Silicon + Intel | [Open_AG_Patcher_macOS_universal2.pkg](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_macOS_universal2.pkg) (15.57 MiB) | [Open_AG_Patcher_macOS_universal2.tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_macOS_universal2.tar.gz) (15.57 MiB) | same |
| Linux | x64 | [Open_AG_Patcher_Linux_x64.deb](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_x64.deb) (22.42 MiB) | [Open_AG_Patcher_Linux_x64.tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_x64.tar.gz) (22.55 MiB) | same |
| Linux | ARM64 | [Open_AG_Patcher_Linux_arm64.deb](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_arm64.deb) (21.50 MiB) | [Open_AG_Patcher_Linux_arm64.tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_arm64.tar.gz) (21.62 MiB) | same |

- **Canonical links**: [Latest Release](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest) · [All Releases](https://github.com/MonsterNLite/open-antigravity-patcher/releases) · [v1.4.1 Source Archive](https://github.com/MonsterNLite/open-antigravity-patcher/archive/refs/tags/v1.4.1.zip)
- **Installed paths**: Windows MSI launches from the Start menu; macOS PKG installs `/usr/local/bin/open-ag-patcher`; Linux DEB installs `/usr/bin/open-ag-patcher`. Run `open-ag-patcher --version` after install, or `./open-ag-patcher --version` after extracting a portable archive.
- **Signing**: Windows installers are unsigned; macOS packages are unsigned and not notarized by Apple. Always verify against `SHA256SUMS.txt`.

---

<a name="releases"></a>

## Existing Releases & Download Stats

> [!NOTE]
> **Shields.io badges update live** from the GitHub API. Per-file download counts and file sizes in the expandable tables below are a snapshot from `2026-12-24` (**149** total downloads).

| Release | Date | Status | Highlights | Live Downloads | Snapshot |
| --- | :---: | :---: | --- | :---: | :---: |
| [**v1.4.1**](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.1) | 2026-12-23 | Latest | App `2.42.0–2.43.1` (ARM64 stack-slot range match) & CLI `1.6.2/1.6.3`; 4-language UI | ![v1.4.1 downloads](https://img.shields.io/github/downloads/MonsterNLite/open-antigravity-patcher/v1.4.1/total?style=flat-square&color=0d9488&label=dl) | **120** |
| [**v1.4.0**](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.0) | 2026-12-22 | Previous | Added zh-CN / zh-TW / en / ru UI & OS detection; first multi-platform installers | ![v1.4.0 downloads](https://img.shields.io/github/downloads/MonsterNLite/open-antigravity-patcher/v1.4.0/total?style=flat-square&color=2854ad&label=dl) | **26** |
| [**v1.3.9**](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.3.9) | 2026-12-22 | Previous | App `2.42.0` & CLI `1.6.2` rules; added read-only `--check` and backup safety checks | ![v1.3.9 downloads](https://img.shields.io/github/downloads/MonsterNLite/open-antigravity-patcher/v1.3.9/total?style=flat-square&color=475569&label=dl) | **3** |

<details>
<summary><strong>Expand all v1.4.1 asset URLs & per-file counts (snapshot: 120 downloads)</strong></summary>

| File | Size | Downloads (snapshot) | Direct URL |
| --- | ---: | ---: | --- |
| `Open_AG_Patcher_Windows.exe` | 9.31 MiB | 63 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.1/Open_AG_Patcher_Windows.exe |
| `Open_AG_Patcher_Windows_x64.msi` | 9.25 MiB | 9 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.1/Open_AG_Patcher_Windows_x64.msi |
| `Open_AG_Patcher_macOS_universal2.pkg` | 15.57 MiB | 5 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.1/Open_AG_Patcher_macOS_universal2.pkg |
| `Open_AG_Patcher_macOS_universal2.tar.gz` | 15.57 MiB | 3 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.1/Open_AG_Patcher_macOS_universal2.tar.gz |
| `Open_AG_Patcher_Linux_x64.deb` | 22.42 MiB | 2 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.1/Open_AG_Patcher_Linux_x64.deb |
| `Open_AG_Patcher_Linux_x64.tar.gz` | 22.55 MiB | 2 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.1/Open_AG_Patcher_Linux_x64.tar.gz |
| `Open_AG_Patcher_Linux_arm64.deb` | 21.50 MiB | 1 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.1/Open_AG_Patcher_Linux_arm64.deb |
| `Open_AG_Patcher_Linux_arm64.tar.gz` | 21.62 MiB | 1 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.1/Open_AG_Patcher_Linux_arm64.tar.gz |
| `SHA256SUMS.txt` | 795 B | 34 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.1/SHA256SUMS.txt |

</details>

<details>
<summary><strong>Expand all v1.4.0 asset URLs & per-file counts (snapshot: 26 downloads)</strong></summary>

| File | Size | Downloads (snapshot) | Direct URL |
| --- | ---: | ---: | --- |
| `Open_AG_Patcher_Windows.exe` | 9.50 MiB | 7 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.0/Open_AG_Patcher_Windows.exe |
| `Open_AG_Patcher_Windows_x64.msi` | 9.25 MiB | 3 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.0/Open_AG_Patcher_Windows_x64.msi |
| `Open_AG_Patcher_macOS_universal2.pkg` | 15.58 MiB | 2 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.0/Open_AG_Patcher_macOS_universal2.pkg |
| `Open_AG_Patcher_macOS_universal2.tar.gz` | 15.57 MiB | 1 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.0/Open_AG_Patcher_macOS_universal2.tar.gz |
| `Open_AG_Patcher_Linux_x64.deb` | 22.42 MiB | 5 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.0/Open_AG_Patcher_Linux_x64.deb |
| `Open_AG_Patcher_Linux_x64.tar.gz` | 22.55 MiB | 2 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.0/Open_AG_Patcher_Linux_x64.tar.gz |
| `Open_AG_Patcher_Linux_arm64.deb` | 21.50 MiB | 2 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.0/Open_AG_Patcher_Linux_arm64.deb |
| `Open_AG_Patcher_Linux_arm64.tar.gz` | 21.62 MiB | 1 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.0/Open_AG_Patcher_Linux_arm64.tar.gz |
| `SHA256SUMS.txt` | 795 B | 3 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.0/SHA256SUMS.txt |

</details>

<details>
<summary><strong>Expand all v1.3.9 asset URLs & per-file counts (snapshot: 3 downloads)</strong></summary>

| File | Size | Downloads (snapshot) | Direct URL |
| --- | ---: | ---: | --- |
| `Open_AG_Patcher_Windows.exe` | 9.45 MiB | 2 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.3.9/Open_AG_Patcher_Windows.exe |
| `SHA256SUMS.txt` | 94 B | 1 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.3.9/SHA256SUMS.txt |

</details>

---

<a name="verify"></a>

## Verification & Quick Start

### Verify portable Windows download · `v1.4.1`

1. Download [Open_AG_Patcher_Windows.exe](https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.1/Open_AG_Patcher_Windows.exe) and [SHA256SUMS.txt](https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.1/SHA256SUMS.txt) from [v1.4.1](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.1) into the same folder.
2. Run PowerShell in that folder. Output should be `True`; if `False`, stop and re-download both files from the same release.

```powershell
$file = 'Open_AG_Patcher_Windows.exe'
$entry = Get-Content -LiteralPath .\SHA256SUMS.txt | Where-Object { ($_ -split '\s+', 2)[1] -eq $file }
(Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash -eq ($entry -split '\s+')[0]
```

3. Use `shasum -a 256 <file>` on macOS or `sha256sum <file>` on Linux. After verifying, run a read-only check (no need to close the App or elevate):

```powershell
.\Open_AG_Patcher_Windows.exe --check
$LASTEXITCODE
```

This verifies the patcher executable itself. The SHA-256 printed by `--check` belongs to your local `language_server` service binary.

<details>
<summary><strong>Run from source (Windows / macOS / Linux)</strong></summary>

Requires Python 3 and `packaging`. You can also extract the [v1.4.1 source archive](https://github.com/MonsterNLite/open-antigravity-patcher/archive/refs/tags/v1.4.1.zip).

```bash
git clone --branch v1.4.1 --depth 1 https://github.com/MonsterNLite/open-antigravity-patcher.git
cd open-antigravity-patcher
```

**Windows · PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install packaging
.\.venv\Scripts\python.exe source/main.py --check
```

**macOS · Linux**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install packaging
.venv/bin/python source/main.py --check
echo $?
```

Use `python source/main.py --help` for usage and `--version` to print the patcher version.

</details>

---

<a name="languages"></a>

## Language Settings

Links at the top switch the README. The **program interface** chooses a language automatically using the table below without altering system settings, target paths, or backups.

| Language | `--lang` | Recognized OS tags |
| --- | --- | --- |
| 简体中文 | `zh-CN` | `zh-CN` · `zh-SG` · `zh-Hans` |
| 繁體中文 | `zh-TW` | `zh-TW` · `zh-HK` · `zh-MO` · `zh-Hant` |
| English | `en` | `en-US` · `en-GB` |
| Русский | `ru` | `ru-RU` · `ru_RU.UTF-8` |

**Precedence**: CLI `--lang` &rarr; env `AGP_LANG` &rarr; OS language &rarr; English. Explicit `--lang auto` ignores `AGP_LANG` and re-detects the system language.

```powershell
.\Open_AG_Patcher_Windows.exe --lang zh-TW --check
.\Open_AG_Patcher_Windows.exe --check --lang en
```

```bash
python source/main.py --lang ru --help
python source/main.py --lang=zh-CN --check
python source/main.py --lang auto --check
```

In the main menu, enter **`13`**, then `1` system default, `2` 简体中文, `3` 繁體中文, `4` English, or `5` Русский (`0` cancels; session-only).

<details>
<summary>OS detection order &amp; terminal environment variables</summary>

Windows reads the current user's display language; macOS checks the preferred languages list; Linux inspects `LC_ALL`, `LC_MESSAGES`, `LANGUAGE`, and `LANG` in order. When a Chinese tag includes both script and region, `Hans` / `Hant` wins.

Set `$env:AGP_LANG = "ru"` in PowerShell or `export AGP_LANG=en` in Bash for child processes. Use `--lang auto` or a new terminal to restore automatic selection.

</details>

---

<a name="check"></a>

## Reading the Check Report

`--check` inspects only the **desktop App**. Pass a directory, launcher, `app.asar`, or service binary to select one copy; an invalid explicit path stops instead of falling back to another install.

```powershell
.\Open_AG_Patcher_Windows.exe --check "$env:LOCALAPPDATA\Programs\antigravity\Antigravity.exe"
```

Synthetic excerpt (version is readable, but the service binary is unrecognized, so exit code is `2` — keep originals and backups untouched):

```text
─ ANTIGRAVITY APP (read-only check) ────────────────────────────
Version:        2.42.0
Patch:          Unknown patch state, writes disabled
Backup:         None
Match:          No matching verified sample
```

| Exit code | Meaning | Next step |
| :---: | --- | --- |
| `0` | Version meets minimum and patch state is recognized | Inspect whether patched or original; skip already patched files |
| `1` | Service missing, unreadable, or hashing failed | Check target path and read permissions |
| `2` | Version too old/unknown/conflicting, state unknown, or invalid args | Verify command, wait for updates to finish, and re-check |

`--check --help` also returns `0` (prints usage only). **No verified sample match** is distinct from **unknown patch state**: valid version + recognized state still exits `0`.

---

<a name="components"></a>

## Components & Menu

Launch the executable or run `python source/main.py` for interactive mode. Windows may prompt UAC, macOS/Linux may offer `sudo`, and the main menu checks GitHub for updates. Read-only check, `--help`, and `--version` skip all of these.

| Component | Target | Patch / Restore | Backup suffix |
| --- | --- | :---: | --- |
| Antigravity IDE | `main.js` | `1` / `5` | `.bak` |
| Antigravity App `2.42.0–2.43.1` | `language_server` | `2` / `6` | `.agybak` |
| Antigravity CLI `1.6.2 / 1.6.3` | `agy` | `3` / `7` | `.agybak` |
| VS Code · Google Antigravity | `extension.js` + `~/.gemini/bin` | `4` / `8` | `.vscodebak` + `.agybak` |

Other options: `9` check updates, `10` open repo, `11` override component path, `12` project info, `13` switch language, `0` exit. Confirmations accept `y`, `yes`, `是`, or `да`.

<details>
<summary><strong>Auto-discovery rules &amp; common paths</strong></summary>

```text
Windows    %LOCALAPPDATA%\Programs\antigravity\resources\bin\language_server.exe
macOS      /Applications/Antigravity.app/Contents/Resources/bin/language_server
Linux      /opt/antigravity/resources/bin/language_server
```

- **App**: deduplicates paths pointing to the same file, preferring the highest readable version and breaking ties by mtime.
- **IDE**: checks cwd for `main.js`, plus Windows registry, macOS `.app` bundles, and Linux install roots. Registry/package versions compare against `2.5.5`; macOS/Linux `package.json` compares against `1.107.0`.
- **CLI**: searches `PATH`, common binary folders, and Scoop on Windows (plus cwd on Linux/macOS). Verify mtime when multiple `agy` copies exist.
- **VS Code**: checks `VSCODE_EXTENSIONS`, stable, Insiders, OSS, and remote extension folders. Extension JS and its downloaded binary (`antigravity` or `agy`) are resolved separately.

</details>

---

<a name="design"></a>

## How `2.42.0–2.43.1` Detection Works

App, IDE, and CLI ship independently. The App version comes from ASAR metadata, while patch state comes from the service binary:

```text
Antigravity/
├── Antigravity.exe
└── resources/
    ├── app.asar
    └── bin/
        └── language_server.exe
```

1. **Locate**: the launcher only resolves its sibling service binary; metadata is read from `app.asar` (falling back to `app1.asar`).
2. **Version**: validates ASAR header lengths and bounds before reading root `package.json`, without unpacking. Minimum App version is `2.15.0`.
3. **State**: `2.42.0` changed x64 stack addressing and ARM64 register/instruction layout. Separate rules match original and patched `hasValidAuth` states while preserving legacy rules. `2.43.0` kept other signatures unchanged and moved the ARM64 stack slot from `0x98` to `0xa8` (now wildcarded as `[\x40-\x7f]`). All six official `2.43.1` builds match the same signatures as `2.43.0` (ARM64 stack slot remains `0xa8`). Unknown targets stop writes.
4. **Sample**: built-in `VERIFIED_BUILDS` SHA-256 currently covers only the Authenticode-verified Windows x64 `2.42.0` service binary. Hash match with version mismatch returns `2`. No live signature check or full-tree scan is performed.

CLI `1.6.2 / 1.6.3` uses its own multi-match rules inside `agy`. An App `--check` report does not establish CLI, IDE, or extension compatibility.

---

<a name="restore"></a>

## Backup & Restore

> [!IMPORTANT]
> Operate only on machines you are authorized to maintain. Save work and close the target app before writing or restoring. Backups cover only the patched binary/script — back up chats, settings, and projects separately.

1. **Verify paths**: run `--check` to inspect the target and backup (usually `language_server.exe.agybak` on Windows).
2. **Save older copies**: writing again after an App update may refresh the same backup name; copy aside anything you want to keep.
3. **Restore per component**: pick the matching restore entry in the menu. App restore verifies that current and backup match the patched and original states of the same gate.
4. **Re-check**: run `--check` afterwards. If restore is refused, keep both files and repair using the [official installer](https://antigravity.google/download).

<details>
<summary>Why can restore be refused even when sizes match?</summary>

On Windows and Linux, every byte outside the patched range is compared in chunks; an updated build can match in size yet differ in content. macOS skips this full comparison because local re-signing alters other regions. Desktop restore rejects directories and symlinks.

</details>

**Additional side effects**: IDE patching clears compile caches; macOS/Linux CLI patching may copy a binary to `~/.local/bin/agy`; VS Code keeps separate backups for `extension.js` and its downloaded binary.

---

<a name="faq"></a>

## FAQ

| Symptom | Suggestion |
| --- | --- |
| IDE found, App missing | They install separately; pass the App launcher, not `main.js` or `agy.exe` |
| Window closes immediately | Run `--help` or `--check` in PowerShell to keep output and exit code |
| Wrong UI language | Check `AGP_LANG` and run `--lang auto --help` |
| macOS `Operation not permitted` | Quit the app, check permissions, and verify Xcode Command Line Tools for re-signing |
| VS Code finds only one target | Ensure the extension ran once, then verify both paths in menu `11` |
| GitHub update check fails | Check network or browse [releases](https://github.com/MonsterNLite/open-antigravity-patcher/releases); `--check` works offline |

<details>
<summary><strong>HTTP 400 / 403 / 429 / 500 &amp; license prompt #3501</strong></summary>

Local checks only describe client files. Account access, subscriptions, and quotas are enforced server-side:

- `400`: read the error body and check request parameters/eligibility.
- `403`, `SUBSCRIPTION_REQUIRED`, or `#3501`: verify account license and org authorization.
- `429` or `RESOURCE_EXHAUSTED`: check rate limits, quota, and retry delay — no need to delete chat history.
- `500`: retry later; record timestamp and redacted error summary if persistent.

</details>

---

<a name="dev"></a>

## Testing, Building & Contributing

**Automated releases**: pushing a `vX.Y.Z` tag triggers the [Release workflow](https://github.com/MonsterNLite/open-antigravity-patcher/actions/workflows/release.yml) across four build runners to test, package, stamp versions, verify assets, and publish. To backfill missing files for an existing tag, run the workflow on `main` with that tag.

```bash
python -m unittest discover -s tests -v
```

| Entry point | Responsibility |
| --- | --- |
| [main.py](../source/main.py) · [cli.py](../source/patcher/cli.py) | Startup flow, read-only entry points, and interactive menu |
| [i18n.py](../source/patcher/i18n.py) · [locales](../source/patcher/locales) | OS language detection and four translation catalogs |
| [manager](../source/patcher/manager) · [ide](../source/patcher/ide) · [agy](../source/patcher/agy) · [vscode](../source/patcher/vscode) | Discovery, state detection, patching, and restore |
| [test_manager.py](../tests/test_manager.py) · [test_gates.py](../tests/test_gates.py) · [test_i18n.py](../tests/test_i18n.py) | Desktop safety, signature, and translation regression tests |

<details>
<summary>Local packaging &amp; translation maintenance</summary>

Install build deps inside a virtualenv and run the [platform command](../source/build.txt) from `source`:

```powershell
.\.venv\Scripts\python.exe -m pip install -r source\requirements.txt
cd source
..\.venv\Scripts\python.exe -m PyInstaller --onefile --icon=icon.ico --name=Open_AG_Patcher_Windows --noupx --version-file=version.txt main.py
```

Keep keys and placeholders (`{0}`, etc.) synchronized across all four locale files. [Online CLI tests](../test-agy/AGENTS.md) download upstream releases separately from offline tests.

</details>

When **[opening an issue](https://github.com/MonsterNLite/open-antigravity-patcher/issues/new)**, include OS/arch, patcher version, UI language, component, and repro steps (attach redacted `--check` output and exit code for desktop issues). Never upload credentials, personal paths, or backups.

---

<a name="credits"></a>

## Credits & License

Maintained by [MonsterNLite](https://github.com/MonsterNLite/open-antigravity-patcher) under [GNU GPL v3](../LICENSE). Forked from `AvenCores/open-antigravity-patcher` with build verification, backup safety guards, and four UI languages.

- Original & docs reference: [AvenCores Russian mirror](https://github.com/trustybird/AvenCores-open-antigravity-patcher)
- Chinese localization reference: [iosmers/open-antigravity-patcher-zh](https://github.com/iosmers/open-antigravity-patcher-zh)
- Implementation reference: [QNIX-Dev/eligibility-antigravity-patcher](https://github.com/QNIX-Dev/eligibility-antigravity-patcher) (MIT)

---

<p align="center">
  <a href="#top">Back to top</a> &nbsp;/&nbsp;
  <a href="../README.md">简体中文</a> &nbsp;&middot;&nbsp;
  <a href="README.zh-TW.md">繁體中文</a> &nbsp;&middot;&nbsp;
  <strong>English</strong> &nbsp;&middot;&nbsp;
  <a href="README.ru.md">Русский</a>
</p>
