"""Recompute and independently read the packing streams with controls."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
from subprocess import run
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("enable assertions")
here = Path(__file__).resolve().parent
packet = here.parents[1] / "boundary005/bipartite"
cxx = ["g++","-std=c++17","-Wall","-Wextra","-Werror","-O3","-march=native"]
python = [sys.executable,"-I"]


def digest(file):
    h = sha256()
    with file.open("rb") as f:
        for data in iter(lambda: f.read(1 << 20), b""):
            h.update(data)
    return h.hexdigest()


def compile_all(tmp, reference):
    run(["g++","--version"],check=True)
    with (tmp/"wide.cpp").open("wb") as f:
        run(python+[here/"widen.py","--parallel"],stdout=f,check=True)
    run(cxx+["-fopenmp",tmp/"wide.cpp","-o",tmp/"wide"],check=True)
    run(cxx+["-pedantic",here/"read.cpp","-o",tmp/"read"],check=True)
    run(cxx+["-pedantic","-DPACKING_BOUNDARY","-fsanitize=undefined,bounds",
             "-fno-sanitize-recover=all",here/"read.cpp","-o",tmp/"boundary"],check=True)
    if reference:
        ref = (packet/"verify.cpp").read_text()
        assert sha256(ref.encode()).hexdigest()=="5e593e6f8105409799b2b778e64273b9832927e9ae5872de4dbed10f10f36e7c"
        (tmp/"ref.cpp").write_text(ref.replace("array<bool,128>", "array<bool,136>")
                                   .replace("cap <= 64","cap <= 68"))
        run(cxx+[tmp/"ref.cpp","-o",tmp/"ref"],check=True)


def test_boundaries(tmp):
    # All but the last cyclic line {i,i+1,i+3} mod v. Two-byte
    # codes traverse indices through v+63 or beyond. See README.
    for v in (65,66,67,68):
        (tmp/"test.bin").write_bytes(bytes([116 if v<=66 else 77,0]))
        run([tmp/"boundary",str(v),"1",tmp/"test.bin"],check=True)


def test_mutations(tmp,source):
    data = source.read_bytes()
    assert int.from_bytes(data[270353:270355],"little")==16439
    def reject(name, raw, message, v=65):
        (tmp/"test.bin").write_bytes(raw)
        p = run([tmp/"read",str(v),"1",tmp/"test.bin"],capture_output=True,text=True)
        assert p.returncode==1 and message in p.stderr, (name,p.stderr)
        print("rejected",name,p.stderr.strip(),flush=True)
    # Change the header and expected cap together, keeping the original
    # cuts. The first strict cut that now fits has equality.
    reject("budget-equality",bytes([66])+data[1:1400],"packing still fits",66)
    reject("wrong-root",bytes([65,2]),"header")
    reject("unintroduced-point",data[:813]+bytes([65]),"not deficient")
    reject("oversized-packing",data[:812]+bytes([200]),"packing size")
    reject("absent-sharing",data[:917]+bytes([0,0]),"sharing unproved")
    reject("truncated",data[:914],"truncated")
    for code,reason in ((16,"path length"), (16384,"bad/repeated line"),
                        (16416,"bad/repeated point"), (16438,"endpoint")):
        reject("point64-code-"+str(code),data[:270353]+code.to_bytes(2,"little"),reason)
    reject("trailing-byte",data+b"X","trailing data")


def one_cap(v, tmp, args):
    receipt = json.loads((here/f"cap{v}.json").read_text())
    assert set(receipt)=={"1","2","3"}
    if v==64:
        pinned = json.loads((packet/"cap64.json").read_text())["roots"]
        for root,row in pinned.items():
            assert receipt[root]["sha256"]==row["sha256"]
            assert receipt[root]["result"].startswith(row["checked"]+" ")
    totals = Counter()
    for root in ("1","3","2"):
        want = receipt[root]
        cert = (args.checkpoint or tmp) / f"packed{v}-root{root}.bin"
        fresh = not cert.exists()
        source = tmp/"building.bin" if fresh else cert
        print("generating" if fresh else "reading",cert,flush=True)
        if fresh:
            run([tmp/"wide", str(v),root,source],check=True,timeout=args.timeout,
                env=dict(os.environ, OMP_NUM_THREADS=str(args.jobs)))
        actual = digest(source)
        if actual != want["sha256"]:
            raise RuntimeError(f"unexpected root {root} hash {actual}")
        res = run([tmp/"read",str(v),root,source],check=True,capture_output=True,
                  text=True,timeout=args.timeout)
        print(actual,res.stdout.strip(),flush=True)
        assert res.stdout.strip()==want["result"]
        fields = res.stdout.split()[1:]
        row = dict(zip(fields[::2],map(int,fields[1::2]),strict=True))
        assert row["completions"]==0 and row["bytes"]==source.stat().st_size
        assert row["maxP"]==v and row["maxL"]<v and row["cap"]==v and row["root"]==int(root)
        totals.update({k:row[k] for k in ("states","cuts","paths","pt64","inner64","unitCuts")})
        if args.reference:
            ref = run([tmp/"ref",str(v),root,source],check=True,capture_output=True,
                      text=True,timeout=args.timeout)
            assert res.stdout.startswith(ref.stdout.strip()+" completions ")
            print("reference",ref.stdout.strip(),flush=True)
        if v==65 and root=="1":
            test_mutations(tmp,source)
        if fresh:
            if args.checkpoint:
                # Preserve a completed stream for reuse. Never replace
                # an existing file with a failed or partial computation.
                with source.open("rb") as f, cert.open("xb") as g:
                    shutil.copyfileobj(f,g)
            source.unlink()
    print("cap",v,dict(totals),flush=True)
    if v==65:
        assert [totals[key] for key in ("states","cuts","paths","pt64")]==[
            6332443,3152868,346052978,1256904]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--caps", nargs="+", type=int, choices=(64,65,68), default=[64,65])
    parser.add_argument("--checkpoint", type=Path)
    parser.add_argument("--reference",action="store_true",help="also widen and run Packet 005's verifier")
    parser.add_argument("--jobs",type=int,choices=range(1,5),default=4)
    parser.add_argument("--timeout",type=int,default=720,help="seconds per native command")
    args = parser.parse_args()
    if args.checkpoint:
        args.checkpoint.mkdir(parents=True,exist_ok=True)
    run(python+[here/"walks.py"],check=True)
    run(python+[here/"coverage.py"],check=True)
    with TemporaryDirectory() as name:
        tmp = Path(name)
        compile_all(tmp,args.reference)
        test_boundaries(tmp)
        for cap in args.caps:
            one_cap(cap,tmp,args)
    print("All requested caps and controls passed.")


if __name__=="__main__":
    main()
