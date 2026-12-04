#!/usr/bin/env python3
"""The artwork is entry.png beside this file: a one-page newspaper front
page summing up Friday 4 December 2026 in six stories (UAE withdraws from
the Quad on Sudan; UN seeks $2.8bn against hunger in the Horn of
Africa; Nvidia chief grilled in the US Senate; strongest El Nino on
record set to peak; magnitude 5.5 quake in Turkey; Gukesh draws game
seven of the World Chess Championship).
Standard library only, no network, deterministic: the same bytes are
written on every run.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The gate reads exactly the bytes written: refuse a partial copy.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("entry.png copy incomplete")


if __name__ == "__main__":
    main()
