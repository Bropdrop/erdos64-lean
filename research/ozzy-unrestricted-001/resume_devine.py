"""Complete the previous selection one checked tree at a time. See CHECKPOINT.md."""
import argparse
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
import fcntl
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import time
import zipfile


def check(ok, message):
    if not ok:
        raise ValueError(message)


def save(path, entry):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(entry, sort_keys=True) + "\n")
    tmp.replace(path)


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("--jobs", type=int, default=4, choices=range(1, 5))
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--status", action="store_true")
    mode.add_argument("--run", action="store_true")
    mode.add_argument("--start", action="store_true")
    args = parser.parse_args()
    work = args.work.resolve()
    cert = work / "cert"
    state = work / "resume64"
    state.mkdir(exist_ok=True)
    lock = (state / "worker.lock").open("a")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        running = False
    except BlockingIOError:
        running = True
    pins = {
        "cert/replay.py": "580939a136456af5219d9860cb30c235f4251b4c2b22ec61ca83356c9918742d",
        "cert/check_ordinary_bound.cpp": "0067c47b8f219f70ab8dd9ece990420060e5325c81204727a57143d1ca8d732b",
        "cert/bound64.json": "52fb3f9d7176b49d587b64043d9b690c35f52ee1f59ac25e85bf01291fbecb3c",
        "receipts.txt": "c86eb021531891e661ad37d7158c6f596f355ab0fd4a3e0932040689ed788d47",
    }
    for file, digest in pins.items():
        check(sha256((work / file).read_bytes()).hexdigest() == digest, file)
    reader = sha256((cert / "check_bound").read_bytes()).hexdigest()
    sys.path.insert(0, str(cert))
    import replay
    rows = json.loads((cert / "bound64.json").read_text())["roots"]
    check([tuple(r[:3]) for r in rows] == list(replay.expected(64)), "root list")
    prior = {tuple(map(int, line.split()[1:])) for line in (work / "receipts.txt").read_text().splitlines()
             if line.startswith("bound64 ")}
    skip = {i for i, r in enumerate(rows) if tuple(r[:4] + r[5:]) in prior}
    check(len(skip) == 405 and sum(rows[i][3] for i in skip) == 25758415, "prior subset")
    done = set()
    for file in state.glob("row-*.json"):
        entry = json.loads(file.read_text())
        i = entry["index"]
        check(file.name == f"row-{i:04}.json" and i in range(len(rows)) and
              i not in skip and entry["row"] == rows[i] and
              entry["reader"] == reader and entry["passed"] is True, file)
        done.add(i)
    todo = set(range(len(rows))) - done - skip
    print(json.dumps(dict(active=running, new=len(done), remaining=len(todo),
                          ordinary=len(done)+405, new_decisions=sum(rows[i][3] for i in done),
                          remaining_decisions=sum(rows[i][3] for i in todo), reader=reader)), flush=True)
    if running or args.status or not todo:
        return
    if args.start:
        lock.close()
        with (state / "log").open("ab") as log:
            job = subprocess.Popen([sys.executable, "-I", "-u", str(Path(__file__).resolve()),
                                    str(work), "--run", "--jobs", str(args.jobs)],
                                   stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT,
                                   start_new_session=True)
            print("Launched", job.pid)
        return

    def verify(i, file):
        started = time.time()
        row = rows[i]
        print("start", started, i, row[:4], flush=True)
        replay.replay(replay.Tree(file, 0, 64, tuple(row[:3]), *row[3:]))
        entry = dict(index=i, row=row, reader=reader, passed=True, start=started, end=time.time())
        save(state / f"row-{i:04}.json", entry)
        file.unlink()
        print("passed", entry["end"], i, round(entry["end"] - started, 3), flush=True)

    for file in state.glob("pending-*.bin"):
        file.unlink()
    pending = set()
    with zipfile.ZipFile(work / "certificate.zip") as archive, archive.open("bound64.dat") as stream, \
            ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for i, (c, d, s, count, _, _) in enumerate(rows):
            if len(pending) >= args.jobs + 1:
                finished, pending = wait(pending, return_when=FIRST_COMPLETED)
                for job in finished:
                    job.result()
            check(stream.readline(60) == f"{c} {d} {s}\n".encode(), f"header {i}")
            body = stream.read(count)
            check(len(body) == count and stream.read(1) == b"\n", f"body {i}")
            if i in todo:
                file = state / f"pending-{i:04}.bin"
                file.write_bytes(body)
                pending.add(pool.submit(verify, i, file))
            del body
        check(not stream.read(1), "trailing bytes")
        for job in pending:
            job.result()
    print("All remaining ordinary readers passed", flush=True)


if __name__ == "__main__":
    run()
