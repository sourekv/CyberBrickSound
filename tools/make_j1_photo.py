"""Crops and turns the own photo of a finished board with J1 in variant b) (the pins in) for docs/soldering.md.

Usage: python tools/make_j1_photo.py <the original photo>
       python tools/make_j1_photo.py - --label-only     (only writes G, V, S on the picture in docs/, once)

The board is turned so that the J1 holes are at the top edge, as in the pictures of the underside (G, V, S from the left, S at the
square pad). Cropped to the board, at most 1000 px, saved without any metadata.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent / "docs" / "j1-variant-b.jpg"
PINS = (("G", 305), ("V", 365), ("S", 425))   # label and x of the three pins in the 720 px wide picture, labels above the pads
BOX = (330, 590, 1100, 1310)          # the board in the original, J1 on the right edge



def label(im):
    """Writes G, V and S above the three pins (white letters with a dark outline); the picture must be 720 px wide."""
    d = ImageDraw.Draw(im)
    font = ImageFont.truetype("arialbd.ttf", 44)
    for text, x in PINS:
        d.text((x, 62), text, font=font, fill="white", anchor="mm", stroke_width=4, stroke_fill="black")
    return im


if len(sys.argv) > 2 and sys.argv[2] == "--label-only":     # label the picture already in docs/, as it is
    im = label(Image.open(OUT).convert("RGB"))
    im.save(OUT, quality=88, optimize=True)
    print(OUT.name, im.size)
    sys.exit()

im = Image.open(sys.argv[1]).convert("RGB").crop(BOX).rotate(90, expand=True)   # counter-clockwise: the right edge goes up
im.thumbnail((1000, 1000))
if im.size[0] == 720:
    im = label(im)
clean = Image.new("RGB", im.size)
clean.paste(im)                           # a fresh image: no EXIF, no profile
clean.save(OUT, quality=88, optimize=True)
print(OUT.name, clean.size)
