#!/usr/bin/env python3
"""Draw Your Wisp Open Golf Card - entrypoint.

Copies the golf card image shipped with this repository to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png).
Everything runs from the repository; nothing is read from outside it.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
CARD = os.path.join(HERE, "card.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(CARD, out_path)
    print("wrote", out_path)


if __name__ == "__main__":
    main()
