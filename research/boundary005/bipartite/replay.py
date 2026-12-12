#!/usr/bin/env python3
"""Check all three packing certificates, regenerating missing streams by root."""
import argparse
import hashlib
import json
import lzma
from pathlib import Path
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
SOURCES = ("generate.cpp", "verify.cpp", "replay.py")


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cap", type=int, default=56, choices=(56, 64))
    parser.add_argument("--checkpoint", type=Path,
                        help="reuse or retain raw certificate files in this directory")
    parser.add_argument("--rebuild", action="store_true",
                        help="ignore stored compressed and raw streams")
    parser.add_argument("--record", action="store_true",
                        help="write the receipt, also store cap-56 streams compressed")
    args = parser.parse_args()
    receipt = HERE / f"cap{args.cap}.json"
    expected = None if args.record else json.loads(receipt.read_text())
    result = {"cap": args.cap, "lean_checked": False, "commands": [], "roots": {},
              "sha256": {name: digest(HERE / name) for name in SOURCES}}

    def run(command):
        argv = list(map(str, command))
        print(*argv, flush=True)
        process = subprocess.run(argv, check=True, text=True, stdout=subprocess.PIPE)
        print(process.stdout, end="", flush=True)
        result["commands"].append({"argv": argv, "exit_code": process.returncode,
                                   "stdout": process.stdout})
        return process.stdout.strip()

    with tempfile.TemporaryDirectory() as raw:
        tmp = Path(raw)
        work = args.checkpoint.resolve() if args.checkpoint else tmp
        work.mkdir(parents=True, exist_ok=True)
        run(["c++", "--version"])
        for kind in ("generate", "verify"):
            run(["c++", "-std=c++17", "-O3", "-Wall", "-Wextra",
                 HERE / (kind + ".cpp"), "-o", tmp / kind])
        for root in ("1", "2", "3"):
            name = f"packed{args.cap}-root{root}.bin"
            archive, cert = HERE / (name + ".xz"), work / name
            if args.rebuild or not cert.exists():
                pending = cert.with_suffix(".partial")
                if archive.exists() and not args.rebuild:
                    with lzma.open(archive) as source, pending.open("wb") as sink:
                        shutil.copyfileobj(source, sink)
                else:
                    run([tmp / "generate", args.cap, root, pending])
                pending.replace(cert)
            checked = run([tmp / "verify", args.cap, root, cert])
            data = {"sha256": digest(cert), "bytes": cert.stat().st_size, "checked": checked}
            if expected is not None and data != expected["roots"][root]:
                raise SystemExit(f"root {root} differs from receipt")
            result["roots"][root] = data
            if args.record and args.cap == 56:
                with cert.open("rb") as source, lzma.open(archive, "wb", preset=3) as sink:
                    shutil.copyfileobj(source, sink)
                result["sha256"][archive.name] = digest(archive)
        if args.record:
            receipt.write_text(json.dumps(result, indent=2) + "\n")
        elif any(digest(HERE / k) != v for k, v in expected["sha256"].items()):
            raise SystemExit("source or archive hash differs from receipt")
    print(f"All packing certificates verified at cap {args.cap}.")


if __name__ == "__main__":
    main()
