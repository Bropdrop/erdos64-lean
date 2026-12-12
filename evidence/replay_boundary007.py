#!/usr/bin/env python3
"""Replay two path controls and the three-terminal packing certificates."""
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
PACKET = ROOT / 'research/boundary007'


def hashes():
    paths = [Path(__file__).resolve(), *(PACKET / 'controls').rglob('*'),
             *(PACKET / 'finite').rglob('*')]
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(paths) if p.is_file() and '__pycache__' not in p.parts}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output', type=Path, default=ROOT / 'verification/current/boundary007.json')
    ap.add_argument('--full', action='store_true', help='also generate and check cap 44')
    ap.add_argument('--checkpoint', type=Path, help='reuse checked or generate missing cap 44 streams')
    args = ap.parse_args()
    report = dict(passed=False, lean_checked=False, full=args.full,
                  source_sha256=hashes(), commands=[],
                  scope='Pair paths on H15 and F3, packing roots and spectral integer bounds. Written reductions are separate.')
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
            cwd='repo' if cwd == ROOT else 'temporary copy of controls/',
            seconds=round(time.monotonic()-start, 3), log=process.stdout))
        print(*cmd, 'exit', process.returncode, flush=True)
        if process.returncode:
            print(process.stdout[-4000:])
            raise SystemExit(process.returncode)

    try:
        run('controls/verify.py')
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)
            shutil.copy(PACKET / 'controls/generate.py', dest)
            run('generate.py', cwd=dest)
            if (dest/'paths.txt').read_bytes() != (PACKET/'controls/paths.txt').read_bytes():
                raise ValueError('path stream differs')
        run('finite/replay.py')
        if args.full:
            options = ['--checkpoint', str(args.checkpoint.resolve())] if args.checkpoint else []
            run('finite/replay.py', '--cap', '44', *options)
        if hashes() != report['source_sha256']:
            raise ValueError('inputs changed during verification')
        report['passed'] = True
    finally:
        args.output.write_text(json.dumps(report, indent=2) + '\n')


if __name__ == '__main__':
    main()
