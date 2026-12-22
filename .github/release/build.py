"""Create and inspect the native packages on one GitHub-hosted runner."""
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile

HERE = Path(__file__).resolve().parent
OUTPUT = Path("packages").resolve()
WIN_EXE = "Open_AG_Patcher_Windows.exe"
CLI = "open-ag-patcher"


def run(*args):
    subprocess.run(args, check=True)


def stage_version(version):
    # Only edit the disposable build copy. Keep the tag and checkout intact.
    constants = Path("source/patcher/constants.py")
    data, count = re.subn(r'^VERSION = "[^"]+"$', f'VERSION = "{version}"',
                          constants.read_text("utf-8"), flags=re.MULTILINE)
    if count != 1:
        raise ValueError("Missing or ambiguous application version")
    constants.write_text(data, "utf-8")
    metadata = Path("source/version.txt")
    data, numbers = re.subn(r"((?:file|prod)vers=)\([^)]+\)", rf"\g<1>({version.replace('.', ', ')}, 0)",
                            metadata.read_text("utf-8"))
    data, strings = re.subn(r"('(?:File|Product)Version', )'[^']+'", rf"\g<1>'{version}'", data)
    if numbers != 2 or strings != 2:
        raise ValueError("Unexpected Windows version metadata")
    metadata.write_text(data, "utf-8")


def verify_cli(binary, version):
    def output(*args):
        return subprocess.check_output([binary, *args], encoding="utf-8", timeout=60).strip()

    if output("--version") != f"Open AG Patcher v{version}":
        raise ValueError("Wrong executable version")
    for lang, label in (("en", "English"), ("zh-CN", "简体中文"), ("zh-TW", "繁體中文"), ("ru", "Русский")):
        if label not in output("--lang", lang, "--help"):
            raise ValueError(f"Missing locale {lang}")
    if "--check" not in output("--lang", "auto", "--help"):
        raise ValueError("Invalid default help")
    print(f"Verified v{version}, system language and four help screens", flush=True)


def verify_payload(folder, binary):
    # /usr/share/doc/open-ag-patcher is a directory with the same name as the CLI.
    matches = [p for p in folder.rglob(binary.name) if p.is_file() and not p.is_symlink()]
    if len(matches) != 1 or matches[0].read_bytes() != binary.read_bytes():
        raise ValueError(f"Incorrect installer payload in {folder}")
    if not os.access(matches[0], os.X_OK):
        raise ValueError("Packaged program is not executable")


def windows(binary, version, name):
    shutil.copy2(binary, OUTPUT / WIN_EXE)
    wix = Path(os.environ.get("WIX", r"C:\Program Files (x86)\WiX Toolset v3.14")) / "bin"
    msi = OUTPUT / f"{name}.msi"
    run(wix / "candle.exe", "-nologo", "-arch", "x64", f"-dVersion={version}", HERE / "windows.wxs")
    run(wix / "light.exe", "-nologo", "-out", msi, "-spdb", "windows.wixobj")
    # Administrative extraction into staging does not register the program.
    extracted = Path("msi-payload").resolve()
    run("msiexec.exe", "/a", msi, "/qn", f"TARGETDIR={extracted}", "/L*v", "msi.log")
    verify_payload(extracted, binary)


def unix(binary, version, name, system, arch):
    root = Path("payload")
    prefix = root if system == "macOS" else root / "usr"
    program = prefix / "bin" / CLI
    license_file = prefix / "share" / "doc" / CLI / "copyright"
    program.parent.mkdir(parents=True)
    license_file.parent.mkdir(parents=True)
    shutil.copy2(binary, program)
    shutil.copyfile("LICENSE", license_file)
    archive = OUTPUT / f"{name}.tar.gz"
    with tarfile.open(archive, "w:gz") as tar:
        tar.add(binary, arcname=CLI)
        tar.add("LICENSE")
    with tarfile.open(archive) as tar:
        tar.extractall("portable", filter="data")
    verify_payload(Path("portable"), binary)

    extracted = Path("installer")
    if system == "macOS":
        pkg = OUTPUT / f"{name}.pkg"
        run("pkgbuild", "--root", root, "--install-location", "/usr/local",
            "--identifier", "io.github.monsternlite.open-ag-patcher", "--version", version, pkg)
        run("pkgutil", "--expand-full", pkg, extracted)
    else:
        deb = OUTPUT / f"{name}.deb"
        cpu = {"x64": "amd64", "arm64": "arm64"}[arch]
        (root / "DEBIAN").mkdir()
        (root / "DEBIAN/control").write_text(
            f"Package: {CLI}\nVersion: {version}\nArchitecture: {cpu}\n"
            "Maintainer: MonsterNLite <276620639+MonsterNLite@users.noreply.github.com>\n"
            "Section: utils\nPriority: optional\nDepends: libc6 (>= 2.35), zlib1g\n"
            "Homepage: https://github.com/MonsterNLite/open-antigravity-patcher\n"
            "Description: Open AG Patcher multilingual command-line utility\n", encoding="utf-8")
        run("dpkg-deb", "--root-owner-group", "-Zxz", "--build", root, deb)
        run("dpkg-deb", "--extract", deb, extracted)
    verify_payload(extracted, binary)


def main(system, arch):
    cpu = platform.machine().lower()
    actual = {"amd64": "x64", "x86_64": "x64", "arm64": "arm64", "aarch64": "arm64"}
    host = "x64" if arch == "universal2" else arch
    if actual.get(cpu) != host or platform.system().replace("Darwin", "macOS") != system:
        raise RuntimeError(f"Unexpected runner {platform.system()} {cpu}")
    version = os.environ["RELEASE_TAG"].removeprefix("v")
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("Expected vX.Y.Z")
    OUTPUT.mkdir()
    with tempfile.TemporaryDirectory() as work:
        shutil.copytree("project/source", Path(work) / "source", ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copy2("project/LICENSE", work)
        os.chdir(work)
        try:
            stage_version(version)
            exe = WIN_EXE if system == "Windows" else CLI
            args = ["--icon=source/icon.ico", "--version-file=source/version.txt"] if system == "Windows" else []
            if system == "macOS":
                args = ["--target-arch", "universal2"]
            run(sys.executable, "-m", "PyInstaller", "--onefile", "--clean", "--noupx",
                "--name", Path(exe).stem, *args, "source/main.py")
            binary = Path("dist") / exe
            if system == "macOS":
                run("lipo", binary, "-verify_arch", "arm64", "x86_64")
                run("codesign", "--verify", "--all-architectures", binary)
            verify_cli(binary, version)
            name = f"Open_AG_Patcher_{system}_{arch}"
            if system == "Windows":
                windows(binary, version, name)
            else:
                unix(binary, version, name, system, arch)
            print(f"Verified {name} installer payload", flush=True)
        finally:
            os.chdir(OUTPUT.parent)


if __name__ == "__main__":
    main(*sys.argv[1:])
