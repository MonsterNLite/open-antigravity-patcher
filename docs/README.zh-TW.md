<a name="top"></a>
<p align="center"><a href="../README.md">简体中文</a> &nbsp;·&nbsp; <strong>繁體中文</strong> &nbsp;·&nbsp; <a href="README.en.md">English</a> &nbsp;·&nbsp; <a href="README.ru.md">Русский</a></p>

<h1 align="center"><img src="assets/banner.svg" width="100%" alt="Open AG Patcher"></h1>

<p align="center">
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows.exe"><img src="assets/windows.svg" height="36" alt="Windows x64"></a>
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.1"><img src="assets/release.svg" height="36" alt="Release 1.4.1"></a>
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/SHA256SUMS.txt"><img src="assets/sha256.svg" height="36" alt="SHA-256"></a>
  <a href="../LICENSE"><img src="assets/license.svg" height="36" alt="GPL-3.0"></a>
</p>

Open AG Patcher 是面向 **Antigravity App、IDE、CLI 和 VS Code 擴充功能** 的非官方開放原始碼工具。它能檢查本機檔案、套用修補程式，並從相應的備份還原。

> [!TIP]
> **v1.4.1 相容 App 2.43.1 與 CLI 1.6.3。** 介面支援四種語言，啟動時自動選擇；要暫時切換，請在主選單輸入 `13`。App 2.42.0–2.43.1 與 CLI 1.6.2/1.6.3 沿用相同辨識規則。

