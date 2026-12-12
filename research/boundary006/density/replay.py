#!/usr/bin/env python3
"""Replay the extension of the budget-nine insertion certificate."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
PREVIOUS = ROOT.parent.parent / "boundary005" / "general"
# SHA-256 of the earlier archive, followed by SHA-256 of the raw proof stream.
HASHES = {
    11: ("f584bda6ee48805522376619ba90d016bba7b06663f18090f00ed807aa59f983",
         "7143efea5f1d7d68e7f60110b2f0d60929c07d769508d9512a560d7e860142d1"),
    12: ("1768724271a38cf83acc9ec266c4f085e925c7ca85cf5894f3a88cca32415efd",
         "0641742e324fe4389748c0b4e478f8d7526be0547603b8f246dc44e1f595dbdf"),
    13: ("496eed3f1f6aa5be4e84bcd95f8d58547ae50dff6f6e0a241c6a068d7fe6ad94",
         "29a65b55da61a4601e68e4f0cf42211a74542580abf4fc9292f0b1bc253d7367"),
}


def graph_input(h):
    data = (PREVIOUS / "certificate" / f"b9-{h}.json.gz").read_bytes()
    if hashlib.sha256(data).hexdigest() != HASHES[h][0]:
        raise ValueError("wrong insertion archive")
    budget, n, representatives, _ = json.loads(gzip.decompress(data))
    if (budget, n) != (9, h):
        raise ValueError("wrong insertion level")
    lines = []
    for index, adj in enumerate(representatives):
        edges = sorted((v, w) for v, ns in enumerate(adj) for w in ns if v < w)
        fields = [h, index, len(edges)] + [x for edge in edges for x in edge]
        lines.append(" ".join(map(str, fields)) + "\n")
    return "".join(lines).encode("ascii")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extension-only", action="store_true",
                        help="skip the prerequisite insertion replay if separately verified")
    parser.add_argument("--rebuild", action="store_true",
                        help="also regenerate each raw stream and compare byte for byte")
    args = parser.parse_args()
    if not args.extension_only:
        subprocess.run([sys.executable, PREVIOUS / "verify.py"], check=True)
    with TemporaryDirectory() as directory:
        tmp = Path(directory)
        for name in (["verify", "generate"] if args.rebuild else ["verify"]):
            subprocess.run(["g++", "-O3", "-std=c++17", ROOT / f"{name}.cpp",
                            "-o", tmp / name], check=True)
        for h, (_, digest) in HASHES.items():
            graphs = graph_input(h)
            raw = gzip.decompress((ROOT / f"level{h}.gz").read_bytes())
            if hashlib.sha256(raw).hexdigest() != digest:
                raise ValueError("wrong extension stream")
            if args.rebuild:
                rebuilt = subprocess.check_output([tmp / "generate"], input=graphs)
                if raw != rebuilt:
                    raise ValueError("regenerated stream differs")
            proof = tmp / "tree"
            proof.write_bytes(raw)
            print(f"h = {h}, {len(raw)} nodes, sha256 {digest}", flush=True)
            subprocess.run([tmp / "verify", proof], input=graphs, check=True)
    print("PASS density extension for 11, 12 and 13 high vertices")


if __name__ == "__main__":
    main()
