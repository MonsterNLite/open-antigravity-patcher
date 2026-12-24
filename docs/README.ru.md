<a name="top"></a>

<p align="center">
  <a href="../README.md">简体中文</a> &nbsp;&middot;&nbsp;
  <a href="README.zh-TW.md">繁體中文</a> &nbsp;&middot;&nbsp;
  <a href="README.en.md">English</a> &nbsp;&middot;&nbsp;
  <strong>Русский</strong>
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
  <strong>Неофициальная утилита с открытым исходным кодом</strong> &mdash; проверка, патч и восстановление <strong>Antigravity App / IDE / CLI / расширения VS Code</strong>
</p>

<p align="center">
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows.exe"><img src="assets/windows.svg" height="36" alt="Windows x64"></a>
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.1"><img src="assets/release.svg" height="36" alt="Release 1.4.1"></a>
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/SHA256SUMS.txt"><img src="assets/sha256.svg" height="36" alt="SHA-256"></a>
  <a href="../LICENSE"><img src="assets/license.svg" height="36" alt="GPL-3.0"></a>
</p>

> [!TIP]
> **Стабильный релиз `v1.4.1` поддерживает Antigravity App `2.42.0–2.43.1` и CLI `1.6.2 / 1.6.3`.** Все шесть официальных сборок 2.43.1 (Windows / Linux / macOS × x64 / ARM64) проверены и совпадают с текущими правилами. Интерфейс доступен на четырёх языках; для смены на время сеанса введите `13`.

<p align="center">
  <a href="#downloads">Загрузки</a> &nbsp;&middot;&nbsp;
  <a href="#releases">Версии и статистика</a> &nbsp;&middot;&nbsp;
  <a href="#verify">Проверка</a> &nbsp;&middot;&nbsp;
  <a href="#languages">Язык</a> &nbsp;&middot;&nbsp;
  <a href="#check">Отчёт</a> &nbsp;&middot;&nbsp;
  <a href="#components">Меню</a> &nbsp;&middot;&nbsp;
  <a href="#design">Определение</a> &nbsp;&middot;&nbsp;
  <a href="#restore">Откат</a> &nbsp;&middot;&nbsp;
  <a href="#faq">FAQ</a> &nbsp;&middot;&nbsp;
  <a href="#dev">Разработка</a> &nbsp;&middot;&nbsp;
  <a href="#credits">Лицензия</a>
</p>

---

<a name="downloads"></a>

## Ссылки для скачивания · Последняя версия `v1.4.1`

Установщики и портативные сборки уже включают Python. В Linux проверьте архитектуру командой `uname -m`: `x86_64` — x64, `arm64` / `aarch64` — ARM64 (требуется glibc 2.35+).

| ОС | Архитектура | Установщик | Портативная версия | Контрольные суммы |
| --- | --- | --- | --- | --- |
| Windows | x64 | [Open_AG_Patcher_Windows_x64.msi](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows_x64.msi) (9.25 MiB) | [Open_AG_Patcher_Windows.exe](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows.exe) (9.31 MiB) | [SHA256SUMS.txt](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/SHA256SUMS.txt) |
| macOS | Apple Silicon + Intel | [Open_AG_Patcher_macOS_universal2.pkg](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_macOS_universal2.pkg) (15.57 MiB) | [Open_AG_Patcher_macOS_universal2.tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_macOS_universal2.tar.gz) (15.57 MiB) | то же |
| Linux | x64 | [Open_AG_Patcher_Linux_x64.deb](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_x64.deb) (22.42 MiB) | [Open_AG_Patcher_Linux_x64.tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_x64.tar.gz) (22.55 MiB) | то же |
| Linux | ARM64 | [Open_AG_Patcher_Linux_arm64.deb](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_arm64.deb) (21.50 MiB) | [Open_AG_Patcher_Linux_arm64.tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_arm64.tar.gz) (21.62 MiB) | то же |

