"""Run the alternating-word check at 17 links, preserving packet 020."""
import argparse
from pathlib import Path
from runpy import run_path

check = run_path(str(Path(__file__).resolve().parents[2] / "boundary020/four/words.py"))["check"]
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gap", type=int, choices=range(3, 9))
    args = parser.parse_args()
    for gap in ([args.gap] if args.gap else range(3, 9)):
        check(17, gap)
