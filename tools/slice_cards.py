#!/usr/bin/env python3
"""
slice_cards.py

Slice the original Godot sprite sheet (whot.webp, 2048x1024, an 11x5 grid)
into one PNG per card, named exactly like the atlas animations ("1C", "20W",
"BACK_DEFAULT", ...). After running this, re-run tools/gen_atlases.py to
rebuild assets/cards.atlas from the new images.

Usage:
    1. Put the original sheet at  assets/images/whot.webp
       (or pass a path as the first argument).
    2. python3 tools/slice_cards.py
    3. python3 tools/gen_atlases.py

Boundaries are computed with integer rounding so the (non-integer) 2048/11
column width is covered with no gaps or overlaps.
"""

import os
import sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "images", "cards")

SHEET_W, SHEET_H = 2048, 1024
COLS, ROWS = 11, 5

# (row, col) for each card, mirrors CARD_SPRITES in modules/card_defs.lua / Card.gd
CARD_SPRITES = {
    "1C": (0, 0), "2C": (0, 1), "3C": (0, 2), "4C": (0, 3), "5C": (0, 4),
    "7C": (0, 5), "8C": (0, 6), "10C": (0, 7), "11C": (0, 8), "12C": (0, 9),
    "13C": (0, 10), "14C": (1, 0),
    "1T": (1, 1), "2T": (1, 2), "3T": (1, 3), "4T": (1, 4), "5T": (1, 5),
    "7T": (1, 6), "8T": (1, 7), "10T": (1, 8), "11T": (1, 9), "12T": (1, 10),
    "13T": (2, 0), "14T": (2, 1),
    "1S": (2, 2), "2S": (2, 3), "3S": (2, 4), "5S": (2, 5), "7S": (2, 6),
    "10S": (2, 7), "11S": (2, 8), "13S": (2, 9), "14S": (2, 10),
    "1X": (3, 0), "2X": (3, 1), "3X": (3, 2), "5X": (3, 3), "7X": (3, 4),
    "10X": (3, 5), "11X": (3, 6), "13X": (3, 7), "14X": (3, 8),
    "1R": (3, 9), "2R": (3, 10), "3R": (4, 0), "4R": (4, 1), "5R": (4, 2),
    "7R": (4, 3), "8R": (4, 4),
    "20W": (4, 5),
    "BACK_DEFAULT": (4, 10),
}


def col_bounds(col):
    x0 = round(col * SHEET_W / COLS)
    x1 = round((col + 1) * SHEET_W / COLS)
    return x0, x1


def row_bounds(row):
    y0 = round(row * SHEET_H / ROWS)
    y1 = round((row + 1) * SHEET_H / ROWS)
    return y0, y1


def main():
    sheet_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "assets", "images", "whot.webp")
    if not os.path.exists(sheet_path):
        print("Sheet not found: %s" % sheet_path)
        print("Place the original whot.webp there (or pass a path) and retry.")
        return 1

    sheet = Image.open(sheet_path).convert("RGBA")
    if sheet.size != (SHEET_W, SHEET_H):
        print("Warning: sheet is %dx%d, expected %dx%d; scaling boundaries anyway."
              % (sheet.size[0], sheet.size[1], SHEET_W, SHEET_H))
        sheet = sheet.resize((SHEET_W, SHEET_H))

    os.makedirs(OUT, exist_ok=True)
    count = 0
    for name, (row, col) in CARD_SPRITES.items():
        x0, x1 = col_bounds(col)
        y0, y1 = row_bounds(row)
        crop = sheet.crop((x0, y0, x1, y1))
        crop.save(os.path.join(OUT, name + ".png"))
        count += 1
    print("Sliced %d card images into %s" % (count, OUT))
    print("Now run: python3 tools/gen_atlases.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())