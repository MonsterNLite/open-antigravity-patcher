<a name="top"></a>

<p align="center">
  <a href="../README.md">简体中文</a> &nbsp;&middot;&nbsp;
  <strong>繁體中文</strong> &nbsp;&middot;&nbsp;
  <a href="README.en.md">English</a> &nbsp;&middot;&nbsp;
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
  <strong>非官方開源本機維護工具</strong> &mdash; 檢查、修補與還原 <strong>Antigravity App / IDE / CLI / VS Code 擴充功能</strong>
</p>

<p align="center">
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows.exe"><img src="assets/windows.svg" height="36" alt="Windows x64"></a>
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.1"><img src="assets/release.svg" height="36" alt="Release 1.4.1"></a>
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/SHA256SUMS.txt"><img src="assets/sha256.svg" height="36" alt="SHA-256"></a>
  <a href="../LICENSE"><img src="assets/license.svg" height="36" alt="GPL-3.0"></a>
</p>

> [!TIP]
> **目前最新穩定版 `v1.4.1` 相容 Antigravity App `2.42.0–2.43.1` 與 CLI `1.6.2 / 1.6.3`。** 2.43.1 全部六個官方組建（Windows / Linux / macOS × x64 / ARM64）均已實測通過現有辨識規則。介面內建四語支援，啟動自動偵測，主選單輸入 `13` 可暫時切換。

<p align="center">
  <a href="#downloads">下載位址</a> &nbsp;&middot;&nbsp;
  <a href="#releases">現存版本與下載量</a> &nbsp;&middot;&nbsp;
  <a href="#verify">驗證與原始碼執行</a> &nbsp;&middot;&nbsp;
  <a href="#languages">語言設定</a> &nbsp;&middot;&nbsp;
  <a href="#check">檢查結果</a> &nbsp;&middot;&nbsp;
  <a href="#components">元件與選單</a> &nbsp;&middot;&nbsp;
  <a href="#design">相容原理</a> &nbsp;&middot;&nbsp;
  <a href="#restore">備份與還原</a> &nbsp;&middot;&nbsp;
  <a href="#faq">疑難排解</a> &nbsp;&middot;&nbsp;
  <a href="#dev">開發</a> &nbsp;&middot;&nbsp;
  <a href="#credits">授權</a>
</p>

---

<a name="downloads"></a>

## 下載位址 · 最新穩定版 `v1.4.1`

安裝包與免安裝版均已內含 Python，任選其一即可。Linux 請執行 `uname -m` 確認架構：`x86_64` 選 x64，`arm64` / `aarch64` 選 ARM64（需要 glibc 2.35 或更新版本）。

| 系統 | 處理器 | 安裝包 | 免安裝版 | 校驗檔 |
| --- | --- | --- | --- | --- |
| Windows | x64 | [Open_AG_Patcher_Windows_x64.msi](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows_x64.msi)（9.25 MiB） | [Open_AG_Patcher_Windows.exe](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows.exe)（9.31 MiB） | [SHA256SUMS.txt](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/SHA256SUMS.txt) |
| macOS | Apple Silicon + Intel | [Open_AG_Patcher_macOS_universal2.pkg](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_macOS_universal2.pkg)（15.57 MiB） | [Open_AG_Patcher_macOS_universal2.tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_macOS_universal2.tar.gz)（15.57 MiB） | 同上 |
| Linux | x64 | [Open_AG_Patcher_Linux_x64.deb](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_x64.deb)（22.42 MiB） | [Open_AG_Patcher_Linux_x64.tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_x64.tar.gz)（22.55 MiB） | 同上 |
| Linux | ARM64 | [Open_AG_Patcher_Linux_arm64.deb](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_arm64.deb)（21.50 MiB） | [Open_AG_Patcher_Linux_arm64.tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_arm64.tar.gz)（21.62 MiB） | 同上 |

