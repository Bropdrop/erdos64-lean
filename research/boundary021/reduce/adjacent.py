"""Move the second leaf from block 2 to block 1 and replay both extension tests."""

from pathlib import Path
from runpy import run_path
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def build():
    original = HERE.parents[1] / "boundary020/four/seventeen.py"
    graph = run_path(str(original))["build"]()
    # Change the center's outgoing positions at blocks 1 and 2.
    # Move the outgoing and incoming edges of the second leaf as well.
    for hub, old, new in ((76, 6, 8), (77, 13, 11), (86, 12, 7), (91, 11, 6)):
        graph[hub].remove(old)
        graph[old].remove(hub)
        graph[hub].add(new)
        graph[new].add(hub)
    return graph


if __name__ == "__main__":
    subprocess.run([sys.executable, str(HERE / "check.py"), "--adjacent", *sys.argv[1:]], check=True)
    subprocess.run([sys.executable, str(HERE.parent / "exterior/check.py"), "--adjacent"], check=True)
