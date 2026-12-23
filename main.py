#!/usr/bin/env python3
"""Write the guilty-dog Christmas picture to /output/entry.png.

The picture (dog.png, beside this file) is one funny scene: a golden
retriever sits bolt upright beside a platter holding a picked-clean
Christmas turkey, one front paw raised and dripping gravy, a cranberry
smeared on its nose, huge round eyes locked on the viewer in theatrical
fake innocence. No text anywhere; the paw, the carcass and the stare
tell the whole story at a glance.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "dog.png")
    if not os.path.isfile(source):
        raise FileNotFoundError(f"dog.png not found beside main.py: {source}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, target)
    os.chmod(target, 0o644)  # grader reads outputs as another user


if __name__ == "__main__":
    main()
