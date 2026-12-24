<a name="top"></a>
<p align="center"><a href="../README.md">简体中文</a> &nbsp;·&nbsp; <a href="README.zh-TW.md">繁體中文</a> &nbsp;·&nbsp; <a href="README.en.md">English</a> &nbsp;·&nbsp; <strong>Русский</strong></p>

<h1 align="center"><img src="assets/banner.svg" width="100%" alt="Open AG Patcher"></h1>

<p align="center">
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows.exe"><img src="assets/windows.svg" height="36" alt="Windows x64"></a>
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.1"><img src="assets/release.svg" height="36" alt="Release 1.4.1"></a>
  <a href="https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/SHA256SUMS.txt"><img src="assets/sha256.svg" height="36" alt="SHA-256"></a>
  <a href="../LICENSE"><img src="assets/license.svg" height="36" alt="GPL-3.0"></a>
</p>

Open AG Patcher — неофициальная утилита с открытым кодом для **Antigravity App, IDE, CLI и расширения VS Code**. Она проверяет локальные файлы, устанавливает патчи и восстанавливает файлы из резервных копий.

> [!TIP]
> **В версии 1.4.1 поддерживаются App 2.43.1 и CLI 1.6.3.** Интерфейс доступен на четырёх языках и выбирается при запуске; для смены языка на время сеанса выберите пункт `13`. Для App 2.42.0–2.43.1 и CLI 1.6.2/1.6.3 используются одни и те же правила.

