<a name="top"></a>

<p align="center">
  <strong>简体中文</strong> &nbsp;&middot;&nbsp;
  <a href="docs/README.zh-TW.md">繁體中文</a> &nbsp;&middot;&nbsp;
  <a href="docs/README.en.md">English</a> &nbsp;&middot;&nbsp;
  <a href="docs/README.ru.md">Русский</a>
</p>

<h1 align="center">
  <img src="docs/assets/banner.svg" width="100%" alt="Open AG Patcher">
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
  <a href="LICENSE">
    <img src="https://img.shields.io/github/license/MonsterNLite/open-antigravity-patcher?style=for-the-badge&color=0f172a&label=LICENSE" alt="GPL-3.0 License">
  </a>
</p>

<p align="center">
  <strong>非官方开源本地维护工具</strong> &mdash; 检查、修补与还原 <strong>Antigravity App / IDE / CLI / VS Code 扩展</strong>
</p>

<p align="center">
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows.exe"><img src="docs/assets/windows.svg" height="36" alt="Windows x64"></a>
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.1"><img src="docs/assets/release.svg" height="36" alt="Release 1.4.1"></a>
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/SHA256SUMS.txt"><img src="docs/assets/sha256.svg" height="36" alt="SHA-256"></a>
  <a href="LICENSE"><img src="docs/assets/license.svg" height="36" alt="GPL-3.0"></a>
</p>

> [!TIP]
> **当前最新稳定版 `v1.4.1` 兼容 Antigravity App `2.42.0–2.43.1` 与 CLI `1.6.2 / 1.6.3`。** 2.43.1 全部六个官方构建（Windows / Linux / macOS × x64 / ARM64）均已实测通过现有识别规则。界面内置四语支持，启动自动检测，主菜单输入 `13` 可临时切换。

<p align="center">
  <a href="#downloads">下载地址</a> &nbsp;&middot;&nbsp;
  <a href="#releases">现存版本与下载量</a> &nbsp;&middot;&nbsp;
  <a href="#verify">校验与源码运行</a> &nbsp;&middot;&nbsp;
  <a href="#languages">语言设置</a> &nbsp;&middot;&nbsp;
  <a href="#check">检查结果</a> &nbsp;&middot;&nbsp;
  <a href="#components">组件与菜单</a> &nbsp;&middot;&nbsp;
  <a href="#design">适配原理</a> &nbsp;&middot;&nbsp;
  <a href="#restore">备份与还原</a> &nbsp;&middot;&nbsp;
  <a href="#faq">排错</a> &nbsp;&middot;&nbsp;
  <a href="#dev">开发</a> &nbsp;&middot;&nbsp;
  <a href="#credits">许可</a>
</p>

---

<a name="downloads"></a>

## 下载地址 · 最新稳定版 `v1.4.1`

安装包与便携版均已内含 Python，任选其一即可。Linux 下运行 `uname -m` 确认架构：`x86_64` 选 x64，`arm64` / `aarch64` 选 ARM64（需要 glibc 2.35 或更高版本）。

| 系统 | 处理器 | 安装包 | 便携版 | 校验文件 |
| --- | --- | --- | --- | --- |
| Windows | x64 | [Open_AG_Patcher_Windows_x64.msi](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows_x64.msi)（9.25 MiB） | [Open_AG_Patcher_Windows.exe](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows.exe)（9.31 MiB） | [SHA256SUMS.txt](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/SHA256SUMS.txt) |
| macOS | Apple Silicon + Intel | [Open_AG_Patcher_macOS_universal2.pkg](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_macOS_universal2.pkg)（15.57 MiB） | [Open_AG_Patcher_macOS_universal2.tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_macOS_universal2.tar.gz)（15.57 MiB） | 同上 |
| Linux | x64 | [Open_AG_Patcher_Linux_x64.deb](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_x64.deb)（22.42 MiB） | [Open_AG_Patcher_Linux_x64.tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_x64.tar.gz)（22.55 MiB） | 同上 |
| Linux | ARM64 | [Open_AG_Patcher_Linux_arm64.deb](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_arm64.deb)（21.50 MiB） | [Open_AG_Patcher_Linux_arm64.tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_arm64.tar.gz)（21.62 MiB） | 同上 |

