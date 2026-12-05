"""Picture of where the G V S label goes on the underside of the shield.

Source: docs/shield-pcb-bottom.png (board seen from below, J1 holes at the top edge).
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
board = Image.open(HERE.parents[2] / "docs" / "shield-pcb-bottom.png").convert("RGB")

PADS = (441, 531, 621)      # pad centres of J1 in the render, left to right
PAD_Y = 149
PX_MM = (PADS[2] - PADS[0]) / 5.08
TOP, BOTTOM = 210, 250      # room for the captions

img = Image.new("RGB", (board.width, board.height + TOP + BOTTOM), "white")
img.paste(board, (0, TOP))
d = ImageDraw.Draw(img)


def font(size, bold=False):
    return ImageFont.truetype("arialbd.ttf" if bold else "arial.ttf", size)


def centred(x, y, text, size, bold=False, fill="black"):
    d.text((x, y), text, font=font(size, bold), fill=fill, anchor="mm")


w, h = 8.0 * PX_MM, 2.4 * PX_MM
cx, cy = PADS[1], TOP + 68
box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
d.rectangle(box, fill="white", outline="red", width=5)
for x, letter in zip(PADS, "GVS"):
    centred(x, cy, letter, 66, True)

mid = img.width / 2
centred(mid, 36, "Underside of the board, J1 holes at the top edge", 38, True)
centred(mid, 90, "The label (red frame) goes between the J1 holes and the board edge", 32)
centred(mid, 134, "G, V, S from the left; S is at the square pad", 32)
d.line((cx, 162, cx, box[1] - 8), fill="red", width=6)
d.polygon([(cx - 16, box[1] - 34), (cx + 16, box[1] - 34), (cx, box[1] - 6)], fill="red")

base = TOP + board.height
centred(mid, base + 45, "The free strip above the pads is about 3 mm high", 32)
centred(mid, base + 95, "Label about 8 x 2.4 mm, letter centres 2.54 mm apart", 32)
centred(mid, base + 145, "Not below the pads: in variant b) the body of J1 and the plug lie there", 32)
centred(mid, base + 200, "Sizes read from the board model, not checked on a real board", 28, fill="#555555")

out = HERE / "label_underside.png"
img.save(out)
print(out.name, img.size)