[Старт](#start) · [Язык](#languages) · [Отчёт](#check) · [Меню](#components) · [Принцип](#design) · [Копии](#restore) · [Помощь](#faq) · [Код](#dev) · [Авторы](#credits)

<a name="start"></a>

## 🚀 Быстрый старт

### [Скачать последнюю стабильную версию](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest)

Выберите один из двух вариантов. Оба содержат Python. В Linux выполните `uname -m`. Для `arm64` или `aarch64` выберите ARM64, для `x86_64` — x64.

| Система | Процессор | Установщик | Переносная версия |
| --- | --- | --- | --- |
| Windows | x64 | [MSI](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows_x64.msi) | [EXE](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Windows.exe) |
| macOS | Apple Silicon + Intel | [PKG](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_macOS_universal2.pkg) | [tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_macOS_universal2.tar.gz) |
| Linux | x64 | [DEB](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_x64.deb) | [tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_x64.tar.gz) |
| Linux | ARM64 | [DEB](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_arm64.deb) | [tar.gz](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/Open_AG_Patcher_Linux_arm64.tar.gz) |

После установки MSI запустите программу из меню «Пуск». В macOS пакет PKG устанавливает `/usr/local/bin/open-ag-patcher`, в Linux пакет DEB устанавливает `/usr/bin/open-ag-patcher`. После установки выполните в терминале `open-ag-patcher --version`. Если вы выбрали архив, распакуйте его и выполните `./open-ag-patcher --version`. Для Linux нужна glibc 2.35 или новее.

Сверьте имя файла и контрольную сумму с [SHA256SUMS.txt](https://github.com/MonsterNLite/open-antigravity-patcher/releases/latest/download/SHA256SUMS.txt) из того же релиза. В macOS используйте `shasum -a 256 имя_файла`, в Linux — `sha256sum имя_файла`. Установщики для Windows и macOS не подписаны. Пакеты для macOS не прошли нотариальное заверение Apple.

### Проверка переносной версии для Windows · v1.4.0

1. Сохраните [программу для Windows x64](https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.0/Open_AG_Patcher_Windows.exe) и [SHA256SUMS.txt](https://github.com/MonsterNLite/open-antigravity-patcher/releases/download/v1.4.0/SHA256SUMS.txt) из [релиза v1.4.0](https://github.com/MonsterNLite/open-antigravity-patcher/releases/tag/v1.4.0) в одну папку.
2. Откройте PowerShell в этой папке. Результат сравнения должен быть `True`. Если он равен `False`, не запускайте файл. Загрузите оба файла заново из одного релиза.

```powershell
$file = 'Open_AG_Patcher_Windows.exe'
$entry = Get-Content -LiteralPath .\SHA256SUMS.txt | Where-Object { ($_ -split '\s+', 2)[1] -eq $file }
(Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash -eq ($entry -split '\s+')[0]
```

3. После проверки запустите диагностику настольного приложения и посмотрите путь и код выхода. Закрывать приложение и запрашивать права администратора не нужно.

```powershell
.\Open_AG_Patcher_Windows.exe --check
$LASTEXITCODE
```

В релизе доступна сборка для **Windows x64** без цифровой подписи. Контрольная сумма из релиза относится к самой утилите. Значение SHA-256 в отчёте `--check` относится к другому файлу — службе установленного приложения.

<details>
<summary><strong>Запуск из исходного кода · Windows, macOS и Linux</strong></summary>

Нужны Python 3 и `packaging`. В примерах виртуальное окружение используется без активации. Можно также распаковать [архив исходного кода v1.4.0](https://github.com/MonsterNLite/open-antigravity-patcher/archive/refs/tags/v1.4.0.zip) и выполнить команды для своей ОС из корня проекта.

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

Далее `python` обозначает интерпретатор с установленными зависимостями. Команда `python source/main.py --help` выводит справку, а параметр `--version` показывает версию утилиты.

</details>

<a name="languages"></a>

## 🌐 Выбор языка

Ссылки вверху переключают язык README. **Язык программы** выбирается по правилам ниже. При смене языка сохраняются системные настройки, выбранные пути и резервные копии.

| Язык | `--lang` | Примеры системных локалей |
| --- | --- | --- |
| 简体中文 | `zh-CN` | `zh-CN` · `zh-SG` · `zh-Hans` |
| 繁體中文 | `zh-TW` | `zh-TW` · `zh-HK` · `zh-MO` · `zh-Hant` |
| English | `en` | `en-US` · `en-GB` |
| Русский | `ru` | `ru-RU` · `ru_RU.UTF-8` |

**Приоритет настроек** — `--lang` → `AGP_LANG` → язык системы → английский. Параметр `--lang auto` игнорирует значение переменной и снова определяет системный язык.

```powershell
.\Open_AG_Patcher_Windows.exe --lang zh-TW --check
.\Open_AG_Patcher_Windows.exe --check --lang en
```

```bash
python source/main.py --lang ru --help
python source/main.py --lang=zh-CN --check
python source/main.py --lang auto --check
```

В главном меню выберите **13**. Доступны `1` для языка системы, `2` для 简体中文, `3` для 繁體中文, `4` для English и `5` для Русский. `0` отменяет выбор. Настройка действует до выхода из программы.

<details>
<summary>Как определяется язык и как задать его для терминала</summary>

В Windows используется язык интерфейса пользователя, в macOS — список предпочитаемых языков. В Linux по очереди проверяются `LC_ALL`, `LC_MESSAGES`, `LANGUAGE` и `LANG`. Для китайского языка указание письма `Hans` или `Hant` важнее региона.

В текущем окне PowerShell задайте `$env:AGP_LANG = "ru"`, а в Bash — `export AGP_LANG=en`. Запущенные из этой оболочки процессы унаследуют настройку. Для возврата к языку системы используйте `--lang auto` или откройте новый терминал.

</details>

<a name="check"></a>

## 🔎 Как читать отчёт

Параметр `--check` проверяет **только настольное приложение App**. Для выбора конкретной установки укажите один каталог, файл запуска, архив ASAR или файл службы. При неверном пути проверка завершится без перехода к другой установке.

```powershell
.\Open_AG_Patcher_Windows.exe --check "$env:LOCALAPPDATA\Programs\antigravity\Antigravity.exe"
```

Фрагмент отчёта для **тестовой установки с искусственными данными**. Версия определена, но сборка службы неизвестна. Код выхода — `2`. Сохраните файл и резервную копию без изменений.

```text
─ ANTIGRAVITY APP (ТОЛЬКО ЧТЕНИЕ) ───────────────────────────
Версия:          2.42.0
Патч:            Состояние патча неизвестно. Запись отключена.
Копия:           Нет
Образец:         Нет совпадений с проверенными образцами
```

| Код | Результат | Что делать |
| :---: | --- | --- |
| `0` | Версия подходит, состояние патча определено | Проверьте статус. Повторная установка патча не нужна |
| `1` | Служба не найдена, файл недоступен или не вычислен хеш | Проверьте путь и права на чтение |
| `2` | Устаревшая, неизвестная или конфликтующая версия, неизвестный статус или ошибка параметров | Проверьте команду, дождитесь обновления и повторите проверку того же каталога |

Параметр `--check --help` тоже возвращает `0`, но только выводит справку. **Отсутствие образца** и **неизвестное состояние патча** — разные результаты. Если версия подходит и статус определён, неизвестный хеш сам по себе не мешает получить `0`.

<a name="components"></a>

## 🧭 Компоненты и меню

Для работы с меню откройте EXE или выполните `python source/main.py`. В Windows может появиться запрос UAC, в macOS и Linux — предложение перезапуска через `sudo`. При входе в меню программа проверяет релизы на GitHub. Диагностика, справка и вывод версии пропускают эти шаги.

| Компонент | Локальный файл | Патч / Восстановление | Суффикс копии |
| --- | --- | :---: | --- |
| Antigravity IDE | `main.js` | `1` / `5` | `.bak` |
| Antigravity App 2.42.0–2.43.1 | `language_server` | `2` / `6` | `.agybak` |
| Antigravity CLI 1.6.2 / 1.6.3 | `agy` | `3` / `7` | `.agybak` |
| VS Code · Google Antigravity | `extension.js` + `~/.gemini/bin` | `4` / `8` | `.vscodebak` + `.agybak` |

Пункты меню — `9` для обновлений, `10` для репозитория, `11` для путей, `12` для сведений о проекте, `13` для языка и `0` для выхода. Для подтверждения введите `да`, `д`, `y`, `yes` или `是`.

<details>
<summary><strong>Автоматический поиск и типичные пути установки</strong></summary>

Это примеры. Фактическое расположение зависит от способа установки.

```text
Windows    %LOCALAPPDATA%\Programs\antigravity\resources\bin\language_server.exe
macOS      /Applications/Antigravity.app/Contents/Resources/bin/language_server
Linux      /opt/antigravity/resources/bin/language_server
```

- **App** исключает дубликаты путей и выбирает наибольшую распознанную версию. При равенстве учитывается время изменения.
- **IDE** ищет `main.js` в текущем каталоге, учитывает реестр Windows, пакеты приложений macOS и каталоги Linux. Минимальная версия из реестра или менеджера пакетов — `2.5.5`, из `package.json` на macOS и Linux — `1.107.0`.
- **CLI** проверяет `PATH`, стандартные каталоги и папки Scoop в Windows. В Linux и macOS учитывается и текущая папка. Из нескольких файлов `agy` выбирается последний изменённый.
- **VS Code** проверяет `VSCODE_EXTENSIONS` и каталоги расширений обычной версии, Insiders, OSS и удалённой среды. Нужны и скрипт расширения, и загруженная им программа `antigravity` или `agy`.

</details>

<a name="design"></a>

## ⚙️ Как определяется сборка 2.42.0–2.43.1

App, IDE и CLI выпускаются независимо друг от друга. Версия App читается из архива ресурсов, а состояние патча определяется по файлу службы. В Windows эти файлы обычно расположены так.

```text
Antigravity/
├── Antigravity.exe
└── resources/
    ├── app.asar
    └── bin/
        └── language_server.exe
```

1. **Поиск.** По расположению файла запуска определяется соседняя служба. В той же установке программа ищет `app.asar`, а при его отсутствии — `app1.asar`.
2. **Версия.** После проверки размера заголовка ASAR и границ файла читается корневой `package.json`. Распаковка всего приложения не требуется. Минимальная версия App — `2.15.0`.
3. **Состояние.** В версии 2.42.0 на x64 изменилась адресация в стеке, на ARM64 — распределение регистров и порядок инструкций. Отдельные правила распознают исходное и изменённое состояние локальной проверки `hasValidAuth`. Правила для старых сборок сохранены. В 2.43.0 на остальных платформах подписи не изменились; на ARM64 изменилось только смещение слота стека с `0x98` на `0xa8`, и этот байт теперь сопоставляется диапазоном. Все шесть официальных сборок 2.43.1 совпадают по подписям с 2.43.0 (смещение слота стека на ARM64 осталось `0xa8`). При неизвестном состоянии App запись отменяется.
4. **Образец.** Встроенный хеш SHA-256 относится только к оригинальной службе версии 2.42.0 для Windows x64. При совпадении хеша и расхождении версий код выхода равен `2`. Цифровая подпись и весь каталог установки при этом не проверяются.

Для CLI 1.6.2/1.6.3 используются отдельные правила. В одном файле `agy` объединяются результаты нескольких проверок. Отчёт об App не определяет совместимость CLI, IDE и расширения.

<a name="restore"></a>

## 🛟 Копии и восстановление

> [!IMPORTANT]
> Работайте только на устройствах, которые вам разрешено обслуживать. Сохраните работу и закройте приложение перед записью или восстановлением. Утилита копирует только целевые файлы. Историю чатов, настройки и проекты сохраняйте отдельно.

1. **Сверьте путь.** Посмотрите путь и статус копии App в отчёте `--check`. В Windows копия обычно лежит рядом с исходным файлом под именем `language_server.exe.agybak`.
2. **Сохраните старые копии.** После обновления приложения новая запись может заменить одноимённую копию. Если вам нужна предыдущая сборка, заранее сохраните её отдельно.
3. **Выберите компонент.** В меню восстановления выберите нужный пункт. Для App текущий файл и копия должны соответствовать изменённому и исходному состояниям одного правила. Подтвердите действие после проверки.
4. **Проверьте результат.** После восстановления App повторите `--check`. Если восстановление отклонено, сохраните оба файла и используйте [официальный установщик](https://antigravity.google/download).

<details>
<summary>Почему не подходит копия того же размера?</summary>

В Windows и Linux также сверяются позиция изменения и все байты вне изменённой области. Размер разных сборок может совпадать. В macOS полное сравнение пропускается из-за повторной локальной подписи. Для App нельзя восстановить каталог или символическую ссылку.

</details>

**Учитывайте изменения других файлов.** После успешной записи в IDE очищается кеш скомпилированного кода. В macOS и Linux возможна дополнительная запись CLI в `~/.local/bin/agy` с заменой существующего файла. Скрипт VS Code и загруженная им программа имеют отдельные копии. Проверьте оба пути.

<a name="faq"></a>

## 🧰 Решение проблем

| Проблема | Что проверить |
| --- | --- |
| IDE найдена, App отсутствует | Это разные установки. Укажите файл запуска App, а не `main.js` или `agy.exe` |
| Окно сразу закрывается | Запустите `--help` или `--check` в PowerShell, чтобы увидеть вывод |
| Неожиданный язык | Проверьте `AGP_LANG` и запустите `--lang auto --help`. Имена файлов и сообщения ОС могут остаться на исходном языке |
| macOS сообщает `Operation not permitted` | Закройте приложение и проверьте права на каталог. Для подписи необходимы Xcode Command Line Tools |
| Найден один файл VS Code | Запустите расширение хотя бы один раз и проверьте оба пути в пункте `11` |
| Не удалось проверить обновления | Проверьте подключение или откройте [список релизов](https://github.com/MonsterNLite/open-antigravity-patcher/releases). Диагностика работает без сети |

<details>
<summary><strong>HTTP 400 / 403 / 429 / 500 и ошибка лицензии #3501</strong></summary>

Локальный отчёт описывает файлы клиента. Права аккаунта, подписку и квоты определяет сервер. Учитывайте текст ответа вместе с кодом ошибки.

- `400` — Проверьте запрос и условия, указанные в тексте ошибки.
- `403`, `SUBSCRIPTION_REQUIRED` или `#3501` — Проверьте лицензию текущей учётной записи и права в организации.
- `429` или `RESOURCE_EXHAUSTED` — Проверьте частоту запросов, доступную квоту и время повторной попытки. Удалять историю чатов не требуется.
- `500` — Повторите запрос позднее. Если проблема сохранится, запишите время и текст ошибки без личных данных.

</details>

<a name="dev"></a>

## 🧪 Тесты, сборка и участие

**Публикация** · Отправьте на GitHub тег стабильной версии вида `vX.Y.Z`. [Процесс Release](https://github.com/MonsterNLite/open-antigravity-patcher/actions/workflows/release.yml) задаёт версию программы по тегу, запускает тесты и сборку в четырёх средах сборки, проверяет пакеты и публикует релиз. Чтобы дополнить существующий релиз, выберите **Run workflow** для `main` и введите исходный тег. Процесс сохраняет опубликованные пакеты, добавляет недостающие файлы и обновляет список контрольных сумм.

Запустите автономные тесты из корня проекта. Тесты используют искусственные данные в памяти и временных файлах, не скачивают приложение и не меняют установленные файлы.

```bash
python -m unittest discover -s tests -v
```

| Исходный код | Назначение |
| --- | --- |
| [main.py](../source/main.py) · [cli.py](../source/patcher/cli.py) | Запуск, диагностика и меню |
| [i18n.py](../source/patcher/i18n.py) · [locales](../source/patcher/locales) | Язык системы и четыре словаря |
| [manager](../source/patcher/manager) · [ide](../source/patcher/ide) · [agy](../source/patcher/agy) · [vscode](../source/patcher/vscode) | Поиск, проверка и восстановление компонентов |
| [test_manager](../tests/test_manager.py) · [test_gates](../tests/test_gates.py) · [test_i18n](../tests/test_i18n.py) | Защита копий App, распознавание сборок и проверка переводов |

<details>
<summary>Локальная сборка и обновление перевода</summary>

Установите зависимости в виртуальное окружение и выполните [команду для своей ОС](../source/build.txt) в каталоге `source`. Пример для Windows использует PyInstaller.

```powershell
.\.venv\Scripts\python.exe -m pip install -r source\requirements.txt
cd source
..\.venv\Scripts\python.exe -m PyInstaller --onefile --icon=icon.ico --name=Open_AG_Patcher_Windows --noupx --version-file=version.txt main.py
```

Для нового сообщения добавьте одинаковый ключ во все четыре словаря, сохраните подстановки вида `{0}` и запустите тесты. Отдельные [сетевые тесты CLI](../test-agy/AGENTS.md) загружают сборки из исходного проекта.

</details>

При [сообщении об ошибке](https://github.com/MonsterNLite/open-antigravity-patcher/issues/new) укажите ОС, архитектуру, версию утилиты, язык, компонент и шаги воспроизведения. Для App приложите очищенный вывод `--check` и код выхода. Не публикуйте учётные данные, личные пути и копии файлов.

<a name="credits"></a>

## 📜 Авторы и лицензия

Эту версию поддерживает [MonsterNLite](https://github.com/MonsterNLite/open-antigravity-patcher) по лицензии [GNU GPL v3](../LICENSE). Оригинальный проект — `AvenCores/open-antigravity-patcher`. Версия основана на китайской локализации и дополнена проверкой сборок и копий, а также интерфейсом на четырёх языках.

- Оригинал и документация · [зеркало проекта AvenCores](https://github.com/trustybird/AvenCores-open-antigravity-patcher)
- Китайская локализация и документация · [iosmers/open-antigravity-patcher-zh](https://github.com/iosmers/open-antigravity-patcher-zh)
- Отдельные решения · [QNIX-Dev/eligibility-antigravity-patcher](https://github.com/QNIX-Dev/eligibility-antigravity-patcher) (MIT)

---

<p align="center"><a href="#top">↑ Наверх</a> &nbsp; / &nbsp; <a href="../README.md">简体中文</a> &nbsp;·&nbsp; <a href="README.zh-TW.md">繁體中文</a> &nbsp;·&nbsp; <a href="README.en.md">English</a> &nbsp;·&nbsp; <strong>Русский</strong></p>
