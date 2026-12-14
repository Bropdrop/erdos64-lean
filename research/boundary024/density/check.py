"""Replay the exhaustive contact calculation and verify the sharp control."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


def main():
    root = Path(__file__).resolve().parent
    with TemporaryDirectory() as tmp:
        binary = Path(tmp) / "contacts"
        subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3",
                        "-Wall", "-Wextra", "-pedantic", str(root / "check.cpp"),
                        "-o", str(binary)], check=True)
        counts = subprocess.check_output([str(binary)], text=True)
    print(counts, end="", flush=True)
    if counts != (root / "counts.txt").read_text():
        raise ValueError("contact census mismatch")
    subprocess.run([sys.executable, str(root / "control.py")], check=True)


if __name__ == "__main__":
    main()
