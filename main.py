#!/usr/bin/env python3
"""Write the 3 December 2026 news image to the output directory.

The image itself lives next to this script as entry.png. This program
does not fetch, draw, or alter anything; it only places an exact copy
of that file where the harness expects the entry, so repeated runs
produce identical bytes.
"""

import os
import shutil
import sys
from pathlib import Path


def locate_source() -> Path:
    here = Path(__file__).resolve().parent
    return here / "entry.png"


def locate_destination() -> Path:
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    folder = Path(wanted)
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.png"


def main() -> int:
    source = locate_source()
    if not source.is_file():
        print(f"missing source image: {source}", file=sys.stderr)
        return 1
    target = locate_destination()
    shutil.copyfile(source, target)
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
