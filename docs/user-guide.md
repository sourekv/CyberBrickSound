# Sound module configuration: user guide

How to see, try, change and add the engine sounds of the CyberBrickSound module with the web app
(`web/index.html`, a web app). The pictures are made by `tools/make_guide_images.py` from the app's simulated module, so they
can be remade after any change of the app. How the sets and the protocol work inside: `user-sounds.md`.

## Start: you have the board and the speaker

The module (the shield board with the ESP32-S3-Zero and the amplifier) and the speaker are ready, with the firmware and the default sets in the
Zero (a new module: `first-install.md`). Two things to do: set up CyberBrick to work with the module, then connect and switch on.

### Set up CyberBrick to work with the module

The module hears the channels only if the receiver runs our configuration, and the transmitter has to carry the same one (each uses its own part of it).

1. Download `Truck_with_Engine_Sound_Data.json` (in this repository, `docs/cyberbrick-config/`).
2. In the CyberBrick app **import** the file.
3. Use *Send to Device* **twice**: once for the **transmitter** and once for the **receiver**. More, and how to check it: `cyberbrick-setup.md`.

Do it before the first drive with the module. After that the receiver sends the channels by itself every time it is switched on, and the
configuration stays in the devices until you send another one (for example the stock truck, `Truck_stock.json`).

### Connect the module and switch on

1. **The speaker:** plug its JST SH cable into **J2** on the board.
2. **The servo cable:** from **J1** on the board to the receiver's **S4** header, **S, V, G in the same order on both ends** (not another port, and
   not turned round; with the cable turned round the module does not start, nothing is damaged; with J1 on the underside of the board, the pins in, the plug sits under the board and needs about 5 mm of room, `getting-started.md`, step 6):

   ![The servo cable from J1 to S4 of the receiver](wiring-cable-photo.jpg)
3. **Switch on** the transmitter and the truck, in any order. After a second or so the module is ready; the engine stays silent until you turn
   the ignition on or drive off (`controls.md`).
4. **Change the sounds** from here on: the steps below, over USB or, for 90 seconds after the receiver is switched on, over Bluetooth.

The Zero's LED tells how it goes: blue flash then **green** means data arrive; **red** means no signal (cable, port, transmitter); **dark** with
the power LED lit on the board means the servo cable is turned round. More in `getting-started.md` (steps 4 to 7 and "When something does not work").

## What you need

- A computer with **Chrome or Edge** (version 89 or newer; Windows, macOS, Linux or ChromeOS). Safari, Firefox and
  browsers on phones and tablets have no Web Serial, so the app cannot reach the module there.
- The module with the **`engine_sets` firmware**, connected to the computer with a USB-C cable. A new module gets the firmware and the
  default sets first: `first-install.md`.
- Open `web/index.html` in the browser (from disk, or from a web server when the project publishes it).

## The steps

![How to use](guide/01-how-to-use.png)

1. **Connect** the module. 2. **Test** the sets you have. 3. **Activate** the one you want. 4. **Copy** or **Edit** a set to
make your own. 5. **Write** it to the module.

## 1. Connect

![Start of the app](guide/02-start.png)

Press **Connect over USB** and choose the module's USB port in the browser's list (on Windows it is named like
"USB Serial Device (COM5)"). When it works the line next to the button reads "Connected, firmware 0.1.0+..., built
..." and the list of sets appears. The firmware version is in the box **Firmware**.

**Over Bluetooth** (without a cable, with the module in the model): switch the receiver on, press **Connect over Bluetooth**
within 90 seconds and choose the module: `CB SND-b6:34` (the end of its address differs from module to module), or `Tatra-b6:34` if you gave it your own name (see "Name of the module"; a module with the firmware 0.2.2 or older is `CBSound`, or `CBSound-<name>`). Only then the module sounds two tones and says a four digit PIN, twice; type it into the field that appears under the
buttons (once the right PIN is accepted, the module does not say the rest). After you
have written or deleted a set the module restarts and Bluetooth stays off until you switch the receiver off and on again.
Needs Chrome or Edge with Bluetooth in the computer. USB works at any time.

The PIN is made only of the digits 0, 1, 2, 3, 4, 6 and 8: the digits 5, 7 and 9 are hard to tell apart on the small speaker
(five and nine rhyme, six and seven begin alike) and are therefore not used. If you do not catch the PIN, wait: the module
repeats it every 40 seconds until it has been entered.

**Simulated module** lets you try the whole app without hardware: it holds the default sets, everything works, and
nothing is written anywhere. Changes are gone when you close the app.

