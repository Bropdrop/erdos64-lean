#!/usr/bin/env python3
"""Install the pinned Linux x86-64 Lean release after verifying its digest."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import tempfile

VERSION = "4.35.0"
ARCHIVE = f"lean-{VERSION}-linux.tar.zst"
URL = f"https://github.com/leanprover/lean4/releases/download/v{VERSION}/{ARCHIVE}"
SHA256 = "7289597a44543246c9227b8cae501767e095ce17f6d448b95fc4a8dc97268f6d"


def digest(path):
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path,
                        default=Path(tempfile.gettempdir()) / "erdos64-toolchains")
    args = parser.parse_args()
    if platform.system() != "Linux" or platform.machine() not in {"x86_64", "AMD64"}:
        parser.error("This helper is for Linux x86-64; elsewhere install the pinned lean-toolchain using elan.")
    directory = args.directory.resolve()
    directory.mkdir(parents=True, exist_ok=True)
    archive = directory / ARCHIVE
    if not archive.exists() or digest(archive) != SHA256:
        subprocess.run(["curl", "--fail", "--location", "--silent", "--show-error",
                        "--retry", "2", URL, "--output", str(archive)], check=True)
    actual = digest(archive)
    if actual != SHA256:
        raise SystemExit(f"Lean archive digest mismatch: {actual}")
    installation = directory / f"lean-{VERSION}-linux"
    subprocess.run(["tar", "--zstd", "-xf", str(archive), "-C", str(directory)], check=True)
    result = subprocess.run([str(installation / "bin/lean"), "--version"],
                            check=True, capture_output=True, text=True)
    if "GITHUB_PATH" in os.environ:
        with open(os.environ["GITHUB_PATH"], "a", encoding="utf-8") as stream:
            stream.write(str(installation / "bin") + "\n")
    print(json.dumps({"lean": result.stdout.strip(), "archive_sha256": actual,
                      "bin_directory": str(installation / "bin")}, indent=2))


if __name__ == "__main__":
    main()
