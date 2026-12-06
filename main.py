"""main.py — entry point. Renders the poster and writes entry.png.

Deterministic: stdlib only, no I/O besides the output file, no time or
randomness. Writes /output/entry.png when /output exists, else out/entry.png
next to this file.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from render import main as render_png


def out_path():
    if os.path.isdir("/output"):
        return "/output/entry.png"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "out", "entry.png")


def run():
    data = render_png()
    path = out_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    return path


if __name__ == "__main__":
    print(run())
