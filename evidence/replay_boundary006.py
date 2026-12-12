#!/usr/bin/env python3
"""Replay contraction controls and the degree-count extension."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
PACKET = ROOT / 'research/boundary006'


def hashes():
    paths = [Path(__file__).resolve(), *PACKET.rglob('*'),
             *(ROOT / 'research/boundary005/general').rglob('*')]
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(paths) if p.is_file() and '__pycache__' not in p.parts}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output', type=Path, default=ROOT / 'verification/current/boundary006.json')
    ap.add_argument('--rebuild', action='store_true', help='regenerate both certificates and compare')
    args = ap.parse_args()
    report = dict(passed=False, lean_checked=False, rebuild=args.rebuild,
                  source_sha256=hashes(), commands=[],
                  scope='Density extension and matching controls. Ring tests are arithmetic only.')
    args.output.parent.mkdir(parents=True, exist_ok=True)

    def run(script, *options, cwd=ROOT):
        path = str(PACKET.relative_to(ROOT) / script) if cwd == ROOT else script
        cmd = ['python3', path, *options]
        env = os.environ.copy()
        env.pop('PYTHONOPTIMIZE', None)
        start = time.monotonic()
        process = subprocess.run(cmd, cwd=cwd, env=env, text=True,
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        report['commands'].append(dict(argv=cmd, exit_code=process.returncode,
            cwd='repo' if cwd == ROOT else 'temporary copy of matching/',
            seconds=round(time.monotonic()-start, 3), log=process.stdout))
        print(*cmd, 'exit', process.returncode, flush=True)
        if process.returncode:
            print(process.stdout[-4000:])
            raise SystemExit(process.returncode)

    try:
        run('matching/verify.py')
        run('matching/escape.py')
        run('global/ring.py')
        if args.rebuild:
            with tempfile.TemporaryDirectory() as tmp:
                dest = Path(tmp)
                for name in ['generate.py', 'g34.json']:
                    shutil.copy(PACKET / 'matching' / name, dest)
                run('generate.py', cwd=dest)
                if (dest/'matching.txt').read_bytes() != (PACKET/'matching/matching.txt').read_bytes():
                    raise ValueError('matching stream differs')
        run('density/replay.py', *(['--rebuild'] if args.rebuild else []))
        if hashes() != report['source_sha256']:
            raise ValueError('inputs changed during verification')
        report['passed'] = True
    finally:
        args.output.write_text(json.dumps(report, indent=2) + '\n')


if __name__ == '__main__':
    main()