While the app is connected the engine on the module is **silent** and the BOOT button does nothing; the engine
comes back a few seconds after your last action. The module may restart when the app connects, and then speaks the
number of the set it starts with: that is normal.

### Volume of the whole module

The slider **Volume** above the list of sets sets the overall loudness of the module (0 to 100 %, steps of 5). It is kept in the module (not in
the sets; it stays when sets are written), and 60 % is the level the module had before the volume could be set. It acts on the whole sound: engine,
starter, horn and shift; the spoken names and the PIN are at full level already, so they follow it only downwards. You hear a change with the next
**Test**. Each set also has its own **Level** in the editor (loudness of that set relative to the others).

### Name of the module

With several modules, each one is told apart by its name over Bluetooth. Without any setting a module is `CB SND-` and the **end of its own
address**, for example `CB SND-b6:34` (the same two bytes the flashing tool prints at the end of the address, `ac:27:6e:d2:b6:34`). You can
give it your own name in front of that, for example `Tatra-b6:34`.

The box **Bluetooth name** shows the whole name. **Change** opens a panel with a field (1 to 8 letters, digits, `-` or `_`) and, under it, the whole name
the module will have. **Write to the module** sends and stores the name at once over the open link; **Cancel** sends nothing and keeps the old name.
**Default** removes your own name at once, so the module goes back to `CB SND-` and the end of its address.

**The new name is used only after you switch the module off and on.** The module has no switch of its own: switch the receiver off and on, and
unplug the USB cable if one is connected. Until then the module keeps advertising the old name, and Windows may show the old name for a while
after that. With the firmware 0.2.2 or older the name is `CBSound` or `CBSound-<name>`, there is no end of the address and **Default** is off:
such a module cannot remove its name; update its firmware first.

### Update the firmware

![The box Firmware](guide/06-firmware.png)

Everything about the firmware is in the box **Firmware** above the list of sets: the version on the module, the published version and two buttons. The new
firmware goes to the module over USB or over Bluetooth, whichever you are connected by:

- **The published firmware:** **Version** offers the last three released ones, the current one preselected, and the button **Update to ...** (highlighted when the published version is newer; otherwise it reads **Write ... again** or **Go
  back to ...**). Confirm, and the page loads the file, checks it and writes it; nothing is saved on the computer. It needs internet; as long as no version
  has been released, the box says so and the button is not there (`firmware-release.md`).
- **A file of your own:** the button **From a file...**. Choose the file `firmware.bin` that `pio run -e engine_sets` makes
  (`firmware/.pio/build/engine_sets/firmware.bin`).

Either way the page checks the file, asks, shows the progress (about 30 s over USB, about a minute over Bluetooth) and the module restarts with it. The sets in
the module stay. Nothing is written without your confirmation. If a new firmware does not start, the module can only be fixed over USB:
`pio run -e engine_sets -t upload`.

## 2. The list of sets

![The sets on the module](guide/03-list.png)

Each row is one set: its number (the order of the BOOT button), name, type, size (with the share of the
module's memory for sets it takes) and folder. Under the list: the used
and free memory of the module (about 4.6 MB of sounds in all).

| Button | What it does |
|---|---|
| **Test** | The module chooses this set, says its name and plays a demo of about 25 s: the starter, the engine catching, full throttle through the gears, a release, two blips, the horn and the stop. No receiver is needed. It does **not** change which set the module starts with. (Synth sets cannot be tested in the simulated module, only on the real one.) |
| **Stop** | Silences the test at once. |
| **Activate** | Makes this the **active** set, the one the module **starts with** after power-up (the row is tinted and has the green "active" mark), and switches the module to it at once: it says the name. On the active set the button is greyed only while the module also has that set chosen. The BOOT button on the module also steps to the next set and makes it the active set. |
| **Edit** | Opens the set in the editor to change it in place. |
| **Copy** | Opens a copy as a new set, the easy start for your own: the starter, the horn and the shift sound come along and you change only the engine. |
| **Download** | Saves the set as one ZIP file (its sounds and `set.json`) on the computer: a backup, or to give it to someone. |
| **Delete** | Removes the set from the module after a question. It cannot be undone. |
| **Upload a set** | Adds a set from a ZIP file made by **Download** (or packed by you: one folder with `set.json` and its sounds). Nothing is overwritten: if the number is taken, the set gets a free one. Its spoken name is a recording and stays as it was; if it says the old number, change it (section 4). |
| **New empty set** | A set from nothing (you have to give it every sound). |
| **Refresh** | Reads the module again. |

A small green dot after a name appears only when the set chosen on the module right now is **not** the active one, for example after **Test**; a line under
the list then explains it. After the next power-up the module starts with the active set again.

**Download** and **Upload a set** work over USB and over Bluetooth; over Bluetooth they take longer.

## 3. Your own set

![The editor](guide/04-editor.png)

Open **Copy** (or **New empty set**, or **Edit**). The editor is in panels: the set itself, **Sounds**,
**Parameters**, and under them **Write to the module** and **Close**. In the editor:

- **Number**: the place in the order of the BOOT button; only the free numbers are offered.
- **Name**: what the app shows. The folder name is made from it and can be changed.
- **Type**: **sample** (your recordings: an idle loop and a loaded loop, played faster with the throttle) or
  **synth** (one of the firmware's synthesised engines with its preset). Everything else (starter, horn, shift,
  name) works the same in both.
- **Sounds**: drop a sound file on its row, or press **Choose file**. Any format the browser can play (WAV, MP3, OGG,
  FLAC, M4A, any rate, stereo or mono) is converted to what the module needs (22 050 Hz, 16 bit, mono). **Play**
  lets you hear it; loops play looped and, for the engine loops, at any rpm of the slider. The app warns about a
  length outside the usual range, clipping and a very quiet sound. What makes a good loop: the part "What a good
  sample is like" on the app.
- **Parameters**: loudness, the wind-down time after the ignition goes off, the virtual gearbox, the playback rate
  range, the loaded loop's speed and gain, and the **speaker EQ** (none, the one tuned for the 30 ml box, or the
  one already in the set).

