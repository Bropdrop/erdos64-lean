#!/usr/bin/env python3
"""Run Lean's sandboxed statement comparator and both bundled external kernels."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def mountpoint_fixture():
    """Supply /run/user on minimal Linux hosts without changing the host."""
    bwrap = shutil.which("bwrap")
    if sys.platform != "linux" or not bwrap or Path("/run/user").exists():
        return []
    # Lean mounts tmpfs on /run/user after making the root read-only. Give
    # it the missing mount point in an outer namespace. Lake still invokes
    # its own sandbox as usual for resolution, builds, exports and kernels.
    lake_dir = ROOT / ".lake"
    lake_dir.mkdir(exist_ok=True)
    tmp = tempfile.gettempdir()
    return [bwrap, "--ro-bind", "/", "/", "--dev", "/dev", "--proc", "/proc",
            "--bind", str(lake_dir), str(lake_dir), "--bind", tmp, tmp,
            "--tmpfs", "/run", "--dir", "/run/user", "--unshare-user",
            "--die-with-parent", "--new-session", "--"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", choices=("abelian", "affine", "contraction", "paths", "residual", "transfer", "pentagon", "route", "parity", "descent", "contact", "turn", "barrier", "fan", "exit", "switch", "selection", "joins", "residues", "marks", "return", "identity", "series", "spacing", "sumset", "chain", "bridge", "crossing", "collapse", "placement", "boundary", "cap", "block", "passage", "circuit", "exterior", "shifted", "minor", "terminal", "links", "rim"), default="abelian",
                        help="independent statement and solution to compare (default: abelian)")
    parser.add_argument("--output", type=Path, default=ROOT / "verification/current")
    args = parser.parse_args()
    lake, lean = shutil.which("lake"), shutil.which("lean")
    if not lake or not lean:
        parser.error("The pinned Lean and Lake executables must be on PATH.")
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    prefix = Path(subprocess.check_output([lean, "--print-prefix"], text=True).strip())
    kernels = {"nanoda": prefix / "bin/nanoda_bin", "con-ron": prefix / "bin/con-ron"}
    for name, path in kernels.items():
        if not path.is_file():
            parser.error(f"Missing bundled {name} executable: {path}")
    stem = "comparator" if args.target == "abelian" else f"{args.target}-comparator"
    config_path = ROOT / f"{stem}.json"
    config = json.loads(config_path.read_text())
    if "external_kernels" in config:
        parser.error(f"Portable {config_path.name} must not specify machine-local external kernels.")
    source_files = sorted(list(ROOT.glob("*.lean")) + list((ROOT / "Erdos64").rglob("*.lean")))
    source_files += [ROOT / name for name in
                     ["comparator.json", "affine-comparator.json", "contraction-comparator.json", "paths-comparator.json",
                      "residual-comparator.json", "transfer-comparator.json", "pentagon-comparator.json",
                      "route-comparator.json", "parity-comparator.json", "descent-comparator.json",
                      "contact-comparator.json", "turn-comparator.json", "barrier-comparator.json", "fan-comparator.json",
                      "exit-comparator.json", "switch-comparator.json", "selection-comparator.json", "joins-comparator.json",
                      "residues-comparator.json", "marks-comparator.json", "return-comparator.json", "identity-comparator.json",
                      "series-comparator.json", "spacing-comparator.json", "sumset-comparator.json", "chain-comparator.json", "bridge-comparator.json",
                      "crossing-comparator.json", "collapse-comparator.json", "placement-comparator.json", "boundary-comparator.json", "cap-comparator.json", "block-comparator.json", "passage-comparator.json", "circuit-comparator.json", "exterior-comparator.json", "shifted-comparator.json", "minor-comparator.json", "terminal-comparator.json", "links-comparator.json", "rim-comparator.json",
                      "formalization.yaml", "lean-toolchain", "lakefile.toml", "lake-manifest.json"]]
    source_hashes = {str(p.relative_to(ROOT)): digest(p) for p in source_files}
    config["external_kernels"] = {name: [str(path)] for name, path in kernels.items()}
    started = time.monotonic()
    log_path = output / f"{stem}.log"
    with tempfile.TemporaryDirectory(prefix="erdos64-comparator-") as directory:
        runtime_config = Path(directory) / "comparator.json"
        runtime_config.write_text(json.dumps(config, indent=2) + "\n")
        command = mountpoint_fixture() + [lake, "comparator", "--config", str(runtime_config)]
        with log_path.open("w") as log:
            completed = subprocess.run(command, cwd=ROOT, stdout=log, stderr=subprocess.STDOUT)
    changed = [str(p.relative_to(ROOT)) for p in source_files
               if digest(p) != source_hashes[str(p.relative_to(ROOT))]]
    report = {
        "target": args.target,
        "configuration": config_path.name,
        "challenge_module": config["challenge_module"],
        "solution_module": config["solution_module"],
        "permitted_axioms": config["permitted_axioms"],
        "passed": completed.returncode == 0 and not changed,
        "exit_code": completed.returncode,
        "elapsed_seconds": round(time.monotonic() - started, 3),
        "command": command,
        "sandbox_enabled": True,
        "external_kernel_sha256": {name: digest(path) for name, path in kernels.items()},
        "theorem_names": config["theorem_names"],
        "definition_names": config["definition_names"],
        "source_hashes": source_hashes,
        "sources_changed_during_check": changed,
        "log_sha256": digest(log_path),
        "scope": "Exact independent statement, concrete definitions, allowed axioms, and proof checking; not a registration or mathematical novelty claim.",
    }
    (output / f"{stem}-result.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({k: v for k, v in report.items()
                      if k not in {"source_hashes", "external_kernel_sha256"}}, indent=2))
    if not report["passed"]:
        print(log_path.read_text()[-20000:])
        raise SystemExit(completed.returncode or 1)


if __name__ == "__main__":
    main()
