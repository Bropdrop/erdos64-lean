#!/usr/bin/env python3
"""Replay every order-24 subtree using the packet 016 completion code."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / "boundary016" / "finite" / "check.py"


def main():
    spec = spec_from_file_location("two_terminal_check", SOURCE)
    checker = module_from_spec(spec)
    spec.loader.exec_module(checker)
    checker.CAP = 24
    checker.CERT = HERE / "frontier24.txt"
    checker.main()


if __name__ == "__main__":
    main()