- **Постоянные ссылки**: [Последний релиз](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest) · [Все релизы](https://github.com/MonsterNLite/open-antigravity-patcher/releases) · [Архив исходников v1.4.1](https://github.com/MonsterNLite/open-antigravity-patcher/archive/refs/tags/v1.4.1.zip)
- **Пути установки**: Windows MSI запускается из меню «Пуск»; macOS PKG ставит `/usr/local/bin/open-ag-patcher`; Linux DEB ставит `/usr/bin/open-ag-patcher`. Проверка версии: `open-ag-patcher --version` или `./open-ag-patcher --version`.
- **Подпись**: сборки для Windows не подписаны; пакеты для macOS не подписаны и не нотаризованы Apple. Всегда сверяйте `SHA256SUMS.txt`.

---

<a name="releases"></a>

## Существующие версии и статистика загрузок

> [!NOTE]
> **Бейджи Shields.io обновляются автоматически** через GitHub API. Размеры файлов и счётчики по отдельным файлам в раскрывающихся таблицах ниже — снимок на `2026-12-24` (**149** загрузок всего).

| Версия | Дата | Статус | Основные изменения | Загрузки (live) | Снимок |
| --- | :---: | :---: | --- | :---: | :---: |
| [**v1.4.1**](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.1) | 2026-12-23 | Последняя | App `2.42.0–2.43.1` (диапазон слота стека ARM64) и CLI `1.6.2/1.6.3`; 4 языка | ![v1.4.1 downloads](https://img.shields.io/github/downloads/MonsterNLite/open-antigravity-patcher/v1.4.1/total?style=flat-square&color=0d9488&label=dl) | **120** |
| [**v1.4.0**](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.0) | 2026-12-22 | Архивная | Интерфейс zh-CN / zh-TW / en / ru и автоопределение языка; кроссплатформенные пакеты | ![v1.4.0 downloads](https://img.shields.io/github/downloads/MonsterNLite/open-antigravity-patcher/v1.4.0/total?style=flat-square&color=2854ad&label=dl) | **26** |
| [**v1.3.9**](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.3.9) | 2026-12-22 | Архивная | Правила App `2.42.0` и CLI `1.6.2`; режим `--check` и защита резервных копий | ![v1.3.9 downloads](https://img.shields.io/github/downloads/MonsterNLite/open-antigravity-patcher/v1.3.9/total?style=flat-square&color=475569&label=dl) | **3** |

<details>
<summary><strong>Показать все файлы и ссылки v1.4.1 (снимок: 120 загрузок)</strong></summary>

| Файл | Размер | Загрузки (снимок) | Прямая ссылка |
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
<summary><strong>Показать все файлы и ссылки v1.4.0 (снимок: 26 загрузок)</strong></summary>

| Файл | Размер | Загрузки (снимок) | Прямая ссылка |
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
<summary><strong>Показать все файлы и ссылки v1.3.9 (снимок: 3 загрузки)</strong></summary>

| Файл | Размер | Загрузки (снимок) | Прямая ссылка |
| --- | ---: | ---: | --- |
| `Open_AG_Patcher_Windows.exe` | 9.45 MiB | 2 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.3.9/Open_AG_Patcher_Windows.exe |
| `SHA256SUMS.txt` | 94 B | 1 | https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.3.9/SHA256SUMS.txt |

</details>

---

<a name="verify"></a>

## Проверка и быстрый старт

### Пример проверки портативной Windows-сборки · `v1.4.1`

1. Скачайте [Open_AG_Patcher_Windows.exe](https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.1/Open_AG_Patcher_Windows.exe) и [SHA256SUMS.txt](https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.1/SHA256SUMS.txt) из [релиза v1.4.1](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.1) в одну папку.
2. Запустите PowerShell в этой папке. Результат должен быть `True`; при `False` прекратите запуск и скачайте оба файла заново.

```powershell
$file = 'Open_AG_Patcher_Windows.exe'
$entry = Get-Content -LiteralPath .\SHA256SUMS.txt | Where-Object { ($_ -split '\s+', 2)[1] -eq $file }
(Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash -eq ($entry -split '\s+')[0]
```

3. На macOS используйте `shasum -a 256 <файл>`, на Linux — `sha256sum <файл>`. После проверки запустите проверку только для чтения (закрывать App и права администратора не требуются):

```powershell
.\Open_AG_Patcher_Windows.exe --check
$LASTEXITCODE
```

Эта проверка относится к самому патчеру. SHA-256 в выводе `--check` вычисляется для локальной службы `language_server`.

<details>
<summary><strong>Запуск из исходного кода (Windows / macOS / Linux)</strong></summary>

Требуются Python 3 и пакет `packaging`. Также можно распаковать [архив исходников v1.4.1](https://github.com/MonsterNLite/open-antigravity-patcher/archive/refs/tags/v1.4.1.zip).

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

Справка: `python source/main.py --help`; версия утилиты: `--version`.

</details>

---

<a name="languages"></a>

## Язык интерфейса

Ссылки сверху переключают README. **Интерфейс программы** выбирается автоматически по таблице ниже без изменения системных настроек, путей или резервных копий.

| Язык | `--lang` | Распознаваемые теги ОС |
| --- | --- | --- |
| 简体中文 | `zh-CN` | `zh-CN` · `zh-SG` · `zh-Hans` |
| 繁體中文 | `zh-TW` | `zh-TW` · `zh-HK` · `zh-MO` · `zh-Hant` |
| English | `en` | `en-US` · `en-GB` |
| Русский | `ru` | `ru-RU` · `ru_RU.UTF-8` |

**Приоритет**: `--lang` &rarr; `AGP_LANG` &rarr; язык ОС &rarr; English. Явный `--lang auto` игнорирует `AGP_LANG` и заново определяет язык системы.

```powershell
.\Open_AG_Patcher_Windows.exe --lang zh-TW --check
.\Open_AG_Patcher_Windows.exe --check --lang en
```

```bash
python source/main.py --lang ru --help
python source/main.py --lang=zh-CN --check
python source/main.py --lang auto --check
```

В главном меню введите **`13`**: `1` система, `2` 简体中文, `3` 繁體中文, `4` English, `5` Русский (`0` — отмена; действует до выхода).

<details>
<summary>Порядок определения языка и переменные окружения</summary>

Windows читает язык отображения пользователя, macOS — список предпочитаемых языков, Linux — последовательно `LC_ALL`, `LC_MESSAGES`, `LANGUAGE`, `LANG`. При одновременном наличии письменности и региона в китайских тегах приоритет у `Hans` / `Hant`.

В PowerShell: `$env:AGP_LANG = "ru"`, в Bash: `export AGP_LANG=en`. Чтобы вернуть автовыбор, используйте `--lang auto` или откройте новый терминал.

</details>

---

<a name="check"></a>

## Как читать отчёт проверки

`--check` проверяет только **настольное App**. При нескольких установках укажите каталог, лаунчер, `app.asar` или бинарный файл службы; при неверном пути проверка остановится без перехода к другой копии.

```powershell
.\Open_AG_Patcher_Windows.exe --check "$env:LOCALAPPDATA\Programs\antigravity\Antigravity.exe"
```

Фрагмент отчёта для **синтетического образца** (версия прочитана, но служба не распознана — код `2`; сохраните оригиналы и бэкапы):

```text
─ ANTIGRAVITY APP (только чтение) ──────────────────────────────
Версия:          2.42.0
Патч:            Состояние не распознано, запись отключена
Резервная копия: Нет
Совпадение:      Подходящий проверенный образец не найден
```

| Код выхода | Значение | Что делать |
| :---: | --- | --- |
| `0` | Версия соответствует минимуму, состояние распознано | Проверьте, изменён ли файл; уже пропатченный трогать не нужно |
| `1` | Служба не найдена, нет доступа или ошибка хеширования | Проверьте путь и права чтения |
| `2` | Старая/неизвестная/конфликтная версия, неизвестное состояние или неверные аргументы | Сверьте команду, дождитесь конца обновления и повторите |

`--check --help` также возвращает `0` (только справка). **Отсутствие образца в базе** не означает **неизвестное состояние**: при корректной версии и распознанном состоянии код выхода равен `0`.

---

<a name="components"></a>

## Компоненты и меню

Запустите EXE или `python source/main.py` для интерактивного режима. На Windows возможен запрос UAC, на macOS/Linux — `sudo`, при входе в меню проверяются обновления на GitHub. Флаги `--check`, `--help` и `--version` пропускают эти шаги.

| Компонент | Целевой файл | Патч / Откат | Суффикс копии |
| --- | --- | :---: | --- |
| Antigravity IDE | `main.js` | `1` / `5` | `.bak` |
| Antigravity App `2.42.0–2.43.1` | `language_server` | `2` / `6` | `.agybak` |
| Antigravity CLI `1.6.2 / 1.6.3` | `agy` | `3` / `7` | `.agybak` |
| VS Code · Google Antigravity | `extension.js` + `~/.gemini/bin` | `4` / `8` | `.vscodebak` + `.agybak` |

Прочие пункты: `9` проверка обновлений, `10` репозиторий, `11` выбор пути вручную, `12` информация о проекте, `13` язык, `0` выход. Подтверждение: `y`, `yes`, `是` или `да`.

<details>
<summary><strong>Правила автопоиска и типовые пути</strong></summary>

```text
Windows    %LOCALAPPDATA%\Programs\antigravity\resources\bin\language_server.exe
macOS      /Applications/Antigravity.app/Contents/Resources/bin/language_server
Linux      /opt/antigravity/resources/bin/language_server
```

- **App**: объединяет дубликаты одного файла, выбирая наибольшую читаемую версию (при равенстве — по времени изменения).
- **IDE**: ищет `main.js` в текущем каталоге, реестре Windows, пакетах macOS и каталогах Linux. Версии из реестра/пакетов сравниваются с `2.5.5`, `package.json` на macOS/Linux — с `1.107.0`.
- **CLI**: просматривает `PATH`, типовые каталоги и Scoop на Windows (а также текущий каталог на Linux/macOS). При нескольких `agy` сверяйте время изменения.
- **VS Code**: проверяет `VSCODE_EXTENSIONS`, стабильную, Insiders, OSS и удалённые папки расширений. Скрипт расширения и скачанный бинарник (`antigravity` или `agy`) ищутся раздельно.

</details>

---

<a name="design"></a>

## Как работает определение `2.42.0–2.43.1`

App, IDE и CLI выпускаются независимо. Версия App читается из ASAR, состояние патча — из бинарного файла службы:

```text
Antigravity/
├── Antigravity.exe
└── resources/
    ├── app.asar
    └── bin/
        └── language_server.exe
```

1. **Поиск**: лаунчер используется только для нахождения соседней службы; метаданные читаются из `app.asar` (при отсутствии — `app1.asar`).
2. **Версия**: проверяются длины заголовков и границы ASAR, после чего читается корневой `package.json` без распаковки. Минимум — `2.15.0`.
3. **Состояние**: в `2.42.0` изменились стековая адресация x64 и распределение регистров ARM64. Отдельные правила распознают исходную и изменённую проверку `hasValidAuth`, сохраняя поддержку старых сборок. В `2.43.0` на остальных платформах подписи не изменились, на ARM64 слот стека сдвинулся с `0x98` на `0xa8` (диапазон `[\x40-\x7f]`). Все шесть официальных сборок `2.43.1` совпадают по подписям с `2.43.0` (слот стека ARM64 остался `0xa8`). При неизвестном состоянии запись отменяется.
4. **Образец**: встроенный `VERIFIED_BUILDS` SHA-256 охватывает только подписанную Authenticode службу Windows x64 `2.42.0`. Совпадение хеша при расхождении версии даёт код `2`. Живая проверка подписи не выполняется.

CLI `1.6.2 / 1.6.3` использует отдельные правила для нескольких совпадений внутри `agy`. Отчёт App не определяет совместимость CLI, IDE или расширения.

---

<a name="restore"></a>

## Резервные копии и восстановление

> [!IMPORTANT]
> Используйте только на устройствах, которые вы вправе обслуживать. Перед записью или откатом сохраните работу и закройте приложение. Копируется только целевой файл — чаты, настройки и проекты сохраняйте отдельно.

1. **Сверьте пути**: запустите `--check`, проверьте цель и копию (на Windows обычно `language_server.exe.agybak`).
2. **Сохраните старые версии**: повторная запись после обновления App может перезаписать копию с тем же именем.
3. **Откатывайте по компонентам**: выберите нужный пункт меню. Для App проверяется соответствие текущего файла и копии одному правилу (изменённое/исходное).
4. **Перепроверьте**: снова запустите `--check`. При отказе сохраните оба файла и восстановите через [официальный установщик](https://antigravity.google/download).

<details>
<summary>Почему откат может быть отклонён при одинаковом размере файлов?</summary>

На Windows и Linux поблочно сравниваются все байты вне области патча; обновлённый файл и старый бэкап могут совпадать по размеру, но различаться. На macOS полная сверка пропускается из-за локальной переподписи. Откат App отклоняет каталоги и символические ссылки.

</details>

**Дополнительные файлы**: патч IDE очищает кэш компиляции; патч CLI на macOS/Linux может копировать бинарник в `~/.local/bin/agy`; для VS Code создаются отдельные копии скрипта и скачанного бинарника.

---

<a name="faq"></a>

## Частые вопросы

| Симптом | Рекомендация |
| --- | --- |
| IDE найдена, App — нет | Они ставятся отдельно; передайте лаунчер App, не `main.js` и не `agy.exe` |
| Окно сразу закрывается | Запустите `--help` или `--check` из PowerShell |
| Неверный язык интерфейса | Проверьте `AGP_LANG` и выполните `--lang auto --help` |
| macOS: `Operation not permitted` | Закройте приложение, проверьте права и наличие Xcode Command Line Tools |
| VS Code находит только один файл | Убедитесь, что расширение запускалось, затем проверьте оба пути в пункте `11` |
| Ошибка проверки обновлений GitHub | Проверьте сеть или откройте [релизы](https://github.com/MonsterNLite/open-antigravity-patcher/releases); `--check` работает офлайн |

<details>
<summary><strong>HTTP 400 / 403 / 429 / 500 и лицензия #3501</strong></summary>

Локальная проверка отражает только состояние файлов клиента. Права аккаунта, подписки и квоты проверяются сервером:

- `400`: изучите тело ошибки и условия запроса.
- `403`, `SUBSCRIPTION_REQUIRED` или `#3501`: проверьте лицензию аккаунта и доступ организации.
- `429` или `RESOURCE_EXHAUSTED`: проверьте частоту запросов, квоты и паузу повтора — удалять чаты не нужно.
- `500`: повторите позже; при постоянном сбое сохраните время и обезличенный текст ошибки.

</details>

---

<a name="dev"></a>

## Тестирование, сборка и вклад

**Автоматические релизы**: отправка тега `vX.Y.Z` запускает [Release workflow](https://github.com/MonsterNLite/open-antigravity-patcher/actions/workflows/release.yml) на четырёх раннерах для тестов, сборки, подстановки версии, проверки файлов и публикации. Для дозагрузки недостающих файлов запустите workflow на `main` с исходным тегом.

```bash
python -m unittest discover -s tests -v
```

| Точка входа | Назначение |
| --- | --- |
| [main.py](../source/main.py) · [cli.py](../source/patcher/cli.py) | Запуск, режим только чтения и меню |
| [i18n.py](../source/patcher/i18n.py) · [locales](../source/patcher/locales) | Определение языка и четыре словаря |
| [manager](../source/patcher/manager) · [ide](../source/patcher/ide) · [agy](../source/patcher/agy) · [vscode](../source/patcher/vscode) | Поиск, распознавание, патч и восстановление |
| [test_manager.py](../tests/test_manager.py) · [test_gates.py](../tests/test_gates.py) · [test_i18n.py](../tests/test_i18n.py) | Тесты безопасности App, сигнатур и переводов |

<details>
<summary>Локальная сборка и переводы</summary>

Установите зависимости в venv и выполните [команду для своей платформы](../source/build.txt) из папки `source`:

```powershell
.\.venv\Scripts\python.exe -m pip install -r source\requirements.txt
cd source
..\.venv\Scripts\python.exe -m PyInstaller --onefile --icon=icon.ico --name=Open_AG_Patcher_Windows --noupx --version-file=version.txt main.py
```

Сохраняйте одинаковые ключи и плейсхолдеры (`{0}` и т.д.) во всех четырёх словарях. [Онлайн-тесты CLI](../test-agy/AGENTS.md) скачивают сборки отдельно от офлайн-набора.

</details>

При **[создании Issue](https://github.com/MonsterNLite/open-antigravity-patcher/issues/new)** укажите ОС/архитектуру, версию утилиты, язык, компонент и шаги воспроизведения (для App — обезличенный вывод `--check` и код выхода). Не публикуйте токены, личные пути и бэкапы.

---

<a name="credits"></a>

## Источники и лицензия

Проект поддерживается [MonsterNLite](https://github.com/MonsterNLite/open-antigravity-patcher) под лицензией [GNU GPL v3](../LICENSE). Форк `AvenCores/open-antigravity-patcher` с проверкой сборок, защитой резервных копий и четырьмя языками интерфейса.

- Оригинал и документация: [зеркало AvenCores](https://github.com/trustybird/AvenCores-open-antigravity-patcher)
- Китайская локализация: [iosmers/open-antigravity-patcher-zh](https://github.com/iosmers/open-antigravity-patcher-zh)
- Справочная реализация: [QNIX-Dev/eligibility-antigravity-patcher](https://github.com/QNIX-Dev/eligibility-antigravity-patcher) (MIT)

---

<p align="center">
  <a href="#top">Наверх</a> &nbsp;/&nbsp;
  <a href="../README.md">简体中文</a> &nbsp;&middot;&nbsp;
  <a href="README.zh-TW.md">繁體中文</a> &nbsp;&middot;&nbsp;
  <a href="README.en.md">English</a> &nbsp;&middot;&nbsp;
  <strong>Русский</strong>
</p>
