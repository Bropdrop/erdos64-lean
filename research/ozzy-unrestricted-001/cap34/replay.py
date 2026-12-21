"""Replay two fresh searches and optionally the Zenodo static proof and controls."""
import gzip
from hashlib import md5, sha256
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ARCHIVE = "b522b84b2b3326d156e2f00238f4f1f6290ff87102c419f1399684cd948603de"
PREFIX = "erdos-gyarfas-cubic-bipartite-70-bound-1.0.0/artifact/cap34_static_certificate_v1/"
MANIFEST = "2e65a7e3a8d200df8f0ba80b65f15db421739f8f697cc5ad2a5cc153480f5122"
SOURCE = "src/verify_triangle_certificate_v34.cpp"
PINS = {
    SOURCE: "d4ffc5905d3907e6a34f0ea346ec4d06d60bc814e8785bf3d2ca74a5d5e667c2",
    "certificates/cap34_orbit1.cert.gz": "dbc3b405bff9cadbaf5687e2eb8b6ba033255fc99d23b4bf7f49efc4d6e8b79a",
    "certificates/cap34_orbit2.cert.gz": "f8cd411dc6b26b5a703df811ad53c055d1e7ea75dbca2704a52bf0bbea911bd0",
}
ROWS = {
    # states, attempts, structural, C8, C16, completions, max points, max lines
    33: [(12377, 1417878, 86955, 737586, 580961, 0, 33, 22),
         (126017, 14700719, 858762, 9284478, 4431463, 0, 33, 23)],
    34: [(23143, 2972750, 180011, 1424785, 1344812, 0, 34, 23),
         (202602, 25227209, 1432521, 15207779, 8384308, 0, 34, 24)]
}


def check(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def run(cmd, *, cwd=None, status=0, contains=""):
    result = subprocess.run(cmd, cwd=cwd, text=True, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, timeout=180)
    print(result.stdout.rstrip(), flush=True)
    check(result.returncode == status and contains in result.stdout, f"failed {cmd}")
    return result.stdout


def upstream_zip(archive, dest):
    data = archive.read_bytes()
    check(len(data) == 3539077 and sha256(data).hexdigest() == ARCHIVE, "wrong ZIP")
    check(md5(data, usedforsecurity=False).hexdigest() == "f20ff7c299ccd75968f9eeb96982c8d8",
          "Zenodo MD5 mismatch")
    print("Original ZIP MD5 and SHA-256 matched", flush=True)
    with ZipFile(archive) as z:
        check(z.testzip() is None, "ZIP integrity")
        manifest = z.read(PREFIX+"MANIFEST.sha256")
        check(sha256(manifest).hexdigest() == MANIFEST, "manifest hash")
        (dest/"MANIFEST.sha256").write_bytes(manifest)
        failed = {}
        for row in manifest.decode().splitlines():
            expected, rel = row.split()
            check(not Path(rel).is_absolute() and ".." not in Path(rel).parts, "file path")
            path = dest/rel
            path.parent.mkdir(exist_ok=True)
            raw = z.read(PREFIX+rel)
            path.write_bytes(raw)
            digest = sha256(raw).hexdigest()
            if digest != expected:
                failed[rel] = digest
    check(len(manifest.splitlines()) == 46 and failed == {
        "build/verify_cert_v34": "de9d5c9a73f79235cf812b71dbdca0498f3ac459efb30f85fcdb1dc3cd868367"
    }, "unexpected manifest result")
    # Reproduce the published failure before restoring its expected build
    # preimage in this temporary directory. Neither bundled binary is run.
    cmd = ["bash", "VERIFY_ARTIFACT.sh"]
    run(cmd, cwd=dest, status=1, contains="build/verify_cert_v34: FAILED")
    print("Original manifest 45/46. Restoring only build/verify_cert_v34 in scratch.", flush=True)
    shutil.copyfile(dest/"binaries/verify_cert_v34", dest/"build/verify_cert_v34")
    out = run(cmd, cwd=dest, contains="ARTIFACT VERIFIED")
    check(out.count(": OK") == 46 and out.count("solutions 0") == 2, "upstream totals")
    for i in (1, 2):
        check(f"side=34 orbit={i}" in out, "wrong root")
    return dest/"build/verify_cert_v34"


def audit(binary, cap, *files):
    mode = "replay" if files else "fresh"
    result = run([binary, str(cap), *files])
    expected = []
    for root, row in enumerate(ROWS[cap], 1):
        counts = " ".join(map(str, row[:6]))
        expected.append(f"{mode} cap {cap} orbit {root} counts {counts} maxima {row[6]} {row[7]}")
    check(result.splitlines() == expected, "independent totals")


def negatives(official, binary, files):
    original = files[0].read_bytes()
    changed = files[0].with_name("mutation.bin")
    check(original[60:64] == bytes([8, 1, 2, 3]) and
          original[705:710] == bytes([16, 0, 4, 0, 3]), "mutation offsets")
    # (offset, replacement byte or None, diagnostic in each reader)
    cases = [
        (8, 35, "side size is outside", "wrong parameters"),
        (62, 1, "C8 witness repeats an old block", "invalid or repeated line"),
        (708, 4, "C16 witness repeats an old block", "invalid or repeated line"),
        (72, 0, "unknown certificate record", "decision differs from fresh DFS"),
        (12, original[12] ^ 1, "header counts do not match", "wrong totals"),
        (-17, None, "unexpected end of certificate", "truncated stream"),
        (len(original), 0, "trailing bytes", "excess data"),
    ]
    for i, value, first, second in cases:
        changed.write_bytes(original[:i] if value is None
                            else original[:i]+bytes([value])+original[i+1:])
        print("Mutation at offset", i, flush=True)
        run([official, changed], status=1, contains=first)
        run([binary, "34", changed, files[1]], status=1, contains=second)
    print("Both readers rejected all seven mutations for the expected reasons.")


def main(work):
    binary = work/"audit"
    run(["c++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-Werror", "-pedantic",
         HERE/"audit.cpp", "-o", binary])
    run([binary, "positive"], contains="counts 4 3 0 0 0 1 maxima 7 7")
    for cap in (33, 34):
        audit(binary, cap)
    if len(sys.argv) == 1:
        print("Fresh searches passed. No external certificate requested.")
        return
    check(len(sys.argv) == 2, "usage: replay.py [ORIGINAL_ZIP | PAYLOAD_DIRECTORY]")
    source = Path(sys.argv[1]).resolve()
    if source.is_file():
        official = upstream_zip(source, work)
        source = work
    else:
        official = None
    for rel, digest in PINS.items():
        check(sha256((source/rel).read_bytes()).hexdigest() == digest, rel)
    print("Both compressed streams and verifier source match the pinned manifest.", flush=True)
    if not official:
        official = work/"official"
        run(["c++", "-std=c++17", "-O3", source/SOURCE, "-o", official])
    files = []
    for root in (1, 2):
        name = work/f"{root}.bin"
        with gzip.open(source/f"certificates/cap34_orbit{root}.cert.gz") as inp, name.open("wb") as out:
            shutil.copyfileobj(inp, out)
        with name.open("rb") as inp:
            header = struct.unpack("<8s4B6Q", inp.read(60))
        check(header == (b"EG70TRI1", 34, root, 3, 0, *ROWS[34][root-1][:6]), "bad header")
        print("Raw stream", root, name.stat().st_size, sha256(name.read_bytes()).hexdigest())
        if source != work:
            run([official, name], contains=f"side=34 orbit={root}")
        files.append(name)
    audit(binary, 34, *files)
    negatives(official, binary, files)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        main(Path(tmp))
