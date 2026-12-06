"""Crops and turns the own photo of a finished board with J1 in variant b) (the pins in) for docs/soldering.md.

Usage: python tools/make_j1_photo.py <the original photo>

The board is turned so that the J1 holes are at the top edge, as in the pictures of the underside (G, V, S from the left, S at the
square pad). Cropped to the board, at most 1000 px, saved without any metadata.
"""
import sys
from pathlib import Path

from PIL import Image

OUT = Path(__file__).resolve().parent.parent / "docs" / "j1-variant-b.jpg"
BOX = (330, 590, 1100, 1310)          # the board in the original, J1 on the right edge

im = Image.open(sys.argv[1]).convert("RGB").crop(BOX).rotate(90, expand=True)   # counter-clockwise: the right edge goes up
im.thumbnail((1000, 1000))
clean = Image.new("RGB", im.size)
clean.paste(im)                           # a fresh image: no EXIF, no profile
clean.save(OUT, quality=88, optimize=True)
print(OUT.name, clean.size)
