# First install of a new module

How to put the firmware and the default sound sets on a new module, from nothing. After this one time, everything else
(sets, the volume, a new firmware) can also be done from the web page, over USB or over Bluetooth (`user-guide.md`,
`ble-link.md`). Two ways, both over the USB cable: from the web page (the easy one, nothing to install) or with PlatformIO.

## From the web page

You need a Waveshare **ESP32-S3-Zero-N8R8** (8 MB flash, 8 MB PSRAM; the basic Zero with 2 MB PSRAM does **not** work and the installer
cannot tell them apart), a USB-C data cable and **Chrome or Edge** on a computer.

1. Connect the module and open **https://sourekv.github.io/CyberBrickSound/**.
2. Open the box **New module** and press **Install**. Choose the module's port. Normally that is all.
   Only if no port appears: close other tabs and programs that use it; if that does not help, hold the button **B** on the module,
   press and release **R**, release **B**.
3. Choose **Install CB SND**. The dialog asks "Do you want to erase the device before installing CB SND?": leave the box **unticked**.
   Erasing is not needed, and on a used module it also removes its name and volume. Confirm; it takes about 2 minutes.
4. Unplug the module and plug it in again, then **Connect over USB** on the same page: it shows the version and eight sets.

This is for a new module. On one that already works it would replace its sound sets with the default ones: use the box **Firmware** instead. Then continue
with "Check that it works" (the sound) and "What next".

## With PlatformIO

The other way, and the backup: if a firmware does not start, this or the box **New module** fixes it.

### What you need

- **The module:** a Waveshare **ESP32-S3-Zero-N8R8** (8 MB flash, 8 MB PSRAM). Waveshare has it in two versions:
  - SKU **33549**: N8R8 with the pin headers soldered on (the "-M" version, for the shield sockets);
  - SKU **33879**: N8R8 without headers.

  The basic ESP32-S3-Zero with 2 MB PSRAM does **not** work: the firmware says `sets: no PSRAM (an N8R8 Zero is needed)`.
- **A USB-C data cable** (not a charge-only one) and a computer with a free USB port.
- **PlatformIO** to build and write the firmware: the VS Code extension "PlatformIO IDE" (the easiest), or on the command line
  `pip install platformio` (then `pio` works in a new terminal). The first build downloads the ESP32 platform (`espressif32@6.9.0`) and the
  Arduino framework, so it needs the internet and a few minutes.
- **Python 3 with `numpy`** to make the default sound sets (`pip install numpy`). Nothing else is needed: the spoken names of the
  default sets are in the repository, so you do not need Piper.
- **Git** to get the repository (or download it as a ZIP from GitHub and unpack it).
- **A driver for the USB port:** normally none. The Zero shows up as a "USB JTAG/serial debug unit", which Windows 10 and 11, macOS and Linux
  know; an older Windows may need the driver from Espressif.
- **Chrome or Edge** for the web page afterwards (not Safari or Firefox).

Get the repository (`git clone`) and open a terminal in it.

### 1. The firmware

```powershell
cd firmware
pio run -e engine_sets -t upload
```

`engine_sets` is the one firmware (sounds as sets, the web link over USB and Bluetooth). PlatformIO finds the port itself and
writes the firmware; at the end it says `SUCCESS`. About one minute the first time.

**No port found?** A brand new Zero should appear as a "USB JTAG/serial debug unit". If it does not, put it into the
bootloader by hand: hold the button marked **B** (BOOT), press and release **R** (RESET), release **B**, and run the command again.
Another program that holds the port (a serial monitor, a browser tab with the web page connected) also blocks it: close it.

### 2. The default sets

The firmware starts with no sets and then plays a built-in sound. The sets are written to a separate data partition:

```powershell
cd ..
python tools/make_default_sets.py
cd firmware
pio run -e engine_sets -t uploadfs
```

`make_default_sets.py` builds the eight default sets (`01_truck` ... `13_diesel_car`, about 2.5 MB) into `firmware/data/sets`; `uploadfs` writes
the whole data partition (about 5 MB, 40 seconds) and restarts the module. It overwrites all sets, so do it only on a new module or when
you want the default sets back.

## Check that it works

- **The log** (PlatformIO way): `pio device monitor` (115200) shows at start `cyberbrick_sound engine_sets 0.1.0+<hash>`, `sets: 8 found` and the name of the set that
  is chosen. Close the monitor afterwards.
- **The sound:** the module speaks the number and the name of the set (for example "One. Truck.") and, with the speaker, you hear it. The amplifier is
  powered only from the receiver, so with USB alone you hear **nothing**: connect the servo cable to the receiver's S4 and switch the receiver on
  (`shield-pcb.md`, `controls.md`; the receiver needs the configuration `docs/cyberbrick-config/Truck_with_Engine_Sound_Data.json`).
- **The web page:** open the web page (or `web/index.html`) in Chrome or Edge, press **Connect over USB**, choose the module's port. It shows "Connected, firmware
  0.1.0+<hash>" and the list of sets. **Test** plays a set.

## What next

- **Your own name and volume:** **Module name** and the **Volume** slider on the page (60 % is the default).
- **Without a cable from now on:** switch the receiver off and on; for 90 seconds the module can be reached over Bluetooth (**Connect over Bluetooth** on
  the page; the module then sounds two tones and says a PIN). Sets and a new firmware go the same way: in the box **Firmware**, **Update to ...** for the published version
  (`firmware-release.md`), or **From a file...** with `firmware/.pio/build/engine_sets/firmware.bin` from `pio run -e engine_sets` (`ble-link.md`).
- **Your own sounds:** `user-guide.md`.

## When something does not work

| What you see | What to do |
|---|---|
| `pio` cannot find the port | A data cable, the bootloader by hand (above), another program holding the port. |
| `sets: no PSRAM (an N8R8 Zero is needed)` in the log | The module is the basic ESP32-S3-Zero without the 8 MB PSRAM: use the N8R8 version. |
| `sets: no file system in the data partition` or `no /sets folder` | `uploadfs` has not been done: step 2. |
| The page says "the module does not answer" | The module has another firmware or the port is held elsewhere: step 1, and close other programs. |
| The module starts and is silent | USB alone does not power the amplifier: the receiver must be on and the servo cable in S4. |
| A firmware that does not start after an update over the link | Fix it over USB: the box **New module** on the page (it overwrites the sets), or `pio run -e engine_sets -t upload` (the bootloader is in the chip's ROM and always works). |
