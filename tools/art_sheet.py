#!/usr/bin/env python3
"""The painted pictures side by side, each under its name, on the pool's water.

  art_sheet.py OUT.png [name ...] [--times 2] [--back 14,54,72] [--wide 1600]

With names, only the pictures that begin so. --times shows them bigger. The
folder is assets/sprites unless a name is a path of a picture. Needs PIL.
"""
import argparse
import os
import re
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLDER = os.path.join(HERE, "assets", "sprites")


def in_order(name):
    """tail2 before tail10"""
    return [int(part) if part.isdigit() else part for part in re.split(r"(\d+)", name)]


def main():
    p = argparse.ArgumentParser(usage=__doc__)
    p.add_argument("out")
    p.add_argument("names", nargs="*")
    p.add_argument("--times", type=float, default=1.0)
    p.add_argument("--back", default="14,54,72")
    p.add_argument("--wide", type=int, default=1600)
    o = p.parse_args()
    paths = [n for n in o.names if os.path.exists(n)]
    starts = tuple(n for n in o.names if not os.path.exists(n))
    if starts or not paths:
        paths += [os.path.join(FOLDER, f) for f in sorted(os.listdir(FOLDER), key=in_order)
                  if f.endswith(".png") and (not starts or f.startswith(starts))]
    if not paths:
        sys.exit(f"art_sheet: no picture begins with {' or '.join(starts)}")
    back = tuple(int(v) for v in o.back.split(","))
    pics = []
    for path in paths:
        pic = Image.open(path).convert("RGBA")
        size = (max(1, round(pic.width * o.times)), max(1, round(pic.height * o.times)))
        pics.append((os.path.basename(path)[:-4], pic.resize(size, Image.LANCZOS)))
    # rows as high as their highest picture
    rows, x = [[]], 0
    for name, pic in pics:
        wide = max(pic.width, 7 * len(name)) + 10
        if rows[-1] and x + wide > o.wide:
            rows.append([])
            x = 0
        rows[-1].append((x, name, pic))
        x += wide
    high = [max(pic.height for _, _, pic in row) + 24 for row in rows]
    sheet = Image.new("RGBA", (o.wide, sum(high) + 6), back + (255,))
    pen = ImageDraw.Draw(sheet)
    y = 6
    for row, h in zip(rows, high):
        for x, name, pic in row:
            sheet.alpha_composite(pic, (x + 5, y + h - 24 - pic.height))
            pen.text((x + 5, y + h - 20), name, fill=(200, 230, 230))
        y += h
    sheet.convert("RGB").save(o.out)
    print(f"art_sheet: {len(pics)} pictures in {o.out}")


main()
