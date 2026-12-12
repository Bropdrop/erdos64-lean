#!/usr/bin/env python3
"""Rebuild and check the twin-reduced cap-36 triangle-root certificates."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[1] / "boundary004" / "cap35_attack" / "src"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def patched(kind, cap):
    # Source and MIT notices are preserved in boundary004/cap35_attack.
    src = SRC / f"{kind}_triangle_certificate_cap35.cpp"
    text = src.read_text()
    generate = kind == "generate"
    a = "kSide <= 35" if generate else "kMaximumSide = 35"
    text = text.replace(a, a.replace("35", str(cap))).replace(
        "between 7 and 35", f"between 7 and {cap}")
    text = text.replace("'E', 'G', '7', '0'", "'T', 'W', 'I', 'N'").replace(
        "EG70TRI1", "TWINTRI1")
    # The first member of each class survives, since candidates arrive in order.
    if generate:
        test = """if (degree_[q] == 1) {
                    for (int a : possible) {
                        if (degree_[a] == 1 && incident_[a][0] == incident_[q][0])
                            twin = true;
                    }
                }"""
    else:
        test = """for (int a : possible) {
                    if (degree_[a] == 1 && degree_[q] == 1 && paired_[a][q])
                        twin = true;
                }"""
    needle = "possible.push_back(q);"
    if text.count(needle) != 1:
        raise ValueError("unexpected upstream source")
    return text.replace(needle, f"""if (q <= last_q) continue;
                bool twin = false;
                {test}
                if (!twin) possible.push_back(q);""")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="also regenerate both trees")
    parser.add_argument("--record", action="store_true", help="record a fresh build and replay")
    args = parser.parse_args()
    receipt = HERE / "cap36.json"
    report = {"cap": 36, "lean_checked": False, "commands": [], "raw_sha256": {},
              "sha256": {"replay36.py": digest(HERE / "replay36.py")}}

    def run(command):
        argv = list(map(str, command))
        print(*argv, flush=True)
        proc = subprocess.run(argv, check=True, text=True, stdout=subprocess.PIPE)
        print(proc.stdout, end="", flush=True)
        report["commands"].append({"argv": argv, "exit_code": proc.returncode,
                                   "stdout": proc.stdout})
        return proc.stdout

    with tempfile.TemporaryDirectory() as raw:
        tmp = Path(raw)
        run(["c++", "--version"])
        for kind in ("generate", "verify"):
            cpp = tmp / (kind + ".cpp")
            original = SRC / f"{kind}_triangle_certificate_cap35.cpp"
            report["sha256"][original.name] = digest(original)
            cpp.write_text(patched(kind, 36))
            report["sha256"][cpp.name] = digest(cpp)
            if kind == "verify" or args.rebuild or args.record:
                run(["c++", "-std=c++17", "-O3", "-DSIDE=36", cpp, "-o", tmp / kind])
        for root in ("1", "2"):
            artifact = HERE / f"cap36-root{root}.gz"
            cert = tmp / "cert"
            with gzip.open(artifact, "rb") as src, cert.open("wb") as sink:
                shutil.copyfileobj(src, sink)
            report["sha256"][artifact.name] = digest(artifact)
            report["raw_sha256"][root] = digest(cert)
            if args.rebuild or args.record:
                run([tmp / "generate", cert, root])
                if digest(cert) != report["raw_sha256"][root]:
                    raise ValueError("regenerated stream mismatch")
            output = run([tmp / "verify", cert])
            if output.splitlines()[0] != f"VERIFIED TWINTRI1-UNIVERSAL side=36 orbit={root}":
                raise ValueError("wrong cap or root")
    if args.record:
        receipt.write_text(json.dumps(report, indent=2) + "\n")
    else:
        expected = json.loads(receipt.read_text())
        for key in ("sha256", "raw_sha256"):
            if report[key] != expected[key]:
                raise ValueError(f"mismatched {key}")


if __name__ == "__main__":
    main()
