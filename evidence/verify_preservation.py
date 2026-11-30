#!/usr/bin/env python3
"""Check preserved artifacts without rebuilding or changing their historical records."""

import hashlib
import json
from pathlib import Path
import zipfile


ROOT = Path(__file__).resolve().parents[1]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def verify():
    manifest = json.loads((ROOT / "evidence/ARTIFACTS.json").read_text())
    archives = {}
    for name, record in manifest["archives"].items():
        path = ROOT / record["path"]
        packed = path.read_bytes()
        assert len(packed) == record["bytes"], path
        assert digest(packed) == record["sha256"], path
        with zipfile.ZipFile(path) as archive:
            assert archive.testzip() is None, path
            prefix = record["source_top_level"] + "/"
            members = {
                item.filename[len(prefix):]: archive.read(item.filename)
                for item in archive.infolist()
                if not item.is_dir() and item.filename.startswith(prefix)
            }
            assert len(members) == len(archive.infolist()), path
        assert set(members) == set(record["members"]), path
        for relative, expected in record["members"].items():
            data = members[relative]
            assert len(data) == expected["bytes"], (name, relative)
            assert digest(data) == expected["sha256"], (name, relative)
        archives[name] = members

    for relative, expected in manifest["files"].items():
        data = (ROOT / relative).read_bytes()
        assert len(data) == expected["bytes"], relative
        assert digest(data) == expected["sha256"], relative

    legacy = archives["legacy003"]
    audit = json.loads(legacy["audit.json"])
    assert audit["status"] == "passed"
    for key in ["source_sha256", "input_sha256", "metadata_sha256"]:
        for relative, expected in audit[key].items():
            assert digest(legacy[relative]) == expected, (key, relative)
    for command in audit["commands"]:
        assert command["exit_code"] == 0, command["step"]
        assert digest(legacy[command["log"]]) == command["log_sha256"], command["step"]
    allowed = set(audit["allowed_foundational_axioms"])
    assert allowed == {"propext", "Classical.choice", "Quot.sound"}
    assert len(audit["declarations"]) == audit["audited_declaration_count"] == 614
    for name, record in audit["declarations"].items():
        assert set(record["axioms"]) <= allowed, name
    assert json.loads(legacy["PROOF_STATUS.json"])["full_erdos64_solution"] is False

    boundary = archives["boundary004"]
    for relative, expected in json.loads(boundary["SHA256SUMS.json"]).items():
        assert digest(boundary[relative]) == expected, relative
        assert (ROOT / "research/boundary004" / relative).read_bytes() == boundary[relative]
    replay = json.loads(boundary["REPLAY_RESULT.json"])
    assert replay["passed"] and replay["lean_checked"] is False
    assert len(replay["checks"]) == 10
    return {
        "passed": True,
        "preserved_file_count": len(manifest["files"]),
        "original_archive_members": sum(len(x) for x in archives.values()),
        "legacy003_archived_audit_hashes_match": True,
        "boundary004_frozen_evidence_hashes_match": True,
        "fresh_lean_verification_performed": False,
        "scope": "Archive integrity and consistency of recorded historical evidence only.",
    }


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
