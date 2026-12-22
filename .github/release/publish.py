"""Pin the release to a Git tag and add only missing packages to GitHub."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

FOLDER = Path("packages")
CHECKSUMS = "SHA256SUMS.txt"
# The original Windows instructions read the first line of the manifest.
PACKAGES = [
    "Open_AG_Patcher_Windows.exe",
    "Open_AG_Patcher_Windows_x64.msi",
    *(f"Open_AG_Patcher_{system}_{arch}.{ext}"
      for system, installer, arches in (("macOS", "pkg", ("universal2",)), ("Linux", "deb", ("arm64", "x64")))
      for arch in arches for ext in (installer, "tar.gz")),
]


def resolve(tag):
    if not re.fullmatch(r"v(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)", tag):
        raise ValueError("Only stable tags in the form vX.Y.Z are supported")
    if any(n > limit for n, limit in zip(map(int, tag[1:].split(".")), (255, 255, 65535))):
        raise ValueError("Version exceeds the Windows Installer version limits")

    def commit(ref):
        return subprocess.check_output(["git", "rev-parse", "--verify", ref + "^{commit}"],
                                       text=True).strip()

    sha = commit(f"refs/tags/{tag}")
    if os.environ.get("GITHUB_EVENT_NAME") == "push" and sha != commit("HEAD"):
        raise ValueError("The tag no longer points to the pushed commit")
    return sha


def gh(*args):
    return subprocess.check_output(["gh", *args, "--repo", os.environ["GITHUB_REPOSITORY"]],
                                   text=True, stderr=subprocess.PIPE)


def release(tag):
    try:
        result = gh("release", "view", tag, "--json", "tagName,isDraft,assets,url")
    except subprocess.CalledProcessError as exc:
        if "release not found" in exc.stderr.lower():
            return None
        raise
    data = json.loads(result)
    if data["tagName"] != tag:
        raise ValueError("Unexpected GitHub release")
    return data


def sha256(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def assets(data):
    hashes = {}
    for asset in data["assets"]:
        name = asset["name"]
        if name not in PACKAGES and name != CHECKSUMS:
            continue
        digest = asset.get("digest") or ""
        if asset["state"] != "uploaded" or not asset["size"] or not re.fullmatch(r"sha256:[0-9a-f]{64}", digest):
            raise ValueError(f"Missing or incomplete GitHub asset digest for {name}")
        hashes[name] = digest.split(":")[1]
    return hashes


def publish(tag):
    if {file.name for file in FOLDER.iterdir()} != set(PACKAGES):
        raise ValueError(f"Expected exactly these artifacts: {PACKAGES}")
    for file in FOLDER.iterdir():
        if file.is_symlink() or not file.is_file() or not file.stat().st_size:
            raise ValueError(f"Invalid package: {file}")
    current = release(tag)
    if current is None:
        gh("release", "create", tag, "--verify-tag", "--draft", "--generate-notes",
           "--title", f"Open AG Patcher {tag}", "--notes",
           "Windows x64 · macOS Apple Silicon / Intel · Linux ARM64 / x64\n\n"
           "Installers and portable builds are listed below. Verify downloads with "
           "`SHA256SUMS.txt`. Windows packages are unsigned and macOS builds are not notarized.")
        current = release(tag)
    # One-file executables and native installers may differ across rebuilds.
    # Retain previously published bytes, including the original v1.4.0 EXE.
    previous = assets(current)
    missing = [name for name in PACKAGES if name not in previous]
    if missing:
        gh("release", "upload", tag, *(str(FOLDER / name) for name in missing))
    expected = {name: previous[name] if name in previous else sha256(FOLDER / name)
                for name in PACKAGES}
    uploaded = assets(release(tag))
    if any(uploaded.get(name) != digest for name, digest in expected.items()):
        raise RuntimeError("The release assets do not match the expected SHA-256 hashes")
    sums = FOLDER / CHECKSUMS
    sums.write_text("".join(f"{value}  {name}\n" for name, value in expected.items()),
                    encoding="ascii", newline="\n")
    if uploaded.get(CHECKSUMS) != sha256(sums):
        gh("release", "upload", tag, str(sums), "--clobber")
    if assets(release(tag)) != {**expected, CHECKSUMS: sha256(sums)}:
        raise RuntimeError("Release verification failed")
    if current["isDraft"]:
        gh("release", "edit", tag, "--draft=false")
    final = release(tag)
    if final["isDraft"] or assets(final) != {**expected, CHECKSUMS: sha256(sums)}:
        raise RuntimeError("Release has not been published correctly")
    print(f"Verified {len(PACKAGES)} downloads and {CHECKSUMS} at {final['url']}")


if __name__ == "__main__":
    version_tag = os.environ["RELEASE_TAG"]
    source_commit = resolve(version_tag)
    print(f"{version_tag} -> {source_commit}", flush=True)
    if sys.argv[1] == "resolve":
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
            print(f"commit={source_commit}", file=output)
    elif sys.argv[1] == "publish" and source_commit == os.environ["SOURCE_COMMIT"]:
        try:
            publish(version_tag)
        except subprocess.CalledProcessError as err:
            print(err.stderr, file=sys.stderr)
            raise
    else:
        raise ValueError("Invalid action or the tag moved during the build")
