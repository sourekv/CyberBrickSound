# S V G label for the underside of the shield

**For the rev A boards.** They have no letters at the servo header J1. This is a small label to print on a label printer and stick on the
**underside** of the board, so that the servo cable can be put on the right way round, also with J1 in variant b)
(`../../../docs/soldering.md`). Rev B has the letters printed on the underside at manufacture (in the board files since 2026-12-05;
`../../../docs/shield-pcb-rev-b.md`), so the label is not needed there.

**Not printed or tried yet.** The sizes are read from the board model, not measured on a board.

![Where the label goes: on the underside, between the J1 holes and the board edge](label_underside.png)

Seen from the bottom with the J1 holes at the top edge, the order is **G, V, S** from the left; S is at the square pad (pin 1). The free strip
between the pads and the board edge is about 3 mm high, so even a narrow tape has to be trimmed. Do not stick it below the pads: in variant b)
the body of J1 and the servo plug lie there.

| File | What it is |
|---|---|
| `label_gvs_8x2.4mm_frame.png` | the label at its real size, 8 x 2.4 mm, with a thin frame to cut along |
| `label_gvs_8x2.4mm.png` | the same without the frame |
| `label_underside.png` | the picture above |
| `make_label.py` | makes the two labels: letter centres 2.54 mm apart (the pitch of J1), black on white, 1200 dpi stored in the file |
| `draw_label.py` | draws the picture from `docs/shield-pcb-bottom.png` |

Printing: insert the picture into the label editor (Epson Label Editor or another) and check that it is **8 mm wide**; an editor may stretch a
picture to the height of the tape, which spoils the spacing. Print one and hold it to the board before cutting more. A printer with a coarse
resolution may print the thin frame unevenly.

The scripts need Python with Pillow and the Arial fonts of Windows:

```
python hardware/shield/label/make_label.py
python hardware/shield/label/draw_label.py
```
