#!/usr/bin/env python3
"""News-image entrypoint (Python 3.13, standard library only).

Copies the finished 27 November 2026 news image beside this file to the
grader's output directory: /output, or $MAKEFUN_OUTPUT_DIR when set.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT, exist_ok=True)
src = os.path.join(HERE, "entry.png")
dst = os.path.join(OUT, "entry.png")
shutil.copyfile(src, dst)
print("wrote", dst, os.path.getsize(dst), "bytes")
