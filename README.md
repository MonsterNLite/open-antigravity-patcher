# Open AG Patcher

**v1.3.9** · [下载与更新记录](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.3.9) · [反馈问题](https://github.com/MonsterNLite/open-antigravity-patcher/issues) · [GPL-3.0](LICENSE)

Open AG Patcher 是一款非官方的中文命令行工具，用于检查 Antigravity 客户端的本地文件、应用补丁和从备份还原。本版适配 **Antigravity App 2.42.0**，并更新了 **Antigravity CLI 1.6.2** 的识别规则。App、IDE 和 CLI 各自独立发布，版本号不能通用。

> 首次使用或更新 App 后，先运行 `--check`，看「目标」「版本」「补丁」三行。检查只读取本地文件，无需关闭应用，也不会请求管理员权限或联网检查更新。

## 快速检查桌面版

### Windows x64

从 [Releases](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest) 下载 `Open_AG_Patcher_Windows.exe` 和 `SHA256SUMS.txt`。在下载目录打开 PowerShell，核对第一条命令输出的哈希值与校验文件中的值，一致后再运行第二条命令。此处的 x64 指补丁工具自身的架构。

```powershell
Get-FileHash .\Open_AG_Patcher_Windows.exe -Algorithm SHA256
.\Open_AG_Patcher_Windows.exe --check
```

如果安装了多个副本，可以指定要检查的那一个。路径无效时，工具会报错并停止，不会转去检查其他安装。

```powershell
.\Open_AG_Patcher_Windows.exe --check "$env:LOCALAPPDATA\Programs\antigravity\Antigravity.exe"
$LASTEXITCODE
```

### 从源码运行

在仓库根目录使用 Python 3。运行时只需要 `packaging`，打包时才需要 PyInstaller。若系统使用 `python3` 命令，请相应替换 `python`。

```bash
python -m pip install packaging
python source/main.py --check
python source/main.py --check --help
```

`--check` 只检查桌面版 App。省略该参数会进入交互流程，Windows 可能弹出 UAC 提示，Linux 和 macOS 会在权限不足时询问是否使用 `sudo`。交互菜单启动时会向 GitHub 查询本工具的最新 Release。

## 怎么看检查结果

| 退出码 | 含义 | 建议 |
| --- | --- | --- |
| `0` | 版本达到最低要求，且能识别为「未打补丁」或「已打补丁」 | 核对目标路径。已打补丁的文件无需重复处理 |
| `1` | 未找到服务程序、无法读取或计算摘要失败 | 指定完整安装目录，检查文件是否存在及读取权限 |
| `2` | 版本缺失、过低、无法解析，补丁状态未知，已知样本与应用版本冲突，或参数过多 | 等应用完成更新后再检查，保留现有备份 |

单独查看 `--check --help` 也会返回 `0`，此时没有检查文件。

**为什么显示「无匹配的已验证样本」，退出码仍然是 `0`？** 工具分别判断版本、补丁状态和文件摘要。当前只内置了一份 Windows x64 的 2.42.0 原始服务程序摘要。其他平台、重新编译的版本或已修改的文件都可能没有匹配项。只要版本和补丁状态可识别，缺少摘要记录本身不会导致检查失败。

这里的 SHA-256 针对 App 的 `language_server`，与下载页中用于核对补丁工具本身的 `SHA256SUMS.txt` 用途不同。样本比对不会实时验证数字签名，也不覆盖整个安装目录。

## 2.42.0 的适配原理

桌面版将应用信息和本地服务分开存放。启动器能帮助找到安装位置，`app.asar` 记录应用版本，实际需要识别的是 `resources/bin` 中的 `language_server`（Windows 下为 `language_server.exe`）。因此，即使版本号相同，不同架构或重新编译的服务程序仍可能有不同的检查结果。

1. **定位安装。** 自动搜索会合并重复路径，优先选择版本较高的副本，版本相同时再比较修改时间。手动输入可以是安装目录、启动器、ASAR 文件或服务程序本身。
2. **读取版本。** 工具在同一安装中查找 `app.asar`，找不到时再查找 `app1.asar`。它按目录中的偏移和长度读取根目录的 `package.json`，无需解包整个应用。桌面版的最低版本为 `2.15.0`。
3. **识别构建。** 2.42.0 的 x64 构建改变了栈上数据的寻址方式，ARM64 构建改变了寄存器分配和相邻指令布局。工具分别识别两种架构下 `hasValidAuth` 本地判断的原始和已修改状态，同时保留旧版规则。若没有可明确定位的规则，桌面版会停止写入，保留现有备份。
4. **核对样本。** `--check` 计算服务程序的 SHA-256。若命中已知样本，但样本版本和 ASAR 中的版本不同，工具会提示两者不一致并返回 `2`。这时应先检查更新是否完成、文件是否来自同一安装。

实现见 [安装定位与版本读取](source/patcher/manager/discovery.py)、[桌面版状态与还原检查](source/patcher/manager/patcher.py) 和 [检查结果与退出码](source/patcher/cli.py)。

## 各组件的适配范围

| 组件 | 本版处理范围 | 备份后缀 |
| --- | --- | --- |
| App 2.42.0 | Windows x64、ARM64 服务程序的识别规则。内置原始文件摘要仅覆盖 Windows x64 | `.agybak` |
| CLI 1.6.2 | `agy` 的 x64 构建存在寄存器和指令填充差异，ARM64 构建存在多种寄存器分配方式。工具会汇总同一文件内命中的多条规则 | `.agybak` |
| IDE | 单独检查 `main.js`。通过注册表或包管理器读取版本时最低为 `2.5.5`，在 macOS 和 Linux 上从 `package.json` 读取时最低为 `1.107.0` | `.bak` |
| VS Code 扩展 | 分别检查 `google.google-antigravity` 的 `extension.js` 与扩展下载到 `~/.gemini/bin` 的程序，处理前需找到两者 | `.vscodebak`、`.agybak` |

## 备份与还原

请仅在有权维护的设备上使用。写入或还原前请保存工作、退出对应应用并核对目标路径。桌面版更新后再次写入时，工具可能刷新同名备份，需要保留旧版本时请先另存一份。

- 直接启动可执行文件或运行 `python source/main.py` 进入菜单。选项 `11` 可单独更换某个组件的路径。
- 还原选项依次为 `5`（IDE）、`6`（App）、`7`（CLI）和 `8`（VS Code）。桌面版检查中显示「已找到」仅表示备份存在，还原时才核对文件是否匹配。
- 桌面版会检查当前文件和备份是否分别对应同一规则的已修改与原始状态。Windows 和 Linux 还会比较文件大小、修改位置和修改范围外的全部字节。macOS 重新签名可能改变其他区域，因此跳过这一步完整比较。
- 如果工具拒绝还原，请保留当前文件和备份，通过[官方安装包](https://antigravity.google/download)修复安装。不要用另一个版本的备份覆盖当前文件。

本工具只修改本地客户端，无法授予账号许可、订阅或配额。即使本地检查通过，服务端仍可返回 `403`、`SUBSCRIPTION_REQUIRED` 或 `429`。遇到此类问题，请先核对账号权限和服务端提示。

## 测试与构建

在仓库根目录运行离线测试。用例在临时目录和内存中使用合成数据，不下载或修改已安装的 Antigravity。

```bash
python -m unittest discover -s tests -v
```

[桌面版测试](tests/test_manager.py)覆盖路径选择、异常元数据、只读入口和跨版本还原保护。[构建识别测试](tests/test_gates.py)覆盖新旧桌面版规则和 CLI 的多种编译结果。通过这些测试不能保证所有平台的实际安装均兼容。另有需要联网下载官方 CLI 构建的[独立测试](test-agy/AGENTS.md)，不包含在上述命令中。

自行打包时，先在虚拟环境中执行 `python -m pip install -r source/requirements.txt`，再进入 `source` 目录执行 [对应平台的构建命令](source/build.txt)。

## 反馈与署名

提交 [Issue](https://github.com/MonsterNLite/open-antigravity-patcher/issues/new) 时，请注明操作系统、CPU 架构、补丁工具版本、目标组件及版本。桌面版问题可附上 `--check` 的退出码和输出。请先隐去本机用户名、个人路径及账号信息，不要上传凭据或程序备份。

本项目采用 [GNU GPL v3](LICENSE)。原作者为 **AvenCores**（[非官方镜像](https://github.com/trustybird/AvenCores-open-antigravity-patcher)），中文版本来自 [iosmers/open-antigravity-patcher-zh](https://github.com/iosmers/open-antigravity-patcher-zh)。部分实现参考了 [QNIX-Dev/eligibility-antigravity-patcher](https://github.com/QNIX-Dev/eligibility-antigravity-patcher)（MIT）。本仓库由 [MonsterNLite](https://github.com/MonsterNLite) 维护，包含桌面版和 CLI 的兼容性改动、只读检查与备份保护。