- **固定入口**：[最新稳定版页面](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest) · [全部发布版本](https://github.com/MonsterNLite/open-antigravity-patcher/releases) · [v1.4.1 源码压缩包](https://github.com/MonsterNLite/open-antigravity-patcher/archive/refs/tags/v1.4.1.zip)
- **安装路径**：Windows MSI 安装后从开始菜单启动；macOS PKG 安装到 `/usr/local/bin/open-ag-patcher`；Linux DEB 安装到 `/usr/bin/open-ag-patcher`。安装后执行 `open-ag-patcher --version`；便携包解压后执行 `./open-ag-patcher --version`。
- **签名说明**：Windows 安装包未进行代码签名；macOS 安装包未签名且未通过 Apple 公证，运行前请务必核对 `SHA256SUMS.txt`。

---

<a name="releases"></a>

## 现存版本与下载量统计

> [!NOTE]
> 上方和下方表格中的 **Shields.io 徽章实时读取 GitHub API**，会自动更新。各文件明细中的数字与文件大小采集自 `2026-12-24` 的发布快照（累计下载 **149** 次）。

| 版本 | 发布日期 | 状态 | 适配与主要变化 | 实时下载量 | 快照 |
| --- | :---: | :---: | --- | :---: | :---: |
| [**v1.4.1**](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.1) | 2026-12-23 | 最新稳定版 | 适配 App `2.42.0–2.43.1`（ARM64 栈槽范围匹配）与 CLI `1.6.2/1.6.3`；四语界面 | ![v1.4.1 downloads](https://img.shields.io/github/downloads/MonsterNLite/open-antigravity-patcher/v1.4.1/total?style=flat-square&color=0d9488&label=dl) | **120** |
| [**v1.4.0**](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.0) | 2026-12-22 | 历史版本 | 新增简繁中文 / 英语 / 俄语界面与系统语言检测，首次提供全平台安装包 | ![v1.4.0 downloads](https://img.shields.io/github/downloads/MonsterNLite/open-antigravity-patcher/v1.4.0/total?style=flat-square&color=2854ad&label=dl) | **26** |
| [**v1.3.9**](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.3.9) | 2026-12-22 | 历史版本 | 适配 App `2.42.0` 与 CLI `1.6.2`，加入 `--check` 只读检查与备份保护 | ![v1.3.9 downloads](https://img.shields.io/github/downloads/MonsterNLite/open-antigravity-patcher/v1.3.9/total?style=flat-square&color=475569&label=dl) | **3** |

<details>
<summary><strong>展开 v1.4.1 全部附件直链与分文件下载量（快照：120 次）</strong></summary>

| 文件名 | 大小 | 下载量（快照） | 直链地址 |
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
<summary><strong>展开 v1.4.0 全部附件直链与分文件下载量（快照：26 次）</strong></summary>

| 文件名 | 大小 | 下载量（快照） | 直链地址 |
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
<summary><strong>展开 v1.3.9 全部附件直链与分文件下载量（快照：3 次）</strong></summary>

| 文件名 | 大小 | 下载量（快照） | 直链地址 |
| --- | ---: | ---: | --- |
| `Open_AG_Patcher_Windows.exe` | 9.45 MiB | 2 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.3.9/Open_AG_Patcher_Windows.exe |
| `SHA256SUMS.txt` | 94 B | 1 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.3.9/SHA256SUMS.txt |

</details>

---

<a name="verify"></a>

## 校验与快速上手

### Windows 便携版校验示例 · `v1.4.1`

1. 从 [v1.4.1 发布页](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.1) 下载 [Open_AG_Patcher_Windows.exe](https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.1/Open_AG_Patcher_Windows.exe) 与 [SHA256SUMS.txt](https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.1/SHA256SUMS.txt)，放在同一目录。
2. 在该目录打开 PowerShell 执行以下校验，结果应为 `True`；若为 `False`，请停止运行并重新下载同一版本的两个文件。

```powershell
$file = 'Open_AG_Patcher_Windows.exe'
$entry = Get-Content -LiteralPath .\SHA256SUMS.txt | Where-Object { ($_ -split '\s+', 2)[1] -eq $file }
(Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash -eq ($entry -split '\s+')[0]
```

3. macOS 使用 `shasum -a 256 文件名`，Linux 使用 `sha256sum 文件名` 对照 `SHA256SUMS.txt`。校验通过后，先执行只读检查（无需关闭 App 或申请管理员权限）：

```powershell
.\Open_AG_Patcher_Windows.exe --check
$LASTEXITCODE
```

这里校验的是补丁工具本身；`--check` 输出的 SHA-256 对应本机 App 的 `language_server` 服务程序，二者用途不同。

<details>
<summary><strong>从源码运行（Windows / macOS / Linux）</strong></summary>

需要 Python 3 和 `packaging`。也可以直接下载 [v1.4.1 源码压缩包](https://github.com/MonsterNLite/open-antigravity-patcher/archive/refs/tags/v1.4.1.zip) 解压运行。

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

使用 `python source/main.py --help` 查看帮助，`--version` 显示工具版本。

</details>

---

<a name="languages"></a>

## 语言设置

页首链接用于切换 README。**程序界面**按下表自动选择，切换界面不会修改系统设置、目标路径或备份。

| 语言 | `--lang` | 可识别的系统语言示例 |
| --- | --- | --- |
| 简体中文 | `zh-CN` | `zh-CN` · `zh-SG` · `zh-Hans` |
| 繁體中文 | `zh-TW` | `zh-TW` · `zh-HK` · `zh-MO` · `zh-Hant` |
| English | `en` | `en-US` · `en-GB` |
| Русский | `ru` | `ru-RU` · `ru_RU.UTF-8` |

**优先级**：命令行 `--lang` &rarr; 环境变量 `AGP_LANG` &rarr; 系统语言 &rarr; 英语。显式传入 `--lang auto` 会忽略环境变量并重新检测系统语言。

```powershell
.\Open_AG_Patcher_Windows.exe --lang zh-TW --check
.\Open_AG_Patcher_Windows.exe --check --lang en
```

```bash
python source/main.py --lang ru --help
python source/main.py --lang=zh-CN --check
python source/main.py --lang auto --check
```

在主菜单输入 **`13`**，可选择 `1` 跟随系统、`2` 简体中文、`3` 繁體中文、`4` English 或 `5` Русский（`0` 取消，仅对本次运行有效）。

<details>
<summary>系统语言检测规则与终端环境变量设置</summary>

Windows 读取当前用户的显示语言；macOS 按首选语言列表匹配；Linux 依次检查 `LC_ALL`、`LC_MESSAGES`、`LANGUAGE` 和 `LANG`。中文标签同时包含书写系统与地区时，`Hans` / `Hant` 优先。

在当前 PowerShell 会话执行 `$env:AGP_LANG = "ru"`，或在 Bash 中执行 `export AGP_LANG=en`，之后启动的进程会继承该偏好。恢复自动检测请用 `--lang auto` 或新开终端。

</details>

---

<a name="check"></a>

## 读懂检查结果

`--check` 仅检查 **App 桌面版**。存在多个安装副本时，可传入目录、启动器、`app.asar` 或服务程序路径；显式路径无效时检查会直接停止，不会改查其他安装。

```powershell
.\Open_AG_Patcher_Windows.exe --check "$env:LOCALAPPDATA\Programs\antigravity\Antigravity.exe"
```

以下是**合成样本**的输出节选（能读出版本，但无法识别服务程序，因此返回 `2`，此时应保留原文件和备份）：

```text
─ ANTIGRAVITY APP（只读检查） ───────────────────────────────
版本:    2.42.0
补丁:    未识别补丁状态，暂不支持写入
备份:    无
比对:    无匹配的已验证样本
```

| 退出码 | 含义 | 处理建议 |
| :---: | --- | --- |
| `0` | 版本达标，且补丁状态可识别 | 查看当前是已修改还是未修改；已修改文件无需重复处理 |
| `1` | 找不到服务程序、文件不可读或摘要计算失败 | 检查目标路径和读取权限 |
| `2` | 版本过低、未知或冲突，状态不明，或参数无效 | 核对命令，等待更新完成后再检查同一目录 |

`--check --help` 也返回 `0`（仅显示用法）。**未命中样本库**与**无法识别补丁状态**是两回事：只要版本和补丁状态通过校验，即使没有匹配摘要也返回 `0`。

---

<a name="components"></a>

## 组件与菜单

直接启动 EXE 或执行 `python source/main.py` 进入交互模式。Windows 可能弹出 UAC，macOS / Linux 可能询问 `sudo` 重启；进入主菜单时会向 GitHub 检查更新。只读检查、`--help` 与 `--version` 均跳过这些步骤。

| 组件 | 本地目标 | 修补 / 还原 | 备份后缀 |
| --- | --- | :---: | --- |
| Antigravity IDE | `main.js` | `1` / `5` | `.bak` |
| Antigravity App `2.42.0–2.43.1` | `language_server` | `2` / `6` | `.agybak` |
| Antigravity CLI `1.6.2 / 1.6.3` | `agy` | `3` / `7` | `.agybak` |
| VS Code · Google Antigravity | `extension.js` + `~/.gemini/bin` | `4` / `8` | `.vscodebak` + `.agybak` |

其他菜单项：`9` 检查更新，`10` 打开本仓库，`11` 更换单个组件路径，`12` 查看项目信息，`13` 切换语言，`0` 退出。确认操作接受 `y`、`yes`、`是` 或 `да`。

<details>
<summary><strong>自动定位规则与常见安装路径</strong></summary>

```text
Windows    %LOCALAPPDATA%\Programs\antigravity\resources\bin\language_server.exe
macOS      /Applications/Antigravity.app/Contents/Resources/bin/language_server
Linux      /opt/antigravity/resources/bin/language_server
```

- **App**：合并指向同一文件的路径，优先选择可读版本号较高的安装，版本相同时比较修改时间。
- **IDE**：在当前目录查找 `main.js`，并支持 Windows 注册表、macOS 应用包与 Linux 安装目录。注册表/包管理器版本按 `2.5.5` 比较，macOS/Linux 的 `package.json` 版本按 `1.107.0` 比较。
- **CLI**：搜索 `PATH`、常见程序目录与 Windows Scoop 目录（Linux / macOS 额外检查当前目录）。存在多个 `agy` 时，按修改时间核对自动选中路径。
- **VS Code**：查找 `VSCODE_EXTENSIONS`、标准版、Insiders、OSS 与远程扩展目录。扩展脚本与下载的二进制（`antigravity` 或 `agy`）分别定位。

</details>

---

<a name="design"></a>

## `2.42.0–2.43.1` 适配原理

App、IDE 和 CLI 独立发布。App 的版本来自资源包，补丁状态来自本地服务程序：

```text
Antigravity/
├── Antigravity.exe
└── resources/
    ├── app.asar
    └── bin/
        └── language_server.exe
```

1. **定位**：启动器仅用于寻找相邻服务程序；工具在同一份安装中读取 `app.asar`（缺失时回退到 `app1.asar`）。
2. **版本**：先验证 ASAR 目录长度与文件边界，再读取根目录 `package.json`，无需解包整个应用。App 最低版本为 `2.15.0`。
3. **状态**：`2.42.0` 的 x64 构建改变了栈寻址方式，ARM64 构建改变了寄存器分配与指令布局；工具分别识别 `hasValidAuth` 检查的原始与已修改状态，并保留旧版规则。`2.43.0` 其他架构签名不变，ARM64 仅栈槽由 `0x98` 变为 `0xa8`（已改为范围匹配 `[\x40-\x7f]`）。`2.43.1` 全部六个官方构建签名与 `2.43.0` 一致（ARM64 栈槽仍为 `0xa8`）。无法确定目标时停止写入。
4. **样本**：内置 `VERIFIED_BUILDS` SHA-256 当前仅收录 Windows x64 `2.42.0` 原始服务程序（经 Authenticode 校验）。摘要命中但版本冲突时 `--check` 返回 `2`。工具不会实时验证数字签名或扫描整个安装目录。

CLI `1.6.2 / 1.6.3` 使用独立的识别规则，会汇总同一 `agy` 文件中的多项状态。桌面版 `--check` 结果不代表 CLI、IDE 或扩展的兼容性。

---

<a name="restore"></a>

## 备份与还原

> [!IMPORTANT]
> 请仅在有权维护的设备上操作。写入或还原前保存工作并关闭对应应用。工具备份仅包含目标文件，聊天记录、设置与项目文件请另行备份。

1. **核对路径**：先运行 `--check` 确认目标路径与备份状态（Windows 下通常为相邻的 `language_server.exe.agybak`）。
2. **保留旧副本**：App 更新后再次写入可能刷新同名备份，需要保留的旧副本请提前另存。
3. **按组件还原**：在菜单中选择对应还原项。App 会核对当前文件与备份是否分别匹配同一规则下的“已修改”与“原始”状态。
4. **再次验证**：还原后重跑 `--check`。若被拒绝还原，请保留两个文件并使用[官方安装程序](https://antigravity.google/download)修复。

<details>
<summary>为什么备份存在且大小相同，仍可能被拒绝还原？</summary>

Windows 和 Linux 会逐块比较补丁位置及修改范围之外的全部字节；更新后的程序与旧备份可能大小相同但内容不同。macOS 因本地重签名可能改动其他区域，不执行该全量比较。桌面版还原不接受目录或符号链接。

</details>

**其他衍生文件提醒**：IDE 写入成功后会清理编译缓存；macOS / Linux 上的 CLI 可能另存一份到 `~/.local/bin/agy` 并覆盖同名文件；VS Code 扩展脚本与下载程序各有一份备份，请分别核对。

---

<a name="faq"></a>

## 常见问题

| 现象 | 建议 |
| --- | --- |
| 找到 IDE，找不到 App | 两者独立安装，请传入 App 启动器，不要传入 `main.js` 或 `agy.exe` |
| 窗口一闪而过 | 在 PowerShell 中执行 `--help` 或 `--check`，保留输出与退出码 |
| 界面语言与预期不符 | 检查 `AGP_LANG`，使用 `--lang auto --help` 查看自动检测结果 |
| macOS 报 `Operation not permitted` | 退出应用并检查目录权限；重签名需确认已安装 Xcode 命令行工具 |
| VS Code 只找到一个文件 | 确认扩展已安装并运行过一次，在菜单 `11` 中分别核对脚本与程序路径 |
| GitHub 更新检查失败 | 检查网络或直接访问[发布历史](https://github.com/MonsterNLite/open-antigravity-patcher/releases)；本地检查支持离线运行 |

<details>
<summary><strong>HTTP 400 / 403 / 429 / 500 与许可提示 #3501</strong></summary>

本地检查仅反映客户端文件状态，账号权限、订阅与配额均由服务端独立判定：

- `400`：先阅读具体报错，核对请求内容与服务适用条件。
- `403`、`SUBSCRIPTION_REQUIRED` 或 `#3501`：核对登录账号的许可证与组织授权。
- `429` 或 `RESOURCE_EXHAUSTED`：检查请求频率、配额与重试时间，无需删除聊天记录。
- `500`：稍后重试；持续出现时记录时间与脱敏错误摘要。

</details>

---

<a name="dev"></a>

## 测试、构建与贡献

**自动发布**：推送 `vX.Y.Z` 稳定版标签后，[Release 工作流](https://github.com/MonsterNLite/open-antigravity-patcher/actions/workflows/release.yml) 会在四个构建环境中测试、打包、写入版本并核对附件后自动发布。补发已有版本可在 `main` 上点击 **Run workflow** 并输入原标签，工作流会保留既有包并仅补齐缺失文件与更新校验清单。

```bash
python -m unittest discover -s tests -v
```

| 代码入口 | 职责 |
| --- | --- |
| [main.py](source/main.py) · [cli.py](source/patcher/cli.py) | 启动流程、只读入口与交互菜单 |
| [i18n.py](source/patcher/i18n.py) · [locales](source/patcher/locales) | 系统语言检测与四份界面译文 |
| [manager](source/patcher/manager) · [ide](source/patcher/ide) · [agy](source/patcher/agy) · [vscode](source/patcher/vscode) | 各组件的文件定位、状态判断与还原 |
| [test_manager.py](tests/test_manager.py) · [test_gates.py](tests/test_gates.py) · [test_i18n.py](tests/test_i18n.py) | 桌面版保护、特征码与翻译回归测试 |

<details>
<summary>本地打包与翻译维护</summary>

在虚拟环境中安装依赖，并在 `source` 目录执行[对应平台的命令](source/build.txt)：

```powershell
.\.venv\Scripts\python.exe -m pip install -r source\requirements.txt
cd source
..\.venv\Scripts\python.exe -m PyInstaller --onefile --icon=icon.ico --name=Open_AG_Patcher_Windows --noupx --version-file=version.txt main.py
```

新增译文时请在四份词典保持键名一致并保留 `{0}` 等占位符。[CLI 联网测试](test-agy/AGENTS.md) 会下载上游构建，独立于离线测试。

</details>

**[提交 Issue](https://github.com/MonsterNLite/open-antigravity-patcher/issues/new)** 时请附上系统/架构、工具版本、界面语言、目标组件与复现步骤（桌面版可附脱敏后的 `--check` 输出与退出码），请勿上传账号凭据、个人路径或备份文件。

---

<a name="credits"></a>

## 来源与许可

本仓库由 [MonsterNLite](https://github.com/MonsterNLite/open-antigravity-patcher) 维护，遵循 [GNU GPL v3](LICENSE) 开源许可。原项目为 `AvenCores/open-antigravity-patcher`，本版在中文版本基础上新增构建识别、备份保护与四语界面。

- 原作与文档参考：[AvenCores 俄文镜像](https://github.com/trustybird/AvenCores-open-antigravity-patcher)
- 中文汉化与文档参考：[iosmers/open-antigravity-patcher-zh](https://github.com/iosmers/open-antigravity-patcher-zh)
- 部分实现参考：[QNIX-Dev/eligibility-antigravity-patcher](https://github.com/QNIX-Dev/eligibility-antigravity-patcher)（MIT）

---

<p align="center">
  <a href="#top">回到顶部</a> &nbsp;/&nbsp;
  <strong>简体中文</strong> &nbsp;&middot;&nbsp;
  <a href="docs/README.zh-TW.md">繁體中文</a> &nbsp;&middot;&nbsp;
  <a href="docs/README.en.md">English</a> &nbsp;&middot;&nbsp;
  <a href="docs/README.ru.md">Русский</a>
</p>
