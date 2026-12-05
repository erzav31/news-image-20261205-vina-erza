#!/usr/bin/env python3
"""Copy the broadsheet image beside this file to /output/entry.png.

Offline and deterministic: the same entry.png bytes are written on every run.
Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output.
"""
import os
import shutil
from pathlib import Path

here = Path(__file__).resolve().parent
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(here / "entry.png", out_dir / "entry.png")
print("wrote", out_dir / "entry.png")
