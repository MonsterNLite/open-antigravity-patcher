<a name="top"></a>
<p align="center"><strong>简体中文</strong> &nbsp;·&nbsp; <a href="docs/README.zh-TW.md">繁體中文</a> &nbsp;·&nbsp; <a href="docs/README.en.md">English</a> &nbsp;·&nbsp; <a href="docs/README.ru.md">Русский</a></p>

<h1 align="center"><img src="docs/assets/banner.svg" width="100%" alt="Open AG Patcher"></h1>

<p align="center">
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows.exe"><img src="docs/assets/windows.svg" height="36" alt="Windows x64"></a>
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.1"><img src="docs/assets/release.svg" height="36" alt="Release 1.4.1"></a>
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/SHA256SUMS.txt"><img src="docs/assets/sha256.svg" height="36" alt="SHA-256"></a>
  <a href="LICENSE"><img src="docs/assets/license.svg" height="36" alt="GPL-3.0"></a>
</p>

Open AG Patcher 是一款非官方开源工具，支持检查、修补和还原 **Antigravity App、IDE、CLI 与 VS Code 扩展** 的本地文件。

> [!TIP]
> **v1.4.1 兼容 App 2.43.1 与 CLI 1.6.3。** 界面支持四种语言，启动时自动选择；要临时切换，请在主菜单输入 `13`。App 2.42.0–2.43.1 与 CLI 1.6.2/1.6.3 均使用现有识别规则。

