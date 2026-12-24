<a name="top"></a>
<p align="center"><a href="../README.md">简体中文</a> &nbsp;·&nbsp; <a href="README.zh-TW.md">繁體中文</a> &nbsp;·&nbsp; <strong>English</strong> &nbsp;·&nbsp; <a href="README.ru.md">Русский</a></p>

<h1 align="center"><img src="assets/banner.svg" width="100%" alt="Open AG Patcher"></h1>

<p align="center">
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows.exe"><img src="assets/windows.svg" height="36" alt="Windows x64"></a>
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.1"><img src="assets/release.svg" height="36" alt="Release 1.4.1"></a>
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/SHA256SUMS.txt"><img src="assets/sha256.svg" height="36" alt="SHA-256"></a>
  <a href="../LICENSE"><img src="assets/license.svg" height="36" alt="GPL-3.0"></a>
</p>

Open AG Patcher is an unofficial, open-source tool for **Antigravity App, IDE, CLI and the VS Code extension**. It checks local files, applies patches and restores files from backups.

> [!TIP]
> **v1.4.1 supports App 2.43.1 and CLI 1.6.3.** The interface supports four languages and selects one at startup; enter `13` in the main menu to switch for this session. App 2.42.0–2.43.1 and CLI 1.6.2/1.6.3 use the same detection rules.

