"""The G V S label at its real size, to be put into a label editor as a picture.

8.0 x 2.4 mm, letter centres 2.54 mm apart (the pitch of J1), black on white, 1200 dpi stored in the file.
A second file has a thin frame as a guide for trimming the tape.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
DPI = 1200
SCALE = 4                       # drawn larger, then reduced for clean edges
W_MM, H_MM, PITCH_MM, CAP_MM = 8.0, 2.4, 2.54, 1.8


def px(mm):
    return mm / 25.4 * DPI * SCALE


def label(frame):
    size = (round(px(W_MM) / SCALE), round(px(H_MM) / SCALE))
    img = Image.new("L", (size[0] * SCALE, size[1] * SCALE), 255)
    d = ImageDraw.Draw(img)
    probe = ImageFont.truetype("arialbd.ttf", 1000)
    box = probe.getbbox("V")
    font = ImageFont.truetype("arialbd.ttf", round(1000 * px(CAP_MM) / (box[3] - box[1])))
    for i, letter in enumerate("GVS"):
        x = img.width / 2 + (i - 1) * px(PITCH_MM)
        left, top, right, bottom = d.textbbox((0, 0), letter, font=font)
        d.text((x - (left + right) / 2, img.height / 2 - (top + bottom) / 2), letter, font=font, fill=0)
    if frame:
        d.rectangle((0, 0, img.width - 1, img.height - 1), outline=0, width=round(px(0.1)))
    return img.resize(size, Image.LANCZOS).point(lambda v: 255 if v > 127 else 0).convert("1")


for name, frame in (("label_gvs_8x2.4mm.png", False), ("label_gvs_8x2.4mm_frame.png", True)):
    im = label(frame)
    im.save(HERE / name, dpi=(DPI, DPI))
    print(name, im.size, "px =", round(im.width / DPI * 25.4, 2), "x", round(im.height / DPI * 25.4, 2), "mm")