[快速開始](#start) · [選擇語言](#languages) · [檢查結果](#check) · [選單](#components) · [相容性原理](#design) · [備份](#restore) · [疑難排解](#faq) · [開發](#dev) · [署名](#credits)

<a name="start"></a>

## 🚀 快速開始

### [下載最新穩定版](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest)

安裝程式和可攜版擇一即可，兩者都內含 Python。在 Linux 上執行 `uname -m` 查看處理器，`arm64` 或 `aarch64` 選 ARM64，`x86_64` 選 x64。

| 系統 | 處理器 | 安裝程式 | 可攜版 |
| --- | --- | --- | --- |
| Windows | x64 | [MSI](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows_x64.msi) | [EXE](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows.exe) |
| macOS | Apple Silicon + Intel | [PKG](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_macOS_universal2.pkg) | [tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_macOS_universal2.tar.gz) |
| Linux | x64 | [DEB](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_x64.deb) | [tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_x64.tar.gz) |
| Linux | ARM64 | [DEB](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_arm64.deb) | [tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_arm64.tar.gz) |

在 Windows 安裝 MSI 後從開始功能表啟動。macOS 的 PKG 會安裝 `/usr/local/bin/open-ag-patcher`，Linux 的 DEB 會安裝 `/usr/bin/open-ag-patcher`。安裝後在終端機執行 `open-ag-patcher --version`。若選擇壓縮檔，解壓縮後執行 `./open-ag-patcher --version`。Linux 版本需要 glibc 2.35 或更新版本。

請用同一版本的 [SHA256SUMS.txt](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/SHA256SUMS.txt) 核對檔名與雜湊值。macOS 使用 `shasum -a 256 檔名`，Linux 使用 `sha256sum 檔名`。Windows 安裝程式未簽章，macOS 安裝程式未簽章且未經 Apple 公證。

### Windows 可攜版驗證範例 · v1.4.0

1. 從 [v1.4.0 發佈頁](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.0) 下載 [Windows x64 程式](https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.0/Open_AG_Patcher_Windows.exe) 和 [SHA256SUMS.txt](https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.0/SHA256SUMS.txt)，放進同一個資料夾。
2. 在該資料夾中開啟 PowerShell。下面的指令會比較雜湊值，結果應為 `True`。若顯示 `False`，請停止執行並重新下載同一版本的兩個檔案。

```powershell
$file = 'Open_AG_Patcher_Windows.exe'
$entry = Get-Content -LiteralPath .\SHA256SUMS.txt | Where-Object { ($_ -split '\s+', 2)[1] -eq $file }
(Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash -eq ($entry -split '\s+')[0]
```

3. 驗證通過後，先執行桌面版唯讀檢查，檢視目標與結束代碼。不必關閉 App 或申請系統管理員權限。

```powershell
.\Open_AG_Patcher_Windows.exe --check
$LASTEXITCODE
```

本次提供的 EXE 是 **Windows x64** 版本，未進行程式碼簽章。這裡驗證的是修補工具本身。`--check` 輸出的 SHA-256 則對應本機 App 的服務程式，兩個值用途不同。

<details>
<summary><strong>從原始碼執行 · Windows、macOS、Linux</strong></summary>

需要 Python 3 和 `packaging`。以下範例使用虛擬環境，不需要啟用指令碼。也可以下載 [v1.4.0 原始碼壓縮檔](https://github.com/MonsterNLite/open-antigravity-patcher/archive/refs/tags/v1.4.0.zip)，解壓後直接從專案根目錄執行對應系統的指令。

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

後文的 `python` 指已安裝相依套件的 Python 直譯器。可以用 `python source/main.py --help` 檢視說明，或用 `--version` 顯示修補工具的版本。

</details>

<a name="languages"></a>

## 🌐 語言設定

頁首連結用於切換 README。**程式介面**會按下表選擇語言。切換介面不會修改系統設定、目標路徑或備份。

| 語言 | `--lang` | 可辨識的系統語言範例 |
| --- | --- | --- |
| 简体中文 | `zh-CN` | `zh-CN` · `zh-SG` · `zh-Hans` |
| 繁體中文 | `zh-TW` | `zh-TW` · `zh-HK` · `zh-MO` · `zh-Hant` |
| English | `en` | `en-US` · `en-GB` |
| Русский | `ru` | `ru-RU` · `ru_RU.UTF-8` |

**優先順序**為指令列 `--lang` → 環境變數 `AGP_LANG` → 系統語言 → 英語。手動指定 `--lang auto` 會忽略環境變數，重新偵測系統語言。

```powershell
.\Open_AG_Patcher_Windows.exe --lang zh-TW --check
.\Open_AG_Patcher_Windows.exe --check --lang en
```

```bash
python source/main.py --lang ru --help
python source/main.py --lang=zh-CN --check
python source/main.py --lang auto --check
```

在主選單選擇 **13**，然後輸入 `1` 使用系統語言、`2` 简体中文、`3` 繁體中文、`4` English 或 `5` Русский。`0` 取消。選單選擇只對本次執行有效。

<details>
<summary>如何偵測系統語言和設定終端機偏好</summary>

Windows 讀取目前使用者的顯示語言，macOS 按偏好語言清單尋找支援的選項，Linux 依次檢視 `LC_ALL`、`LC_MESSAGES`、`LANGUAGE` 和 `LANG`。中文標籤同時包含書寫系統和地區時，`Hans` 或 `Hant` 優先。

在目前 PowerShell 視窗執行 `$env:AGP_LANG = "ru"`，或在 Bash 中使用 `export AGP_LANG=en`。之後啟動的程序會繼承該偏好。若想恢復自動選擇，使用 `--lang auto` 或新開終端機。

</details>

<a name="check"></a>

## 🔎 解讀檢查結果

`--check` 只檢查 **App 桌面版**。如果有多個安裝副本，可以傳入一個目錄、啟動器、ASAR 檔案或服務程式。路徑無效時檢查會停止，不會改查其他安裝。

```powershell
.\Open_AG_Patcher_Windows.exe --check "$env:LOCALAPPDATA\Programs\antigravity\Antigravity.exe"
```

下面是一份**模擬安裝環境**的檢查結果摘錄。工具能讀出版本，但無法辨識服務程式，因此傳回 `2`。這時應保留原始檔案和備份。

```text
─ ANTIGRAVITY APP（唯讀檢查） ───────────────────────────────
版本:     2.42.0
修補狀態: 無法辨識修補狀態，已停用寫入
備份:     無
比對:     沒有相符的已驗證樣本
```

| 結束代碼 | 檢查結果 | 接下來怎麼做 |
| :---: | --- | --- |
| `0` | 版本達到最低要求，且修補程式狀態可辨識 | 檢視狀態是已修改還是未修改。已修改的檔案不必重複處理 |
| `1` | 找不到服務程式、檔案不可讀或摘要計算失敗 | 檢查路徑和讀取權限 |
| `2` | 版本過低、未知或衝突，狀態不明，或參數無效 | 核對指令，等更新完成，再檢查同一目錄 |

`--check --help` 也會傳回 `0`，此時只顯示用法。**未比對到樣本**與**無法辨識修補程式狀態**是兩種不同的結果。只要版本和狀態通過檢查，沒有相符的雜湊值也可以傳回 `0`。

<a name="components"></a>

## 🧭 元件與選單

直接啟動 EXE 或執行 `python source/main.py` 進入互動模式。Windows 可能彈出 UAC 提示，macOS 和 Linux 可能詢問是否用 `sudo` 重新啟動。進入主選單時，工具會向 GitHub 查詢新版本。唯讀檢查、說明和版本查詢均跳過這些步驟。

| 元件 | 本機目標 | 修補 / 還原 | 備份副檔名 |
| --- | --- | :---: | --- |
| Antigravity IDE | `main.js` | `1` / `5` | `.bak` |
| Antigravity App 2.42.0–2.43.1 | `language_server` | `2` / `6` | `.agybak` |
| Antigravity CLI 1.6.2 / 1.6.3 | `agy` | `3` / `7` | `.agybak` |
| VS Code · Google Antigravity | `extension.js` + `~/.gemini/bin` | `4` / `8` | `.vscodebak` + `.agybak` |

選單 `9` 檢查更新，`10` 開啟本儲存庫，`11` 更換單一元件路徑，`12` 檢視專案資訊，`13` 切換語言，`0` 結束。確認操作可輸入 `y`、`yes`、`是` 或 `да`。

<details>
<summary><strong>自動定位規則與常見安裝路徑</strong></summary>

以下為路徑範例，實際位置取決於安裝方式。

```text
Windows    %LOCALAPPDATA%\Programs\antigravity\resources\bin\language_server.exe
macOS      /Applications/Antigravity.app/Contents/Resources/bin/language_server
Linux      /opt/antigravity/resources/bin/language_server
```

- **App** 會合併指向同一檔案的路徑，優先選可讀版本號碼較高的安裝，版本相同時比較修改時間。
- **IDE** 在目前目錄尋找 `main.js`，並支援 Windows 登錄檔、macOS 應用程式套件和 Linux 安裝資料夾。登錄檔或套件管理程式版本按 `2.5.5` 比較，macOS 和 Linux 的 `package.json` 版本按 `1.107.0` 比較。
- **CLI** 搜尋 `PATH`、常見程式目錄和 Windows Scoop 目錄。Linux 與 macOS 還會檢查目前目錄。若有多個 `agy`，請按修改時間核對自動選擇的路徑。
- **VS Code** 會尋找 `VSCODE_EXTENSIONS`、標準版、Insiders、OSS 和遠端擴充功能目錄。擴充功能指令碼與它下載的程式要分別定位，後者可能叫 `antigravity` 或 `agy`。

</details>

<a name="design"></a>

## ⚙️ 2.42.0–2.43.1 相容性原理

App、IDE 和 CLI 各自發佈。App 的版本來自資源包，修補程式狀態來自本機服務程式。以 Windows 安裝為例，三個檔案承擔不同的職責。

```text
Antigravity/
├── Antigravity.exe
└── resources/
    ├── app.asar
    └── bin/
        └── language_server.exe
```

1. **定位。** 啟動器只用於尋找相鄰的服務程式。工具在同一份安裝中讀取 `app.asar`，缺失時再尋找 `app1.asar`。
2. **版本。** 工具先驗證 ASAR 目錄長度和檔案邊界，再讀取根目錄的 `package.json`。不必解包整個應用程式。App 的最低版本為 `2.15.0`。
3. **狀態。** 2.42.0 的 x64 組建改變了堆疊定址方式，ARM64 組建改變了暫存器分配與指令配置。工具分別辨識本機 `hasValidAuth` 判斷的原始和已修改狀態，並保留舊版規則。2.43.0 其他架構簽名不變；ARM64 僅堆疊槽由 `0x98` 改為 `0xa8`，該位元組已改為範圍比對。2.43.1 全部六個官方組建簽名與 2.43.0 一致（ARM64 堆疊槽仍為 `0xa8`）。無法確定目標時，桌面版會停止寫入。
4. **樣本。** 目前只有 Windows x64 的 2.42.0 原始服務程式有內建 SHA-256 記錄。如果雜湊值相符但版本衝突，`--check` 傳回 `2`。工具不會即時驗證數位簽章或檢查整個安裝資料夾。

CLI 1.6.2/1.6.3 使用獨立的辨識規則。它會彙整同一 `agy` 檔案中辨識出的多項狀態。桌面版的 `--check` 結果不能用來判斷 CLI、IDE 或擴充功能是否相容。

<a name="restore"></a>

## 🛟 備份與還原

> [!IMPORTANT]
> 只在有權維護的裝置上操作。寫入或還原前，儲存工作並關閉對應的應用程式。這裡的備份只包含目標檔案，聊天記錄、設定和專案檔案需要另行備份。

1. **核對路徑。** 以桌面版為例，先看 `--check` 的目標路徑和備份狀態。Windows 下的備份通常與原始檔案相鄰，名為 `language_server.exe.agybak`。
2. **保留需要的舊版本。** App 更新後，再次寫入可能更新同名備份。請提前將要保留的舊副本另存一份。
3. **按元件還原。** 在選單中選擇對應的還原項。App 會核對目前檔案和備份能否分別辨識為同一規則下的已修改與原始狀態。確認備份可用後再繼續。
4. **再次檢查。** 還原桌面版後重新執行 `--check`。若拒絕還原，請保留兩個檔案，並使用[官方安裝程式](https://antigravity.google/download)修復安裝。

<details>
<summary>為什麼備份存在且大小相同，仍無法還原？</summary>

Windows 和 Linux 還會比較修改位置以及修改範圍外的所有位元組。更新後的程式和舊備份可能大小相同、內容不同。macOS 的本機重新簽章可能改變其他區域，因此不執行這項完整比較。還原桌面版不接受目錄或符號連結。

</details>

**還原前請留意其他檔案。** IDE 寫入成功後會清除編譯快取。在 macOS 和 Linux 上，CLI 可能另存至 `~/.local/bin/agy`，並覆寫同名檔案。VS Code 的指令碼與下載的程式各有一份備份，請分別確認路徑。

<a name="faq"></a>

## 🧰 常見問題

| 現象 | 建議 |
| --- | --- |
| 找到 IDE，找不到 App | 兩者單獨安裝。請指定 App 啟動器，避免傳入 `main.js` 或 `agy.exe` |
| 視窗一閃而過 | 在 PowerShell 中執行 `--help` 或 `--check`，保留輸出和結束代碼 |
| 介面語言與預期不符 | 檢查 `AGP_LANG`，用 `--lang auto --help` 檢視自動選擇結果。檔名和系統錯誤可能保留原文 |
| macOS 報 `Operation not permitted` | 結束應用程式並核對目錄權限。需要重新簽章時檢查是否安裝 Xcode 指令列工具 |
| VS Code 只找到一個檔案 | 確認擴充功能已安裝並執行過一次，在選單 `11` 中分別核對擴充功能指令碼與程式路徑 |
| GitHub 更新檢查失敗 | 檢查本機網路，或直接檢視[發佈歷史](https://github.com/MonsterNLite/open-antigravity-patcher/releases)。本機檢查可離線執行 |

<details>
<summary><strong>HTTP 400 / 403 / 429 / 500 與授權提示 #3501</strong></summary>

本機檢查只反映用戶端檔案狀態。伺服端單獨決定帳號的存取權限、訂閱和配額。請參照回應內容判斷原因。

- `400` 先讀錯誤訊息，檢查請求內容和服務適用條件。
- `403`、`SUBSCRIPTION_REQUIRED` 或 `#3501` 請核對登入帳號的使用授權與組織授權。
- `429` 或 `RESOURCE_EXHAUSTED` 請檢視請求頻率、可用配額和建議重試時間。不必為此刪除聊天記錄。
- `500` 請稍後重試。若持續出現，記錄發生時間和去除個人資訊後的錯誤摘要。

</details>

<a name="dev"></a>

## 🧪 測試、建置與貢獻

**發佈新版本** · 將 `vX.Y.Z` 格式的穩定版標籤推送至 GitHub 時，[Release 工作流程](https://github.com/MonsterNLite/open-antigravity-patcher/actions/workflows/release.yml) 會在四個建置環境中測試和打包，依標籤設定程式版本，並在核對附件後發佈。要補發現有版本，在 `main` 上選取 **Run workflow** 並輸入原標籤。工作流程會保留已發佈的安裝程式和可攜版，只補齊缺少的檔案並更新校驗清單。

在儲存庫根目錄執行離線測試。測試使用記憶體和暫存檔中的合成資料，不下載或修改實際安裝。

```bash
python -m unittest discover -s tests -v
```

| 程式碼入口 | 職責 |
| --- | --- |
| [main.py](../source/main.py) · [cli.py](../source/patcher/cli.py) | 啟動流程、唯讀入口與選單 |
| [i18n.py](../source/patcher/i18n.py) · [locales](../source/patcher/locales) | 系統語言與四份介面譯文 |
| [manager](../source/patcher/manager) · [ide](../source/patcher/ide) · [agy](../source/patcher/agy) · [vscode](../source/patcher/vscode) | 各元件的檔案定位、狀態判斷與還原 |
| [test_manager](../tests/test_manager.py) · [test_gates](../tests/test_gates.py) · [test_i18n](../tests/test_i18n.py) | 桌面版保護、組建版本辨識與翻譯檢查 |

<details>
<summary>本機建置和翻譯維護</summary>

使用虛擬環境中的 Python 安裝建置相依套件，然後在 `source` 目錄執行 [對應平臺的指令](../source/build.txt)。Windows 範例使用 PyInstaller。

```powershell
.\.venv\Scripts\python.exe -m pip install -r source\requirements.txt
cd source
..\.venv\Scripts\python.exe -m PyInstaller --onefile --icon=icon.ico --name=Open_AG_Patcher_Windows --noupx --version-file=version.txt main.py
```

翻譯新提示時，請在四份詞典中使用相同的鍵，保留 `{0}` 等預留位置，並執行離線測試。[CLI 連網測試](../test-agy/AGENTS.md) 會下載上游組建，獨立於離線測試。

</details>

**[回報問題](https://github.com/MonsterNLite/open-antigravity-patcher/issues/new)** 時請註明作業系統、架構、工具版本、介面語言、目標元件和重現步驟。桌面版問題可附上去除個人資訊的 `--check` 輸出與結束代碼。請勿上傳帳號認證資訊、個人路徑或備份檔案。

<a name="credits"></a>

## 📜 來源與授權

本儲存庫由 [MonsterNLite](https://github.com/MonsterNLite/open-antigravity-patcher) 維護，以 [GNU GPL v3](../LICENSE) 發佈。原專案為 `AvenCores/open-antigravity-patcher`。本版沿用中文版本的工作，加入組建版本辨識、備份保護和四種介面語言。

- 原作與文件參考 · [AvenCores 俄文鏡像站](https://github.com/trustybird/AvenCores-open-antigravity-patcher)
- 中文翻譯與文件參考 · [iosmers/open-antigravity-patcher-zh](https://github.com/iosmers/open-antigravity-patcher-zh)
- 部分實現參考 · [QNIX-Dev/eligibility-antigravity-patcher](https://github.com/QNIX-Dev/eligibility-antigravity-patcher)（MIT）

---

<p align="center"><a href="#top">↑ 回到頁首</a> &nbsp; / &nbsp; <a href="../README.md">简体中文</a> &nbsp;·&nbsp; <strong>繁體中文</strong> &nbsp;·&nbsp; <a href="README.en.md">English</a> &nbsp;·&nbsp; <a href="README.ru.md">Русский</a></p>