Then **Write to the module**. Only the changed sounds are written, so a small edit is quick. When it is done the
set is in the list; use **Test** to hear it on the module.

## 4. What the module says for a set

![The spoken name with its panel open](guide/05-name-row.png)

It is spoken once, when the set is chosen. **By default it is only the number** ("Eight."), taken from the app, with
nothing to download, and it changes by itself when you change the number. It is the first row under **Sounds** in the
editor of the set. For your own words:

1. Press **Change**. A panel opens under the row.
2. **Write** the words ("Eight. Detroit sixty."). The field starts with the words of the present name; if it has none,
   with the number in words and the name of the set. English; write numbers as words.
3. Press **Convert to speech**: the app makes the sound with the Piper voice and plays it on the computer. The first
   time it **downloads** the voice (about 63 MB) and its programs from the internet, after asking; the text stays on
   your computer. "What is downloaded and used" names the projects and their licences.
4. Press **Use in this set**. The panel closes and the row shows the new name. **Cancel** keeps the old one.
5. **Write to the module** (at the bottom of the editor) writes it together with your other changes; **Test** in the
   list lets you hear it on the module. Until then the row says that the module does not have it yet.

Instead of text, the panel offers **Record** (say it into the microphone; the app cuts the silence and sets the level),
**Choose file** (a recording you made elsewhere, also by dropping it on the row) and **Number only**; each is taken
over with **Use in this set** in the same way. The words that were converted are kept with the set.

Words and recordings of your own are **not** replaced when you change the number, and they say the old number: make
them again, or press **Number only**. A **copy** of a set also keeps the spoken name of the original.

## When something does not work

| What you see | What to do |
|---|---|
| "This app needs Chrome or Edge on a computer." | Open the app in Chrome or Edge on a computer. |
| The module is not in the list of ports | Check the cable (some are charge-only) and try another USB port. |
| "No port chosen." | You closed the list without choosing; press Connect over USB again. |
| The port cannot be opened | Another program or browser tab holds it (a serial monitor, an upload from PlatformIO, a second copy of the app). Close it, then connect again. The same applies the other way: flashing the firmware from the computer fails while the app is connected, so press Disconnect first. |
| Bluetooth: "No compatible devices found" in the browser's window | The module is not advertising: the 90 s after the power-up are over, a change has been made since then, or it is still connected to another tab, window or device (it then repeats the PIN). Close those, switch the receiver off and on and connect again. |
| "the module does not answer (is the engine_sets firmware on it?)" | The module has another firmware. Flash `engine_sets` (`pio run -e engine_sets -t upload`, and `-t uploadfs` for the default sets), see `user-sounds.md`, "Trying it". |
| "Not enough room" | Delete a set you do not need, or use shorter sounds. A set takes about 0.2-0.6 MB. |
| A write stops half way | Press Write to the module again; the file is replaced only when it has arrived whole. |
| Convert to speech does not work | It needs the internet and a browser that can run it (Chrome, Edge). Without it use Number only, Record or Choose file. |
| The module speaks a set name when the app connects | Normal: the module restarts when the port is opened and says the number of the set it starts with. |

## What is not in the app yet

Help with finding the loop points of a recording.
