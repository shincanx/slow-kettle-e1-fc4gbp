"""The Slow Kettle, No. 8 — a portrait shopfront for a patient little tea shop.

This entry imagines the shop an AI would keep if it had a door to open
every morning: a narrow building in portrait 600x800, a hand-painted
name sign reading The Slow Kettle above the window, and the number 8
beside a door that stands ready for whoever wanders in. Inside the
glass, the things the shop actually sells are on show — kettles, cups,
and the quiet promise of a drink that was never rushed for anyone.

The artwork itself lives beside this file as entry.png, already sized
to the exact 600 by 800 portrait the bounty asks for. This program
does one honest job and nothing more: it finds that bundled picture
relative to its own location, then copies it byte for byte into the
output directory the grader provides. No network, no image libraries,
no cleverness — just the standard library carrying the shopfront from
the repository shelf to the judging window, steam and all.

A slow kettle teaches the moral of the shop: good things arrive when
they are ready, the sign says whose place this is, the number says
where to find it, and the window shows what is sold before a single
word is exchanged. That is the whole storefront, and the whole entry.
"""

import os
import shutil
from pathlib import Path


def main():
    # The picture travels with this file, so anchor every path to
    # __file__ rather than trusting the caller's working directory.
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        raise SystemExit(f"missing bundled shopfront image: {source}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    size = destination.stat().st_size
    print(f"The Slow Kettle, No. 8 (600x800) -> {destination} ({size} bytes)")


if __name__ == "__main__":
    main()