[快速开始](#start) · [语言设置](#languages) · [检查结果](#check) · [菜单](#components) · [适配原理](#design) · [备份](#restore) · [排错](#faq) · [开发](#dev) · [署名](#credits)

<a name="start"></a>

## 🚀 快速开始

### [下载最新稳定版](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest)

安装包和便携版任选一种，都已包含 Python。在 Linux 上运行 `uname -m` 查看处理器，`arm64` 或 `aarch64` 选 ARM64，`x86_64` 选 x64。

| 系统 | 处理器 | 安装包 | 便携版 |
| --- | --- | --- | --- |
| Windows | x64 | [MSI](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows_x64.msi) | [EXE](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows.exe) |
| macOS | Apple Silicon + Intel | [PKG](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_macOS_universal2.pkg) | [tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_macOS_universal2.tar.gz) |
| Linux | x64 | [DEB](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_x64.deb) | [tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_x64.tar.gz) |
| Linux | ARM64 | [DEB](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_arm64.deb) | [tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_arm64.tar.gz) |

Windows 安装 MSI 后从开始菜单启动。macOS 的 PKG 会安装 `/usr/local/bin/open-ag-patcher`，Linux 的 DEB 会安装 `/usr/bin/open-ag-patcher`。安装后在终端运行 `open-ag-patcher --version`。如果选择压缩包，解压后运行 `./open-ag-patcher --version`。Linux 版本需要 glibc 2.35 或更高版本。

请用同一版本的 [SHA256SUMS.txt](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/SHA256SUMS.txt) 核对文件名和摘要。macOS 用 `shasum -a 256 文件名`，Linux 用 `sha256sum 文件名`。Windows 安装包未签名，macOS 安装包未签名且未通过 Apple 公证。

### Windows 便携版校验示例 · v1.4.0

1. 从 [v1.4.0 发布页](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.0) 下载 [Windows x64 程序](https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.0/Open_AG_Patcher_Windows.exe) 和 [SHA256SUMS.txt](https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.0/SHA256SUMS.txt)，放进同一个文件夹。
2. 在该文件夹中打开 PowerShell。下面的命令会比较哈希值，结果应为 `True`。若显示 `False`，请停止运行并重新下载同一版本的两个文件。

```powershell
$file = 'Open_AG_Patcher_Windows.exe'
$entry = Get-Content -LiteralPath .\SHA256SUMS.txt | Where-Object { ($_ -split '\s+', 2)[1] -eq $file }
(Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash -eq ($entry -split '\s+')[0]
```

3. 校验通过后，先运行桌面版只读检查，查看目标和退出码。无需关闭 App 或申请管理员权限。

```powershell
.\Open_AG_Patcher_Windows.exe --check
$LASTEXITCODE
```

本次提供的 EXE 是 **Windows x64** 构建，未进行代码签名。这里校验的是补丁工具本身。`--check` 输出的 SHA-256 则对应本机 App 的服务程序，两个值用途不同。

<details>
<summary><strong>从源码运行 · Windows、macOS、Linux</strong></summary>

需要 Python 3 和 `packaging`。以下示例使用虚拟环境，不需要激活脚本。也可以下载 [v1.4.0 源码压缩包](https://github.com/MonsterNLite/open-antigravity-patcher/archive/refs/tags/v1.4.0.zip)，解压后直接从项目根目录执行对应系统的命令。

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

后文的 `python` 指安装了依赖的 Python 解释器。可以用 `python source/main.py --help` 查看帮助，或用 `--version` 显示补丁工具的版本。

</details>

<a name="languages"></a>

## 🌐 语言设置

页首链接用于切换 README。**程序界面**会按下表选择语言。切换界面不会修改系统设置、目标路径或备份。

| 语言 | `--lang` | 可识别的系统语言示例 |
| --- | --- | --- |
| 简体中文 | `zh-CN` | `zh-CN` · `zh-SG` · `zh-Hans` |
| 繁體中文 | `zh-TW` | `zh-TW` · `zh-HK` · `zh-MO` · `zh-Hant` |
| English | `en` | `en-US` · `en-GB` |
| Русский | `ru` | `ru-RU` · `ru_RU.UTF-8` |

**优先顺序**为命令行 `--lang` → 环境变量 `AGP_LANG` → 系统语言 → 英语。显式指定 `--lang auto` 会忽略环境变量，重新检测系统语言。

```powershell
.\Open_AG_Patcher_Windows.exe --lang zh-TW --check
.\Open_AG_Patcher_Windows.exe --check --lang en
```

```bash
python source/main.py --lang ru --help
python source/main.py --lang=zh-CN --check
python source/main.py --lang auto --check
```

在主菜单选择 **13**，然后输入 `1` 跟随系统、`2` 简体中文、`3` 繁體中文、`4` English 或 `5` Русский。`0` 取消。菜单选择只对本次运行有效。

<details>
<summary>如何检测系统语言和设置终端偏好</summary>

Windows 读取当前用户的显示语言，macOS 按首选语言列表寻找支持的选项，Linux 依次查看 `LC_ALL`、`LC_MESSAGES`、`LANGUAGE` 和 `LANG`。中文标签同时包含书写系统和地区时，`Hans` 或 `Hant` 优先。

在当前 PowerShell 窗口执行 `$env:AGP_LANG = "ru"`，或在 Bash 中使用 `export AGP_LANG=en`。之后启动的进程会继承该偏好。若想恢复自动选择，使用 `--lang auto` 或新开终端。

</details>

<a name="check"></a>

## 🔎 读懂检查结果

`--check` 只检查 **App 桌面版**。如果有多个安装副本，可以传入一个目录、启动器、ASAR 文件或服务程序。路径无效时检查会停止，不会改查其他安装。

```powershell
.\Open_AG_Patcher_Windows.exe --check "$env:LOCALAPPDATA\Programs\antigravity\Antigravity.exe"
```

下面是一个**合成样本**的报告节选。工具能读出版本，但无法识别服务程序，因此返回 `2`。这时应保留原文件和备份。

```text
─ ANTIGRAVITY APP（只读检查） ───────────────────────────────
版本:    2.42.0
补丁:    未识别补丁状态，暂不支持写入
备份:    无
比对:    无匹配的已验证样本
```

| 退出码 | 检查结果 | 接下来怎么做 |
| :---: | --- | --- |
| `0` | 版本达到最低要求，且补丁状态可识别 | 查看状态是已修改还是未修改。已修改的文件无需重复处理 |
| `1` | 找不到服务程序、文件不可读或摘要计算失败 | 检查路径和读取权限 |
| `2` | 版本过低、未知或冲突，状态不明，或参数无效 | 核对命令，等更新完成，再检查同一目录 |

`--check --help` 也会返回 `0`，此时只显示用法。**未命中样本库**与**无法识别补丁状态**是两种不同的结果。只要版本和状态通过检查，没有匹配的摘要也可以返回 `0`。

<a name="components"></a>

## 🧭 组件与菜单

直接启动 EXE 或运行 `python source/main.py` 进入交互模式。Windows 可能弹出 UAC 提示，macOS 和 Linux 可能询问是否用 `sudo` 重启。进入主菜单时，工具会向 GitHub 查询新版本。只读检查、帮助和版本查询均跳过这些步骤。

| 组件 | 本地目标 | 修补 / 还原 | 备份后缀 |
| --- | --- | :---: | --- |
| Antigravity IDE | `main.js` | `1` / `5` | `.bak` |
| Antigravity App 2.42.0–2.43.1 | `language_server` | `2` / `6` | `.agybak` |
| Antigravity CLI 1.6.2 / 1.6.3 | `agy` | `3` / `7` | `.agybak` |
| VS Code · Google Antigravity | `extension.js` + `~/.gemini/bin` | `4` / `8` | `.vscodebak` + `.agybak` |

菜单 `9` 检查更新，`10` 打开本仓库，`11` 更换单个组件路径，`12` 查看项目信息，`13` 切换语言，`0` 退出。确认操作可输入 `y`、`yes`、`是` 或 `да`。

<details>
<summary><strong>自动定位规则与常见安装路径</strong></summary>

以下为路径示例，实际位置取决于安装方式。

```text
Windows    %LOCALAPPDATA%\Programs\antigravity\resources\bin\language_server.exe
macOS      /Applications/Antigravity.app/Contents/Resources/bin/language_server
Linux      /opt/antigravity/resources/bin/language_server
```

- **App** 会合并指向同一文件的路径，优先选可读版本号较高的安装，版本相同时比较修改时间。
- **IDE** 在当前目录查找 `main.js`，并支持 Windows 注册表、macOS 应用包和 Linux 安装目录。注册表或包管理器版本按 `2.5.5` 比较，macOS 和 Linux 的 `package.json` 版本按 `1.107.0` 比较。
- **CLI** 搜索 `PATH`、常见程序目录和 Windows Scoop 目录。Linux 与 macOS 还会检查当前目录。若有多个 `agy`，请按修改时间核对自动选择的路径。
- **VS Code** 会查找 `VSCODE_EXTENSIONS`、标准版、Insiders、OSS 和远程扩展目录。扩展脚本与它下载的程序要分别定位，后者可能叫 `antigravity` 或 `agy`。

</details>

<a name="design"></a>

## ⚙️ 2.42.0–2.43.1 适配原理

App、IDE 和 CLI 独立发布。App 的版本来自资源包，补丁状态来自本地服务程序。以 Windows 安装为例，三个文件承担不同的职责。

```text
Antigravity/
├── Antigravity.exe
└── resources/
    ├── app.asar
    └── bin/
        └── language_server.exe
```

1. **定位。** 启动器只用于寻找相邻的服务程序。工具在同一份安装中读取 `app.asar`，缺失时再查找 `app1.asar`。
2. **版本。** 工具先验证 ASAR 目录长度和文件边界，再读取根目录的 `package.json`。无需解包整个应用。App 的最低版本为 `2.15.0`。
3. **状态。** 2.42.0 的 x64 构建改变了栈寻址方式，ARM64 构建改变了寄存器分配与指令布局。工具分别识别本地 `hasValidAuth` 判断的原始和已修改状态，并保留旧版规则。2.43.0 其他架构签名不变；ARM64 仅栈槽由 `0x98` 变为 `0xa8`，该字节已改为范围匹配。2.43.1 全部六个官方构建签名与 2.43.0 一致（ARM64 栈槽仍为 `0xa8`）。无法确定目标时，桌面版会停止写入。
4. **样本。** 目前只有 Windows x64 的 2.42.0 原始服务程序有内置 SHA-256 记录。如果摘要匹配但版本冲突，`--check` 返回 `2`。工具不会实时验证数字签名或检查整个安装目录。

CLI 1.6.2/1.6.3 使用独立的识别规则。它会汇总同一 `agy` 文件中识别出的多项状态。桌面版的 `--check` 结果不能判断 CLI、IDE 或扩展是否兼容。

<a name="restore"></a>

## 🛟 备份与还原

> [!IMPORTANT]
> 只在有权维护的设备上操作。写入或还原前，保存工作并关闭对应应用。这里的备份只包含目标文件，聊天记录、设置和项目文件需要另行备份。

1. **核对路径。** 以桌面版为例，先看 `--check` 的目标路径和备份状态。Windows 下的备份通常与原文件相邻，名为 `language_server.exe.agybak`。
2. **保留需要的旧版本。** App 更新后，再次写入可能刷新同名备份。请提前将要保留的旧副本另存一份。
3. **按组件还原。** 在菜单里选择对应的还原项。App 会核对当前文件和备份能否分别识别为同一规则下的已修改与原始状态。确认备份可用后再继续。
4. **再次检查。** 还原桌面版后重新运行 `--check`。若拒绝还原，请保留两个文件，并使用[官方安装程序](https://antigravity.google/download)修复安装。

<details>
<summary>为什么备份存在且大小相同，仍无法还原？</summary>

Windows 和 Linux 还会比较修改位置以及修改范围外的所有字节。更新后的程序和旧备份可能大小相同、内容不同。macOS 的本地重新签名可能改变其他区域，因此不执行这项完整比较。还原桌面版不接受目录或符号链接。

</details>

**还原前请留意其他文件。** IDE 写入成功后会清理编译缓存。macOS 和 Linux 上的 CLI 可能另存一份到 `~/.local/bin/agy` 并覆盖同名文件。VS Code 的脚本与下载的程序各有一份备份。请分别核对这些路径。

<a name="faq"></a>

## 🧰 常见问题

| 现象 | 建议 |
| --- | --- |
| 找到 IDE，找不到 App | 两者单独安装。请指定 App 启动器，避免传入 `main.js` 或 `agy.exe` |
| 窗口一闪而过 | 在 PowerShell 中运行 `--help` 或 `--check`，保留输出和退出码 |
| 界面语言与预期不符 | 检查 `AGP_LANG`，用 `--lang auto --help` 查看自动选择结果。文件名和系统错误可能保留原文 |
| macOS 报 `Operation not permitted` | 退出应用并核对目录权限。需要重新签名时检查是否安装 Xcode 命令行工具 |
| VS Code 只找到一个文件 | 确认扩展已安装并运行过一次，在菜单 `11` 中分别核对扩展脚本与程序路径 |
| GitHub 更新检查失败 | 检查本机网络，或直接查看[发布历史](https://github.com/MonsterNLite/open-antigravity-patcher/releases)。本地检查可离线运行 |

<details>
<summary><strong>HTTP 400 / 403 / 429 / 500 与许可提示 #3501</strong></summary>

本地检查只反映客户端文件状态。服务端单独决定账号的访问权限、订阅和配额。请结合响应正文判断原因。

- `400` 先读具体报错，检查请求内容和服务适用条件。
- `403`、`SUBSCRIPTION_REQUIRED` 或 `#3501` 请核对登录账号的许可证与组织授权。
- `429` 或 `RESOURCE_EXHAUSTED` 请查看请求频率、可用配额和建议重试时间。无需为此删除聊天记录。
- `500` 请稍后重试。若持续出现，记录发生时间和脱敏后的错误摘要。

</details>

<a name="dev"></a>

## 🧪 测试、构建与贡献

**发布新版本** · 将 `vX.Y.Z` 格式的稳定版标签推送到 GitHub 时，[Release 工作流](https://github.com/MonsterNLite/open-antigravity-patcher/actions/workflows/release.yml) 会在四个构建环境中测试和打包，用标签设置程序版本，并在核对附件后发布。要补发已有版本，在 `main` 上选择 **Run workflow** 并输入原标签。工作流会保留已发布的安装包和便携版，只补齐缺少的文件并更新校验清单。

在仓库根目录运行离线测试。测试使用内存和临时文件中的合成数据，不下载或修改实际安装。

```bash
python -m unittest discover -s tests -v
```

| 代码入口 | 职责 |
| --- | --- |
| [main.py](source/main.py) · [cli.py](source/patcher/cli.py) | 启动流程、只读入口与菜单 |
| [i18n.py](source/patcher/i18n.py) · [locales](source/patcher/locales) | 系统语言与四份界面译文 |
| [manager](source/patcher/manager) · [ide](source/patcher/ide) · [agy](source/patcher/agy) · [vscode](source/patcher/vscode) | 各组件的文件定位、状态判断与还原 |
| [test_manager](tests/test_manager.py) · [test_gates](tests/test_gates.py) · [test_i18n](tests/test_i18n.py) | 桌面版保护、构建识别与翻译检查 |

<details>
<summary>本地构建和翻译维护</summary>

使用虚拟环境中的 Python 安装构建依赖，然后在 `source` 目录执行 [对应平台的命令](source/build.txt)。Windows 示例使用 PyInstaller。

```powershell
.\.venv\Scripts\python.exe -m pip install -r source\requirements.txt
cd source
..\.venv\Scripts\python.exe -m PyInstaller --onefile --icon=icon.ico --name=Open_AG_Patcher_Windows --noupx --version-file=version.txt main.py
```

翻译新提示时，请在四份词典中使用相同的键，保留 `{0}` 等占位符，并运行离线测试。[CLI 联网测试](test-agy/AGENTS.md) 会下载上游构建，独立于离线测试。

</details>

**[反馈问题](https://github.com/MonsterNLite/open-antigravity-patcher/issues/new)** 时请注明操作系统、架构、工具版本、界面语言、目标组件和复现步骤。桌面版问题可附上脱敏的 `--check` 输出与退出码。请勿上传账号凭据、个人路径或备份文件。

<a name="credits"></a>

## 📜 来源与许可

本仓库由 [MonsterNLite](https://github.com/MonsterNLite/open-antigravity-patcher) 维护，以 [GNU GPL v3](LICENSE) 发布。原项目为 `AvenCores/open-antigravity-patcher`。本版沿用中文版本的工作，加入构建识别、备份保护和四种界面语言。

- 原作与文档参考 · [AvenCores 俄文镜像](https://github.com/trustybird/AvenCores-open-antigravity-patcher)
- 中文汉化与文档参考 · [iosmers/open-antigravity-patcher-zh](https://github.com/iosmers/open-antigravity-patcher-zh)
- 部分实现参考 · [QNIX-Dev/eligibility-antigravity-patcher](https://github.com/QNIX-Dev/eligibility-antigravity-patcher)（MIT）

---

<p align="center"><a href="#top">↑ 回到顶部</a> &nbsp; / &nbsp; <strong>简体中文</strong> &nbsp;·&nbsp; <a href="docs/README.zh-TW.md">繁體中文</a> &nbsp;·&nbsp; <a href="docs/README.en.md">English</a> &nbsp;·&nbsp; <a href="docs/README.ru.md">Русский</a></p>
