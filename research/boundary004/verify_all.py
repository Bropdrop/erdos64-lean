#!/usr/bin/env python3
"""Portable replay of the released evidence. Python3 and a C++17 compiler only.

This checks finite data and symbolic identities. The written proofs and their
published cage/matching dependencies remain part of the mathematical argument.
"""
import concurrent.futures
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parent

def run_script(relative):
    p=subprocess.run([sys.executable,str(ROOT/relative)],cwd=ROOT,text=True,capture_output=True)
    assert p.returncode==0,(relative,p.stdout,p.stderr)
    return dict(check=relative,passed=True,stdout=p.stdout,stderr=p.stderr)

def main():
    manifest=ROOT/'SHA256SUMS.json'
    if manifest.exists():
        for rel,digest in json.loads(manifest.read_text()).items():
            assert hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()==digest,rel
    report=json.loads((ROOT/'cap35_attack/report.json').read_text())
    assert report['passed'] and report['cap']==35
    results=[]
    with tempfile.TemporaryDirectory(prefix='erdos64-verify-') as tmp:
        binary=Path(tmp)/'checker'
        source=ROOT/'cap35_attack/src/verify_triangle_certificate_cap35.cpp'
        build=subprocess.run(['c++','-O3','-std=c++17',str(source),'-o',str(binary)],
                             capture_output=True,text=True)
        assert build.returncode==0,build.stderr
        def check_stream(row):
            orbit=row['orbit'];path=ROOT/f'cap35_attack/cap35_orbit{orbit}.cert.gz'
            packed=path.read_bytes()
            assert hashlib.sha256(packed).hexdigest()==row['compressed_sha256']
            data=gzip.decompress(packed)
            assert len(data)==row['uncompressed_bytes']
            assert hashlib.sha256(data).hexdigest()==row['uncompressed_sha256']
            p=subprocess.run([str(binary),'-'],input=data,capture_output=True)
            assert p.returncode==0,p.stderr.decode()
            text=p.stdout.decode()
            assert f'side=35 orbit={orbit}' in text
            counts={}
            for line in text.splitlines():
                parts=line.split()
                if len(parts)==2 and parts[0] in row['counts']:counts[parts[0]]=int(parts[1])
            assert counts==row['counts'] and counts['solutions']==0
            return dict(check=f'cap35 orbit{orbit}',passed=True,counts=counts)
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            results.extend(pool.map(check_stream,report['results']))
    scripts=['verify_subdivisions.py','cages/verify_cages.py',
             'covers/verify_affine_all_fields.py','covers/verify_affine_k4_13.py',
             'covers/weighted_k33_control.py','gadgets/interval_certificate.py',
             'critique/cubic_cover_projection.py','critique/eight_sheet_projection.py']
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        results.extend(pool.map(run_script,scripts))
    result=dict(passed=True,checks=results,lean_checked=False,
                scope='Finite and symbolic evidence replay; see complete written proofs for universal conclusions.')
    (ROOT/'REPLAY_RESULT.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(passed=True,checks=[r['check'] for r in results],lean_checked=False),indent=2))

if __name__=='__main__':main()