[Start](#start) · [Language](#languages) · [Report](#check) · [Menu](#components) · [Detection](#design) · [Restore](#restore) · [FAQ](#faq) · [Develop](#dev) · [Credits](#credits)

<a name="start"></a>

## 🚀 Quick start

### [Download the latest stable release](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest)

Choose either package. Both include Python. On Linux, run `uname -m`. Choose ARM64 for `arm64` or `aarch64` and x64 for `x86_64`.

| System | Processor | Installer | Portable |
| --- | --- | --- | --- |
| Windows | x64 | [MSI](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows_x64.msi) | [EXE](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows.exe) |
| macOS | Apple Silicon + Intel | [PKG](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_macOS_universal2.pkg) | [tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_macOS_universal2.tar.gz) |
| Linux | x64 | [DEB](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_x64.deb) | [tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_x64.tar.gz) |
| Linux | ARM64 | [DEB](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_arm64.deb) | [tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_arm64.tar.gz) |

Open the Windows app from the Start menu after installing the MSI. The macOS PKG installs `/usr/local/bin/open-ag-patcher` and the Linux DEB installs `/usr/bin/open-ag-patcher`. Run `open-ag-patcher --version` in a terminal after installation, or extract the portable archive and run `./open-ag-patcher --version`. Linux builds require glibc 2.35 or later.

Match the filename and digest against [SHA256SUMS.txt](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/SHA256SUMS.txt) from the same release. Use `shasum -a 256 <file>` on macOS or `sha256sum <file>` on Linux. Windows and macOS installers are unsigned. Apple has not notarized the macOS packages.

### Verify the portable Windows download · v1.4.0

1. Download the [Windows x64 executable](https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.0/Open_AG_Patcher_Windows.exe) and [SHA256SUMS.txt](https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.0/SHA256SUMS.txt) from the [v1.4.0 release](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.0). Save them in the same folder.
2. Open PowerShell in that folder. This comparison should return `True`. If it returns `False`, stop and download both files from the same release again.

```powershell
$file = 'Open_AG_Patcher_Windows.exe'
$entry = Get-Content -LiteralPath .\SHA256SUMS.txt | Where-Object { ($_ -split '\s+', 2)[1] -eq $file }
(Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash -eq ($entry -split '\s+')[0]
```

3. Once the hashes match, run a read-only desktop check and inspect the target and exit code. You can leave the app running. No elevation is needed.

```powershell
.\Open_AG_Patcher_Windows.exe --check
$LASTEXITCODE
```

The release includes an unsigned **Windows x64** executable. The downloaded checksum covers the tool. The SHA-256 shown by `--check` belongs to the installed App service, a different file.

<details>
<summary><strong>Run from source · Windows, macOS and Linux</strong></summary>

You need Python 3 and `packaging`. The examples use a virtual environment without activating it. You can also extract the [v1.4.0 source archive](https://github.com/MonsterNLite/open-antigravity-patcher/archive/refs/tags/v1.4.0.zip) and run the platform-specific commands from the extracted project folder.

```bash
git clone --branch v1.4.0 --depth 1 https://github.com/MonsterNLite/open-antigravity-patcher.git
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

In the examples below, `python` means the interpreter with the dependencies installed. Use `python source/main.py --help` to see the options or `--version` to display the tool version.

</details>

<a name="languages"></a>

## 🌐 Language settings

The links at the top switch the README. The **program interface** follows the rules below. Changing the language keeps your system settings, selected paths and backups intact.

| Language | `--lang` | Example locales |
| --- | --- | --- |
| 简体中文 | `zh-CN` | `zh-CN` · `zh-SG` · `zh-Hans` |
| 繁體中文 | `zh-TW` | `zh-TW` · `zh-HK` · `zh-MO` · `zh-Hant` |
| English | `en` | `en-US` · `en-GB` |
| Русский | `ru` | `ru-RU` · `ru_RU.UTF-8` |

**Selection order** is `--lang` → `AGP_LANG` → system language → English. Use `--lang auto` to ignore the override in the environment and detect the system language again.

```powershell
.\Open_AG_Patcher_Windows.exe --lang zh-TW --check
.\Open_AG_Patcher_Windows.exe --check --lang en
```

```bash
python source/main.py --lang ru --help
python source/main.py --lang=zh-CN --check
python source/main.py --lang auto --check
```

Select **13** in the main menu. Choose `1` for automatic detection, `2` for 简体中文, `3` for 繁體中文, `4` for English or `5` for Русский. `0` cancels. The menu choice lasts until you exit.

<details>
<summary>How detection works and how to set a terminal preference</summary>

Windows uses the current user's display language. macOS checks the preferred language list. Linux checks `LC_ALL`, `LC_MESSAGES`, `LANGUAGE` and `LANG` in order. For Chinese, an explicit `Hans` or `Hant` script takes priority over the region.

Set `$env:AGP_LANG = "ru"` in PowerShell or `export AGP_LANG=en` in Bash. Programs launched from the shell inherit the setting. Use `--lang auto` or a fresh terminal to go back to automatic selection.

</details>

<a name="check"></a>

## 🔎 Read the report

`--check` inspects **only the desktop App**. To select a specific installation, pass one folder, launcher, ASAR archive or service executable. An invalid path stops the check without switching to another installation.

```powershell
.\Open_AG_Patcher_Windows.exe --check "$env:LOCALAPPDATA\Programs\antigravity\Antigravity.exe"
```

This excerpt comes from a **synthetic test installation**. The tool reads the version but cannot identify the service build, so it returns `2`. Keep the file and any backup intact.

```text
─ ANTIGRAVITY APP (READ-ONLY CHECK) ─────────────────────────
Version:        2.42.0
Patch:          Unknown patch state. Writing is disabled.
Backup:         None
Sample:         No matching verified sample
```

| Exit code | Result | Next step |
| :---: | --- | --- |
| `0` | Version meets the minimum and the patch state is known | Read the state. Already patched files need no further changes |
| `1` | Service missing, unreadable file or hash error | Check the path and read permissions |
| `2` | Old, unknown or conflicting version, unknown state or invalid arguments | Check arguments, let updates finish and check the same folder again |

`--check --help` also returns `0` without inspecting any files. **No verified sample** and **unknown patch state** are separate results. An unlisted hash can still return `0` if the version and patch state are recognized.

<a name="components"></a>

## 🧭 Components and menu

Launch the EXE or run `python source/main.py` for the interactive menu. Windows may show UAC. macOS and Linux may offer to restart with `sudo`. The menu checks GitHub for updates. Read-only checks, help and version queries skip these steps.

| Component | Local target | Patch / Restore | Backup suffix |
| --- | --- | :---: | --- |
| Antigravity IDE | `main.js` | `1` / `5` | `.bak` |
| Antigravity App 2.42.0–2.43.1 | `language_server` | `2` / `6` | `.agybak` |
| Antigravity CLI 1.6.2 / 1.6.3 | `agy` | `3` / `7` | `.agybak` |
| VS Code · Google Antigravity | `extension.js` + `~/.gemini/bin` | `4` / `8` | `.vscodebak` + `.agybak` |

Use `9` for updates, `10` for the repository, `11` for individual paths, `12` for credits, `13` for language and `0` to exit. Confirm with `y`, `yes`, `是` or `да`.

<details>
<summary><strong>Discovery rules and common installation paths</strong></summary>

These are examples. The installer determines the actual location.

```text
Windows    %LOCALAPPDATA%\Programs\antigravity\resources\bin\language_server.exe
macOS      /Applications/Antigravity.app/Contents/Resources/bin/language_server
Linux      /opt/antigravity/resources/bin/language_server
```

- **App** deduplicates paths to the same file and prefers the highest readable version. Modification time breaks ties.
- **IDE** checks for `main.js` in the working folder and supports the Windows registry, macOS app bundles and Linux installation folders. The minimum is `2.5.5` for registry or package manager versions and `1.107.0` for `package.json` versions on macOS and Linux.
- **CLI** checks `PATH`, common program folders and Windows Scoop directories. Linux and macOS also check the working folder. Among multiple `agy` files the newest modification time wins.
- **VS Code** checks `VSCODE_EXTENSIONS` and the standard, Insiders, OSS and remote extension folders. The extension script and its downloaded program (`antigravity` or `agy`) must both be present.

</details>

<a name="design"></a>

## ⚙️ How 2.42.0–2.43.1 detection works

App, IDE and CLI ship independently. The App version comes from the resource archive, while patch state comes from the local service. A typical Windows installation separates the three files below.

```text
Antigravity/
├── Antigravity.exe
└── resources/
    ├── app.asar
    └── bin/
        └── language_server.exe
```

1. **Location.** The launcher locates the nearby service. The tool looks for `app.asar` in the same installation and tries `app1.asar` if the first file is missing.
2. **Version.** The reader checks the ASAR header and file boundaries before reading the root `package.json`. It does not unpack the whole app. The App minimum is `2.15.0`.
3. **State.** The x64 build changed stack addressing in 2.42.0. ARM64 changed register allocation and instruction layout. Separate rules recognize the original and modified states of the local `hasValidAuth` check, alongside rules for earlier builds. In 2.43.0 the signatures on other targets are unchanged; on ARM64 only the stack slot moved from `0x98` to `0xa8`, and that byte is matched as a range. All six official 2.43.1 builds match the same signatures as 2.43.0 (the ARM64 stack slot remains `0xa8`). An unknown desktop target stops the write.
4. **Sample.** The built-in SHA-256 covers only the original Windows x64 service for 2.42.0. A matching hash with conflicting metadata returns `2`. This comparison does not verify a live digital signature or the whole installation.

CLI 1.6.2/1.6.3 use separate rules and combine the state of multiple matches within one `agy` file. An App report cannot establish CLI, IDE or extension compatibility.

<a name="restore"></a>

## 🛟 Backups and recovery

> [!IMPORTANT]
> Use the tool only on devices you are authorized to manage. Save your work and close the app before writing or restoring. These backups cover target files only. Back up chats, settings and projects separately.

1. **Verify the path.** For the App, start with the target and backup fields in `--check`. On Windows the copy normally sits beside the original as `language_server.exe.agybak`.
2. **Preserve older copies.** After an app update, another write may refresh the backup under the same name. Save a separate copy if you need the older build.
3. **Restore the right component.** Choose its restore entry in the menu. For App, the current file and backup must be recognizable as modified and original states of the same rule. Confirm only after checking the backup.
4. **Check again.** Run `--check` after restoring App. If the restore is refused, keep both files and use the [official installer](https://antigravity.google/download) to repair the installation.

<details>
<summary>Why can a same-size backup fail verification?</summary>

Windows and Linux also compare the location and all bytes outside the modified area. Different builds can have the same size. macOS skips this full comparison because local re-signing can affect other bytes. App recovery rejects folders and symbolic links.

</details>

**Check the other affected files.** A successful IDE write clears its compiled code cache. On macOS and Linux, the CLI can also copy itself to `~/.local/bin/agy` and overwrite an existing file there. The VS Code script and its downloaded program have separate backups. Verify both paths.

<a name="faq"></a>

## 🧰 Troubleshooting

| Symptom | What to check |
| --- | --- |
| IDE found, App missing | These are separate installations. Point to the App launcher instead of `main.js` or `agy.exe` |
| Window closes immediately | Run `--help` or `--check` from PowerShell to keep the output visible |
| Unexpected language | Check `AGP_LANG` and try `--lang auto --help`. Filenames and system errors may retain their original language |
| macOS reports `Operation not permitted` | Quit the app and inspect folder permissions. Local signing requires Xcode Command Line Tools |
| Only one VS Code file found | Check that the extension has run once and verify both paths in option `11` |
| Update check failed | Check connectivity or open [Releases](https://github.com/MonsterNLite/open-antigravity-patcher/releases). Local checks work offline |

<details>
<summary><strong>HTTP 400 / 403 / 429 / 500 and license error #3501</strong></summary>

The local report describes client files. The service controls account access, subscriptions and quotas independently. Read the response message along with the status code.

- `400` — Review the request and any prerequisites named in the error.
- `403`, `SUBSCRIPTION_REQUIRED` or `#3501` — Check the signed-in account's license and organization access.
- `429` or `RESOURCE_EXHAUSTED` — Check rate limits, quota and suggested retry time. Keep your chat history intact.
- `500` — Retry later. If it persists, note the time and a redacted error summary.

</details>

<a name="dev"></a>

## 🧪 Testing, building and contributing

**Publishing** · Push a stable `vX.Y.Z` tag to GitHub to start the [Release workflow](https://github.com/MonsterNLite/open-antigravity-patcher/actions/workflows/release.yml). It sets the application version from the tag, tests and packages on four runners, then verifies the assets before publication. To complete an existing release, select **Run workflow** on `main` and enter the original tag. Existing packages stay intact. The workflow adds missing files and refreshes the checksum list.

Run the offline suite from the repository root. It uses synthetic data in memory and temporary files without downloading or modifying an installation.

```bash
python -m unittest discover -s tests -v
```

| Source | Purpose |
| --- | --- |
| [main.py](../source/main.py) · [cli.py](../source/patcher/cli.py) | Startup, read-only checks and menus |
| [i18n.py](../source/patcher/i18n.py) · [locales](../source/patcher/locales) | System language and four translation catalogs |
| [manager](../source/patcher/manager) · [ide](../source/patcher/ide) · [agy](../source/patcher/agy) · [vscode](../source/patcher/vscode) | Component discovery, status and recovery |
| [test_manager](../tests/test_manager.py) · [test_gates](../tests/test_gates.py) · [test_i18n](../tests/test_i18n.py) | App safeguards, build detection and translation coverage |

<details>
<summary>Local builds and translation maintenance</summary>

Install build dependencies in your virtual environment, then run the [platform command](../source/build.txt) from `source`. This Windows example uses PyInstaller.

```powershell
.\.venv\Scripts\python.exe -m pip install -r source\requirements.txt
cd source
..\.venv\Scripts\python.exe -m PyInstaller --onefile --icon=icon.ico --name=Open_AG_Patcher_Windows --noupx --version-file=version.txt main.py
```

For a new message, use the same key in all four catalogs, preserve placeholders such as `{0}` and rerun the tests. The separate [online CLI tests](../test-agy/AGENTS.md) download upstream builds.

</details>

When [reporting an issue](https://github.com/MonsterNLite/open-antigravity-patcher/issues/new), include the OS, architecture, tool version, language, target and reproduction steps. For desktop issues, add redacted `--check` output and the exit code. Omit credentials, personal paths and backups.

<a name="credits"></a>

## 📜 Credits and license

[MonsterNLite](https://github.com/MonsterNLite/open-antigravity-patcher) maintains this edition under [GNU GPL v3](../LICENSE). The original project is `AvenCores/open-antigravity-patcher`. This edition builds on the Chinese localization and adds build detection, backup checks and a four-language interface.

- Original work and documentation · [Russian mirror of AvenCores](https://github.com/trustybird/AvenCores-open-antigravity-patcher)
- Chinese localization and documentation · [iosmers/open-antigravity-patcher-zh](https://github.com/iosmers/open-antigravity-patcher-zh)
- Implementation reference · [QNIX-Dev/eligibility-antigravity-patcher](https://github.com/QNIX-Dev/eligibility-antigravity-patcher) (MIT)

---

<p align="center"><a href="#top">↑ Back to top</a> &nbsp; / &nbsp; <a href="../README.md">简体中文</a> &nbsp;·&nbsp; <a href="README.zh-TW.md">繁體中文</a> &nbsp;·&nbsp; <strong>English</strong> &nbsp;·&nbsp; <a href="README.ru.md">Русский</a></p>