- **固定入口**：[最新穩定版頁面](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest) · [全部發佈版本](https://github.com/MonsterNLite/open-antigravity-patcher/releases) · [v1.4.1 原始碼壓縮檔](https://github.com/MonsterNLite/open-antigravity-patcher/archive/refs/tags/v1.4.1.zip)
- **安裝位置**：Windows MSI 安裝後由開始功能表啟動；macOS PKG 安裝至 `/usr/local/bin/open-ag-patcher`；Linux DEB 安裝至 `/usr/bin/open-ag-patcher`。安裝後執行 `open-ag-patcher --version`；免安裝壓縮檔解壓後執行 `./open-ag-patcher --version`。
- **簽章說明**：Windows 安裝包未進行程式碼簽章；macOS 安裝包未簽章且未通過 Apple 公證，執行前請務必核對 `SHA256SUMS.txt`。

---

<a name="releases"></a>

## 現存版本與下載量統計

> [!NOTE]
> 上方與下表中的 **Shields.io 徽章即時讀取 GitHub API**，會自動更新。各檔案明細中的數字與大小採自 `2026-12-24` 的發佈快照（累計下載 **149** 次）。

| 版本 | 發佈日期 | 狀態 | 相容與主要變更 | 即時下載量 | 快照 |
| --- | :---: | :---: | --- | :---: | :---: |
| [**v1.4.1**](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.1) | 2026-12-23 | 最新穩定版 | 相容 App `2.42.0–2.43.1`（ARM64 堆疊槽範圍比對）與 CLI `1.6.2/1.6.3`；四語介面 | ![v1.4.1 downloads](https://img.shields.io/github/downloads/MonsterNLite/open-antigravity-patcher/v1.4.1/total?style=flat-square&color=0d9488&label=dl) | **120** |
| [**v1.4.0**](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.0) | 2026-12-22 | 歷史版本 | 新增簡繁中文 / 英語 / 俄語介面與系統語言偵測，首次提供全平台安裝包 | ![v1.4.0 downloads](https://img.shields.io/github/downloads/MonsterNLite/open-antigravity-patcher/v1.4.0/total?style=flat-square&color=2854ad&label=dl) | **26** |
| [**v1.3.9**](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.3.9) | 2026-12-22 | 歷史版本 | 相容 App `2.42.0` 與 CLI `1.6.2`，加入 `--check` 唯讀檢查與備份保護 | ![v1.3.9 downloads](https://img.shields.io/github/downloads/MonsterNLite/open-antigravity-patcher/v1.3.9/total?style=flat-square&color=475569&label=dl) | **3** |

<details>
<summary><strong>展開 v1.4.1 全部附件直鏈與分檔下載量（快照：120 次）</strong></summary>

| 檔名 | 大小 | 下載量（快照） | 直鏈位址 |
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
<summary><strong>展開 v1.4.0 全部附件直鏈與分檔下載量（快照：26 次）</strong></summary>

| 檔名 | 大小 | 下載量（快照） | 直鏈位址 |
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
<summary><strong>展開 v1.3.9 全部附件直鏈與分檔下載量（快照：3 次）</strong></summary>

| 檔名 | 大小 | 下載量（快照） | 直鏈位址 |
| --- | ---: | ---: | --- |
| `Open_AG_Patcher_Windows.exe` | 9.45 MiB | 2 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.3.9/Open_AG_Patcher_Windows.exe |
| `SHA256SUMS.txt` | 94 B | 1 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.3.9/SHA256SUMS.txt |

</details>

---

<a name="verify"></a>

## 驗證與快速上手

### Windows 免安裝版驗證範例 · `v1.4.1`

1. 從 [v1.4.1 發佈頁](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.1) 下載 [Open_AG_Patcher_Windows.exe](https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.1/Open_AG_Patcher_Windows.exe) 與 [SHA256SUMS.txt](https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.1/SHA256SUMS.txt)，放在同一資料夾。
2. 在該資料夾開啟 PowerShell 執行以下指令，結果應為 `True`；若為 `False`，請停止執行並重新下載同一版本的兩個檔案。

```powershell
$file = 'Open_AG_Patcher_Windows.exe'
$entry = Get-Content -LiteralPath .\SHA256SUMS.txt | Where-Object { ($_ -split '\s+', 2)[1] -eq $file }
(Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash -eq ($entry -split '\s+')[0]
```

3. macOS 請用 `shasum -a 256 檔名`，Linux 請用 `sha256sum 檔名` 對照 `SHA256SUMS.txt`。驗證通過後，先執行唯讀檢查（不需關閉 App 或申請管理員權限）：

```powershell
.\Open_AG_Patcher_Windows.exe --check
$LASTEXITCODE
```

這裡驗證的是修補工具本身；`--check` 輸出的 SHA-256 對應本機 App 的 `language_server` 服務程式，兩者用途不同。

<details>
<summary><strong>從原始碼執行（Windows / macOS / Linux）</strong></summary>

需要 Python 3 與 `packaging`。也可直接下載 [v1.4.1 原始碼壓縮檔](https://github.com/MonsterNLite/open-antigravity-patcher/archive/refs/tags/v1.4.1.zip) 解壓執行。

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

使用 `python source/main.py --help` 檢視說明，`--version` 顯示工具版本。

</details>

---

<a name="languages"></a>

## 語言設定

頁首連結用於切換 README。**程式介面**依下表自動選擇，切換介面不會修改系統設定、目標路徑或備份。

| 語言 | `--lang` | 可辨識的系統語言範例 |
| --- | --- | --- |
| 简体中文 | `zh-CN` | `zh-CN` · `zh-SG` · `zh-Hans` |
| 繁體中文 | `zh-TW` | `zh-TW` · `zh-HK` · `zh-MO` · `zh-Hant` |
| English | `en` | `en-US` · `en-GB` |
| Русский | `ru` | `ru-RU` · `ru_RU.UTF-8` |

**優先順序**：命令列 `--lang` &rarr; 環境變數 `AGP_LANG` &rarr; 系統語言 &rarr; 英語。明確傳入 `--lang auto` 會忽略環境變數並重新偵測系統語言。

```powershell
.\Open_AG_Patcher_Windows.exe --lang zh-TW --check
.\Open_AG_Patcher_Windows.exe --check --lang en
```

```bash
python source/main.py --lang ru --help
python source/main.py --lang=zh-CN --check
python source/main.py --lang auto --check
```

在主選單輸入 **`13`**，可選擇 `1` 跟隨系統、`2` 简体中文、`3` 繁體中文、`4` English 或 `5` Русский（`0` 取消，僅對本次執行有效）。

<details>
<summary>系統語言偵測規則與終端環境變數設定</summary>

Windows 讀取目前使用者的顯示語言；macOS 依偏好語言清單比對；Linux 依序檢查 `LC_ALL`、`LC_MESSAGES`、`LANGUAGE` 與 `LANG`。中文標籤同時包含書寫系統與地區時，`Hans` / `Hant` 優先。

在目前 PowerShell 視窗執行 `$env:AGP_LANG = "ru"`，或在 Bash 中執行 `export AGP_LANG=en`，之後啟動的程序會繼承該偏好。恢復自動偵測請用 `--lang auto` 或新開終端機。

</details>

---

<a name="check"></a>

## 讀懂檢查結果

`--check` 僅檢查 **App 桌面版**。若有多份安裝副本，可傳入資料夾、啟動程式、`app.asar` 或服務程式路徑；指定路徑無效時會直接停止，不會改查其他安裝。

```powershell
.\Open_AG_Patcher_Windows.exe --check "$env:LOCALAPPDATA\Programs\antigravity\Antigravity.exe"
```

以下是**合成樣本**的輸出節錄（可讀出版本，但無法辨識服務程式，因此傳回 `2`，此時應保留原檔與備份）：

```text
─ ANTIGRAVITY APP（唯讀檢查） ───────────────────────────────
版本:    2.42.0
修補:    未辨識修補狀態，暫不支援寫入
備份:    無
比對:    無相符的已驗證樣本
```

| 結束代碼 | 意義 | 處理建議 |
| :---: | --- | --- |
| `0` | 版本達標，且修補狀態可辨識 | 查看目前是已修改或未修改；已修改檔案無需重複處理 |
| `1` | 找不到服務程式、檔案無法讀取或雜湊計算失敗 | 檢查目標路徑與讀取權限 |
| `2` | 版本過舊、未知或衝突，狀態不明，或參數無效 | 核對指令，待更新完成後再檢查同一資料夾 |

`--check --help` 亦傳回 `0`（僅顯示用法）。**未命中樣本庫**與**無法辨識修補狀態**不同：只要版本與狀態通過檢查，沒有相符雜湊也可傳回 `0`。

---

<a name="components"></a>

## 元件與選單

直接執行 EXE 或 `python source/main.py` 進入互動模式。Windows 可能出現 UAC，macOS / Linux 可能詢問 `sudo` 重啟；進入主選單時會向 GitHub 檢查更新。唯讀檢查、`--help` 與 `--version` 均略過這些步驟。

| 元件 | 本機目標 | 修補 / 還原 | 備份副檔名 |
| --- | --- | :---: | --- |
| Antigravity IDE | `main.js` | `1` / `5` | `.bak` |
| Antigravity App `2.42.0–2.43.1` | `language_server` | `2` / `6` | `.agybak` |
| Antigravity CLI `1.6.2 / 1.6.3` | `agy` | `3` / `7` | `.agybak` |
| VS Code · Google Antigravity | `extension.js` + `~/.gemini/bin` | `4` / `8` | `.vscodebak` + `.agybak` |

其他選單項：`9` 檢查更新，`10` 開啟本儲存庫，`11` 更換單一元件路徑，`12` 檢視專案資訊，`13` 切換語言，`0` 結束。確認操作接受 `y`、`yes`、`是` 或 `да`。

<details>
<summary><strong>自動定位規則與常見安裝路徑</strong></summary>

```text
Windows    %LOCALAPPDATA%\Programs\antigravity\resources\bin\language_server.exe
macOS      /Applications/Antigravity.app/Contents/Resources/bin/language_server
Linux      /opt/antigravity/resources/bin/language_server
```

- **App**：合併指向同一檔案的路徑，優先選擇可讀版本號較高的安裝，版本相同時比較修改時間。
- **IDE**：於目前資料夾尋找 `main.js`，並支援 Windows 登錄檔、macOS 應用套件與 Linux 安裝目錄。登錄檔/套件管理員版本按 `2.5.5` 比較，macOS/Linux 的 `package.json` 版本按 `1.107.0` 比較。
- **CLI**：搜尋 `PATH`、常見程式目錄與 Windows Scoop 目錄（Linux / macOS 另檢查目前目錄）。存在多個 `agy` 時，請依修改時間核對自動選中的路徑。
- **VS Code**：尋找 `VSCODE_EXTENSIONS`、標準版、Insiders、OSS 與遠端擴充功能目錄。擴充功能腳本與下載程式（`antigravity` 或 `agy`）分別定位。

</details>

---

<a name="design"></a>

## `2.42.0–2.43.1` 相容性原理

App、IDE 與 CLI 獨立發佈。App 的版本來自資源包，修補狀態來自本機服務程式：

```text
Antigravity/
├── Antigravity.exe
└── resources/
    ├── app.asar
    └── bin/
        └── language_server.exe
```

1. **定位**：啟動程式僅用於尋找相鄰服務程式；工具在同一份安裝中讀取 `app.asar`（缺失時回退至 `app1.asar`）。
2. **版本**：先驗證 ASAR 目錄長度與檔案邊界，再讀取根目錄 `package.json`，不需解包整個應用程式。App 最低版本為 `2.15.0`。
3. **狀態**：`2.42.0` 的 x64 組建改變了堆疊定址方式，ARM64 組建改變了暫存器分配與指令配置；工具分別辨識 `hasValidAuth` 檢查的原始與已修改狀態，並保留舊版規則。`2.43.0` 其他架構簽名不變，ARM64 僅堆疊槽由 `0x98` 改為 `0xa8`（已改為範圍比對 `[\x40-\x7f]`）。`2.43.1` 全部六個官方組建簽名與 `2.43.0` 一致（ARM64 堆疊槽仍為 `0xa8`）。無法確定目標時停止寫入。
4. **樣本**：內建 `VERIFIED_BUILDS` SHA-256 目前僅收錄 Windows x64 `2.42.0` 原始服務程式（經 Authenticode 驗證）。雜湊相符但版本衝突時 `--check` 傳回 `2`。工具不會即時驗證數位簽章或掃描整個安裝資料夾。

CLI `1.6.2 / 1.6.3` 使用獨立辨識規則，會彙整同一 `agy` 檔案中的多項狀態。桌面版 `--check` 結果不代表 CLI、IDE 或擴充功能的相容性。

---

<a name="restore"></a>

## 備份與還原

> [!IMPORTANT]
> 請僅在有權維護的裝置上操作。寫入或還原前請儲存工作並關閉對應應用。工具備份僅包含目標檔案，對話紀錄、設定與專案檔案請另行備份。

1. **核對路徑**：先執行 `--check` 確認目標路徑與備份狀態（Windows 下通常為相鄰的 `language_server.exe.agybak`）。
2. **保留舊副本**：App 更新後再次寫入可能更新同名備份，需保留的舊副本請提前另存。
3. **按元件還原**：於選單選擇對應還原項。App 會核對目前檔案與備份是否分別符合同一規則的「已修改」與「原始」狀態。
4. **再次驗證**：還原後重跑 `--check`。若被拒絕還原，請保留兩個檔案並使用[官方安裝程式](https://antigravity.google/download)修復。

<details>
<summary>為什麼備份存在且大小相同，仍可能被拒絕還原？</summary>

Windows 與 Linux 會逐塊比對修補位置與修改範圍以外的全部位元組；更新後的程式與舊備份可能大小相同但內容不同。macOS 因本機重簽章可能更動其他區域，不執行該全量比對。桌面版還原不接受資料夾或符號連結。

</details>

**其他衍生檔案提醒**：IDE 寫入成功後會清理編譯快取；macOS / Linux 上的 CLI 可能另存一份至 `~/.local/bin/agy` 並覆蓋同名檔案；VS Code 擴充功能腳本與下載程式各有一份備份，請分別核對。

---

<a name="faq"></a>

## 常見問題

| 現象 | 建議 |
| --- | --- |
| 找到 IDE，找不到 App | 兩者獨立安裝，請傳入 App 啟動程式，避免傳入 `main.js` 或 `agy.exe` |
| 視窗一閃而過 | 在 PowerShell 執行 `--help` 或 `--check`，保留輸出與結束代碼 |
| 介面語言與預期不符 | 檢查 `AGP_LANG`，使用 `--lang auto --help` 檢視自動偵測結果 |
| macOS 出現 `Operation not permitted` | 結束應用並檢查資料夾權限；重簽章需確認已安裝 Xcode 命令列工具 |
| VS Code 只找到一個檔案 | 確認擴充功能已安裝並執行過一次，在選單 `11` 分別核對腳本與程式路徑 |
| GitHub 更新檢查失敗 | 檢查網路或直接瀏覽[發佈紀錄](https://github.com/MonsterNLite/open-antigravity-patcher/releases)；本機檢查可離線執行 |

<details>
<summary><strong>HTTP 400 / 403 / 429 / 500 與授權提示 #3501</strong></summary>

本機檢查僅反映用戶端檔案狀態，帳號權限、訂閱與配額皆由伺服器獨立判定：

- `400`：先閱讀具體錯誤，核對請求內容與服務適用條件。
- `403`、`SUBSCRIPTION_REQUIRED` 或 `#3501`：核對登入帳號的授權與組織許可。
- `429` 或 `RESOURCE_EXHAUSTED`：檢查請求頻率、配額與重試時間，無需刪除對話紀錄。
- `500`：稍後重試；持續發生時記錄時間與去識別化的錯誤摘要。

</details>

---

<a name="dev"></a>

## 測試、建置與貢獻

**自動發佈**：推送 `vX.Y.Z` 穩定版標籤後，[Release 工作流程](https://github.com/MonsterNLite/open-antigravity-patcher/actions/workflows/release.yml) 會在四個建置環境中測試、打包、寫入版本並核對附件後自動發佈。補發既有版本可在 `main` 上點選 **Run workflow** 並輸入原標籤，工作流程會保留既有套件並僅補齊缺失檔案與更新校驗清單。

```bash
python -m unittest discover -s tests -v
```

| 程式碼入口 | 職責 |
| --- | --- |
| [main.py](../source/main.py) · [cli.py](../source/patcher/cli.py) | 啟動流程、唯讀入口與互動選單 |
| [i18n.py](../source/patcher/i18n.py) · [locales](../source/patcher/locales) | 系統語言偵測與四份介面譯文 |
| [manager](../source/patcher/manager) · [ide](../source/patcher/ide) · [agy](../source/patcher/agy) · [vscode](../source/patcher/vscode) | 各元件的檔案定位、狀態判斷與還原 |
| [test_manager.py](../tests/test_manager.py) · [test_gates.py](../tests/test_gates.py) · [test_i18n.py](../tests/test_i18n.py) | 桌面版保護、特徵碼與翻譯回歸測試 |

<details>
<summary>本機打包與翻譯維護</summary>

於虛擬環境安裝相依套件，並在 `source` 目錄執行[對應平台的指令](../source/build.txt)：

```powershell
.\.venv\Scripts\python.exe -m pip install -r source\requirements.txt
cd source
..\.venv\Scripts\python.exe -m PyInstaller --onefile --icon=icon.ico --name=Open_AG_Patcher_Windows --noupx --version-file=version.txt main.py
```

新增譯文時請在四份詞典維持鍵名一致並保留 `{0}` 等預留位置。[CLI 連線測試](../test-agy/AGENTS.md) 會下載上游組建，獨立於離線測試。

</details>

**[回報問題](https://github.com/MonsterNLite/open-antigravity-patcher/issues/new)** 時請附上系統/架構、工具版本、介面語言、目標元件與重現步驟（桌面版可附去識別化後的 `--check` 輸出與結束代碼），請勿上傳帳號憑證、個人路徑或備份檔案。

---

<a name="credits"></a>

## 來源與授權

本儲存庫由 [MonsterNLite](https://github.com/MonsterNLite/open-antigravity-patcher) 維護，遵循 [GNU GPL v3](../LICENSE) 開源授權。原專案為 `AvenCores/open-antigravity-patcher`，本版在中文版本基礎上新增組建辨識、備份保護與四語介面。

- 原作與文件參考：[AvenCores 俄文鏡像](https://github.com/trustybird/AvenCores-open-antigravity-patcher)
- 中文漢化與文件參考：[iosmers/open-antigravity-patcher-zh](https://github.com/iosmers/open-antigravity-patcher-zh)
- 部分實作參考：[QNIX-Dev/eligibility-antigravity-patcher](https://github.com/QNIX-Dev/eligibility-antigravity-patcher)（MIT）

---

<p align="center">
  <a href="#top">回到頂部</a> &nbsp;/&nbsp;
  <a href="../README.md">简体中文</a> &nbsp;&middot;&nbsp;
  <strong>繁體中文</strong> &nbsp;&middot;&nbsp;
  <a href="README.en.md">English</a> &nbsp;&middot;&nbsp;
  <a href="README.ru.md">Русский</a>
</p>
