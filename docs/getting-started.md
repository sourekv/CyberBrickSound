# Getting started from scratch

The whole way from the parts to an engine sound in a CyberBrick truck, in the order you do it. Each step is short and points to the
document that has the details.

```
transmitter --radio--> receiver in the model --S4 servo header (S, V, G)--> sound module (shield + Zero + speaker)
```

## What you need

| What | Note |
|---|---|
| A **Bambu Lab CyberBrick RC model** with the transmitter and the receiver (the truck is the first target) | the original firmware stays unchanged; we only send a configuration with the app |
| **Waveshare ESP32-S3-Zero-N8R8-M** | the N8R8 version (8 MB flash, 8 MB PSRAM) is needed:<br>SKU **33549**: N8R8 with the pin headers soldered on (the "-M")<br>SKU **33879**: N8R8 without headers<br>The plain Zero with 2 MB PSRAM does not work |
| The **shield board** (order rev B) with its parts | files and ordering: `shield-pcb.md` |
| By hand on the shield: **J1** (right-angle pin header 1x3), **J3, J4** (female socket strips 1x9, 8.5 mm tall) | `shield-pcb.md`, "Needed besides the board" |
| **Servo cable**, 3 pins, female to female | from J1 to the receiver's S4 header |
| **Speaker**, 4 Ohm (8 Ohm also works, a little quieter) with a JST SH 1.0 mm 2-pin cable | to J2; `speaker-measurement.md` |
| A **USB-C data cable** (not a charge-only one) | for the first firmware |
| Soldering iron, and the **printed solder stand** (optional but it makes J1, J3 and J4 easy) | `soldering.md` |
| On the computer: **PlatformIO**, **Python 3 with numpy**, **Git**, and **Chrome or Edge** | `first-install.md` |

## 1. The board

**Order rev B**: the files in `hardware/shield/fab/` are rev B. It has no functional change against rev A, the board
that was ordered and works; only the labels on the board and the planned colour differ. Rev B itself has not been
manufactured yet (`shield-pcb-rev-b.md`). Ordering from the files, the parts and the price: `shield-pcb.md`
and `shield-cost-comparison.md`. SMD parts come fitted by the service; J1, J3 and J4 you solder yourself.

## 2. Solder J1, J3 and J4

With the printed stand, in one of two variants of fitting the servo header J1 (the pins out: one pass; the pins in: two passes):
**`soldering.md`**, with pictures.

## 3. The firmware and the default sound sets

Once, by cable: **`first-install.md`** (PlatformIO builds and writes `engine_sets`, then the default sets). After that sets, the volume
and a new firmware can also be changed from the web page over USB or Bluetooth.

## 4. The speaker

Plug the speaker's JST SH cable into J2. If it is too quiet, raise `MASTER_VOLUME` in the firmware, or bridge the solder jumper JP1
for 6 dB more (`speaker-measurement.md`).

## 5. The CyberBrick configuration

Import **`docs/cyberbrick-config/Truck_with_Engine_Sound_Data.json`** in the CyberBrick app and use *Send to Device* for **both** the transmitter
and the receiver (`cyberbrick-config/README.md`). The receiver then runs our small program ("Sound data") that sends all channels as serial data
from its S4 header; it starts by itself after power-up (`controls.md`, "How the program starts by itself").

## 6. Connect the module to the receiver

The servo cable goes from **J1** on the shield to the receiver's **S4** header. Two things are easy to get wrong:

- **The wrong port:** in another port the shield is powered, but no channel data arrive (no start, no horn). It must be **S4**.
- **The cable turned round:** S and G swap. The module does not start, but nothing is damaged. You recognise it like this: **the power LED on
  the shield is lit, but the RGB LED of the Zero stays dark** (not even the blue flash at start). The firmware cannot detect or signal it,
  because the Zero does not start; the lit power LED does not prove that the cable is right. Switch the receiver off and turn the plug. The
  wire with the colour mark is S. With the GME cable 775-123 the yellow wire is S, on the right seen from the bottom of the board
  (`shield-pcb.md`).

![The servo cable from the shield's J1 to port S4 of the receiver, a photo with the pin order marked](wiring-cable-photo.jpg)

The photo shows the connection the right way (variant a of J1, the pins out). On this cable the white wire is S, red is V and black is G; other cables use other colours, so go by the order: **S, V, G on both ends**.

**The other variant of J1: the connector under the board (variant b, the pins in).** Some boards have J1 on the underside, turned round, so that the plug is entirely under the board and the cable leaves sideways or at the far end, nothing passes the edge of the board (`soldering.md`, `shield-pcb.md`). It is plugged in the same way and the order is the same, **S, V, G on both ends**; with the GME cable 775-123 the yellow wire is S, on the right seen from the bottom of the board. It needs about **5 mm of room under the board**, so mount the board with that gap (the layers of the model leave it).

![A board with J1 in variant b, seen from the underside: the body of J1 on the underside, its pins pointing in over the board; the pins marked G, V, S from the left, S at the square pad](j1-variant-b.jpg)

The shield's diode D2 lets USB and the receiver's 5 V be connected at the same time. With only USB connected the amplifier is silent by
design (it takes its power from the servo port); sound needs the receiver.

## 7. Switch on

Transmitter and truck on, in any order. The data start within about a second and the engine stays silent until you turn the ignition on or
drive off (`controls.md`, "Power-up order"; the controls of the transmitter are in the same document).

## 8. Change the sounds

Open the web app, **https://sourekv.github.io/CyberBrickSound/**, in Chrome or Edge: test the sets, copy one, write your own, rename it, set the volume
(`user-guide.md`).

## When something does not work

What the lights say after the receiver is switched on:

| What you see | What it means |
|---|---|
| Power LED on the shield lit, the RGB LED of the Zero dark, not even a blue flash | most likely the servo cable is turned round: switch off and turn the plug |
| Blue flash, then red | the Zero runs but gets no signal: cable, port, receiver or transmitter |
| Blue flash, then green | a signal arrives; if start and horn do nothing, check that the cable is in **S4** |

- No sound at all: look at the lights above and check that the transmitter is on (what the LED colours mean: `controls.md`).
- Sound over USB only does not exist by design: the amplifier needs the receiver's 5 V.
- Firmware says `sets: no PSRAM`: the module is not an N8R8 (`first-install.md`).
- More: `first-install.md` and `user-guide.md` have their own "When something does not work" sections.
