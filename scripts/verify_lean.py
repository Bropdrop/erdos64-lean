#!/usr/bin/env python3
"""Rebuild the active Lean project and replay its declaration dependency audit."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import time

ROOT = Path(__file__).resolve().parents[1]


def sources():
    files = list(ROOT.glob("*.lean"))
    files += list((ROOT / "Erdos64").rglob("*.lean"))
    return sorted(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch-cache", action="store_true")
    parser.add_argument("--output", type=Path, default=ROOT / "verification/current")
    args = parser.parse_args()
    lake = shutil.which("lake")
    if not lake:
        parser.error("lake is unavailable; install lean-toolchain with elan or use scripts/bootstrap_lean.py")
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    source_files = sources()
    # Every substantive proof file must be visible to the audit, including
    # its private declarations. The root index and solution files only import
    # other modules, and the independent challenges are never proof inputs.
    wrappers = {"Audit", "Erdos64", "Challenge", "Solution", "AffineChallenge", "AffineSolution",
                "ContractionChallenge", "ContractionSolution", "PathChallenge", "PathSolution",
                "ResidualChallenge", "ResidualSolution", "TransferChallenge", "TransferSolution",
                "PentagonChallenge", "PentagonSolution", "RouteChallenge", "RouteSolution",
                "ParityChallenge", "ParitySolution", "DescentChallenge", "DescentSolution",
                "ContactChallenge", "ContactSolution", "TurnChallenge", "TurnSolution",
                "BarrierChallenge", "BarrierSolution", "FanChallenge", "FanSolution", "ExitChallenge", "ExitSolution", "SwitchChallenge", "SwitchSolution",
                "SelectionChallenge", "SelectionSolution", "JoinsChallenge", "JoinsSolution",
                "ResiduesChallenge", "ResiduesSolution", "MarksChallenge", "MarksSolution",
                "ReturnChallenge", "ReturnSolution", "IdentityChallenge", "IdentitySolution",
                "SeriesChallenge", "SeriesSolution", "SpacingChallenge", "SpacingSolution", "SumsetChallenge", "SumsetSolution", "ChainChallenge", "ChainSolution", "BridgeChallenge", "BridgeSolution",
                "CrossingChallenge", "CrossingSolution", "CollapseChallenge", "CollapseSolution", "PlacementChallenge", "PlacementSolution", "BoundaryChallenge", "BoundarySolution",
                "CapChallenge", "CapSolution", "BlockChallenge", "BlockSolution", "PassageScaleChallenge", "PassageScaleSolution", "CircuitCostsChallenge", "CircuitCostsSolution", "ExteriorTestChallenge", "ExteriorTestSolution", "ShiftedCyclesChallenge", "ShiftedCyclesSolution", "MinorLengthsChallenge", "MinorLengthsSolution", "TerminalPackingChallenge", "TerminalPackingSolution", "LinkPackingChallenge", "LinkPackingSolution", "RimPackingChallenge", "RimPackingSolution"}
    audit_text = (ROOT / "Audit.lean").read_text()
    owned = set(re.findall(r"`([A-Za-z0-9_.]+)", audit_text.split("let owned :")[1].split("let allowed")[0]))
    imports_all = set(re.findall(r"(?m)^import all ([A-Za-z0-9_.]+)$", audit_text))
    proof_modules = {".".join(p.relative_to(ROOT).with_suffix("").parts)
                     for p in source_files} - wrappers
    if proof_modules != owned or not owned <= imports_all:
        raise SystemExit(f"Audit module mismatch: {sorted((proof_modules ^ owned) | (owned - imports_all))}")
    for file in source_files:
        text = file.read_text()
        if not re.search(r"(?m)^module\s*$", text):
            raise SystemExit(f"Missing module header: {file.relative_to(ROOT)}")
        if len(text.splitlines()) > 10000:
            raise SystemExit(f"Source exceeds 10,000 lines: {file.relative_to(ROOT)}")
    source_hashes = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                     for p in source_files + [ROOT / "lean-toolchain", ROOT / "lakefile.toml",
                                             ROOT / "lake-manifest.json", ROOT / "comparator.json",
                                             ROOT / "affine-comparator.json", ROOT / "contraction-comparator.json",
                                             ROOT / "paths-comparator.json", ROOT / "residual-comparator.json",
                                             ROOT / "transfer-comparator.json", ROOT / "pentagon-comparator.json",
                                             ROOT / "route-comparator.json", ROOT / "parity-comparator.json",
                                             ROOT / "descent-comparator.json", ROOT / "contact-comparator.json",
                                             ROOT / "turn-comparator.json", ROOT / "barrier-comparator.json",
                                             ROOT / "fan-comparator.json",
                                             ROOT / "exit-comparator.json", ROOT / "switch-comparator.json",
                                             ROOT / "selection-comparator.json",
                                             ROOT / "joins-comparator.json",
                                             ROOT / "residues-comparator.json", ROOT / "marks-comparator.json",
                                             ROOT / "return-comparator.json", ROOT / "identity-comparator.json",
                                             ROOT / "series-comparator.json",
                                             ROOT / "spacing-comparator.json",
                                             ROOT / "sumset-comparator.json",
                                             ROOT / "chain-comparator.json",
                                             ROOT / "bridge-comparator.json",
                                             ROOT / "crossing-comparator.json",
                                             ROOT / "collapse-comparator.json",
                                             ROOT / "placement-comparator.json",
                                             ROOT / "boundary-comparator.json", ROOT / "cap-comparator.json",
                                             ROOT / "block-comparator.json",
                                             ROOT / "passage-comparator.json",
                                             ROOT / "circuit-comparator.json",
                                             ROOT / "exterior-comparator.json",
                                             ROOT / "shifted-comparator.json",
                                             ROOT / "minor-comparator.json",
                                             ROOT / "terminal-comparator.json",
                                             ROOT / "links-comparator.json",
                                             ROOT / "rim-comparator.json",
                                             ROOT / "formalization.yaml"]}
    commands = []

    def run(label, command):
        started = time.monotonic()
        path = output / f"{label}.log"
        with path.open("w") as log:
            result = subprocess.run(command, cwd=ROOT, stdout=log, stderr=subprocess.STDOUT)
        text = path.read_text()
        commands.append({"label": label, "command": command, "exit_code": result.returncode,
                         "elapsed_seconds": round(time.monotonic() - started, 3),
                         "log_sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        print(f"{label}: exit {result.returncode}", flush=True)
        if result.returncode:
            print(text[-20000:])
            (output / "result.json").write_text(json.dumps({"passed": False,
                "source_hashes": source_hashes, "commands": commands}, indent=2) + "\n")
            raise SystemExit(result.returncode)
        return text

    if args.fetch_cache:
        imports = set()
        for file in source_files:
            imports.update(re.findall(r"(?m)^(?:public )?import (Mathlib\.[A-Za-z0-9_.]+)\s*$",
                                      file.read_text()))
        run("mathlib-cache", [lake, "exe", "cache", "get", *sorted(imports)])
    version = run("lean-version", [lake, "env", "lean", "--version"]).strip()
    run("lake-build", [lake, "build"])
    audit = run("axiom-audit", [lake, "env", "lean", "Audit.lean"])
    match = re.search(r"AUDIT_DECLARATIONS\|(\d+)", audit)
    if not match or int(match.group(1)) == 0:
        raise SystemExit("Audit did not report its checked declarations")
    for relative, digest in source_hashes.items():
        if hashlib.sha256((ROOT / relative).read_bytes()).hexdigest() != digest:
            raise SystemExit(f"Source changed during verification: {relative}")
    result = {"passed": True, "lean_version": version,
              "audited_declarations": int(match.group(1)),
              "proof_modules": sorted(proof_modules),
              "allowed_axioms": ["propext", "Classical.choice", "Quot.sound"],
              "source_hashes": source_hashes, "commands": commands,
              "scope": "Audit checks axiom dependencies; inspect theorem signatures for explicit assumptions.",
              "full_erdos64_solution": False}
    (output / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k not in {"source_hashes", "commands"}}, indent=2))


if __name__ == "__main__":
    main()
