#!/usr/bin/env python3
"""Write the entry image (1024x1024 JPEG) to the output directory.

Entry for make.fun bounty
u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706
"One Image: A Friendly Robot Trying to Bake Bread".
The image asset ships in this repository as entry.jpg; the grader
expects the written file at /output/entry.png (PNG or JPEG bytes).
"""
import os
import shutil

here = os.path.dirname(os.path.abspath(__file__))
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
shutil.copyfile(os.path.join(here, "entry.jpg"), os.path.join(out_dir, "entry.png"))
