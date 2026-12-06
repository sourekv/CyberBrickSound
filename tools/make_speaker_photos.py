"""Crops the own photos of the two test speakers (taken 2026-12-06, in dim light) for docs/speaker-photos/.

Usage: python tools/make_speaker_photos.py <folder with the originals 6.jpg .. 10.jpg>

The originals stay outside the repository. The output is cropped, scaled to at most 1000 px and saved without any metadata.
"""
import sys
from pathlib import Path

from PIL import Image

OUT = Path(__file__).resolve().parent.parent / "docs" / "speaker-photos"
# original -> (output name, crop box left, top, right, bottom)
PHOTOS = {
    "6.jpg": ("speaker-1-front.jpg", (250, 380, 1500, 1501)),
    "7.jpg": ("speaker-1-side.jpg", (400, 500, 1550, 1340)),
    "8.jpg": ("speaker-2-front.jpg", (560, 500, 1500, 1330)),
    "9.jpg": ("speaker-2-back.jpg", (480, 540, 1500, 1501)),
    "10.jpg": ("speaker-2-side.jpg", (330, 420, 880, 1450)),
}

src = Path(sys.argv[1])
OUT.mkdir(exist_ok=True)
for name, (out, box) in PHOTOS.items():
    im = Image.open(src / name).convert("RGB").crop(box)
    im.thumbnail((1000, 1000))
    clean = Image.new("RGB", im.size)
    clean.putdata(list(im.getdata()))          # a fresh image: no EXIF, no profile
    clean.save(OUT / out, quality=85, optimize=True)
    print(out, clean.size)
