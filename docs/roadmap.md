# Roadmap: what is open

Status: 2026-12-05. The one place for everything that is still open: decisions, checks on hardware and the plans for
later. What has been done is in the short list at the end ("Done"), with a pointer to the document that describes it. The
other documents describe what exists and link here for what is missing. Ideas that were dropped, with the reasons (among them Wi-Fi for the sets and the firmware, in favour of Bluetooth), are in
`rejected-ideas.md`.

## Next

| Item | Where | Notes |
|---|---|---|
| Speaker for the model | `speaker-measurement.md` | 40 mm or a production candidate (for example 21 mm). The box is done (30 ml best, 15 ml close); more would come from another speaker or amplifier, not from the box |
| Long power test with the motor running | `bringup.md` | does the servo-port 5 V hold with the module and the motor together |

## To check on hardware

- **Current:** the current of the module with the receiver and with USB at the same time (the OR-ing diode D2), and at the final volume and speaker.
  57 mA idle and 105 mA at full throttle were measured earlier on the breadboard with `MASTER_VOLUME` 0.6 and the 40 mm speaker.
- **MAX98357A at 22.05 kHz:** the datasheet does not list 22.05 kHz as a supported sample rate, yet the prototype
  plays fine at it, and so does the bare chip on the first rev A shield (checked by ear on 2026-11-21, not measured).
  Keep an eye on it in the long run; 44.1 kHz would be the fallback.
- **Lower sockets** (option, open): 3.5 mm female strips with short pins would make the stack about 5 mm lower; try one pair first (`shield-pcb.md`, "lower sockets").
- **The loaded layer** of the truck sound (`LOADED_GAIN`, `LOADED_RATE_SCALE`): set from measured values, not by ear.
- **`engine_diesel`** (an earlier variant): the firmware never ran on hardware; its recording is the default set `13_diesel_car` (`user-sounds.md`).
- **The Bluetooth window of 90 s:** whether it is enough in use (the quiet start itself is confirmed on the module with 0.2.0, 2026-11-29;
  `ble-link.md`).

## Sound features not done yet

- Stalling by itself after a long idle (idea from 2026-11-03; the timeout is open). `start-stop-horn.md`
- A reverse beeper. Reverse itself is detected already (no upshift while reversing, `RC_REVERSE_SIGN`).
- Re-tune the sounds once the speaker is chosen; it changes which frequencies matter.
- Better recordings: CC0 loops of a truck diesel at several rpm with mid-frequency content, or own recordings to
  extract grains from (`sound-research.md`); more layers by rpm from better recordings (`layers-design.md`), and a loaded
  axis for the layers if the layered sound lacks it.
- `make_default_sets.py` and `make_user_sounds.py` do not read `layers` (no default set uses them).
- Free transmitter controls for later sound functions: R3, K2..K4 (`controls.md`).

## Later (development outlook)

Not started; recorded so the design does not block them.

- **A guide to the CyberBrick app, two ways** (noted 2026-11-24, not written). Today there is only the import of the ready configuration
  `Truck_with_Engine_Sound_Data.json` (`getting-started.md`, step 5). The guide would offer (a) that import, and (b) for someone who wants to keep
  their own configuration, the two things to add by hand: on the receiver the **Code** module "Sound data" (`cyberbrick-code/uart_forward.py`),
  which sends from the servo port **S4**, and the event that starts it after power-up (left stick left / right, L2: centre 600, dead zone 100;
  `controls.md`, "How the program starts by itself"). It should name what the transmitter and the receiver need to have free: S4, the L2 channel,
  and the controls of the ignition (3-position switch, L1) and of the horn (R1). It should use pictures of the app.
- **First install of a new module from the web page** (design 2026-11-26, nothing built): flashing a blank module from Chrome or Edge, without
  PlatformIO (`web-install-design.md`). The trial waits until a spare blank ESP32-S3-Zero-N8R8 is available. Its files would be added to the build
  job that already publishes the released firmware beside the page (`firmware-release.md`).
- **A choice of firmwares on the web page, and a speaker test from it** (idea, 2026-12-05; not designed, nothing built). Today the page offers one
  released firmware and **From a file...** (`firmware-release.md`). It could also offer older released versions of `engine_sets`, and test programs such
  as `speaker_sweep` (`speaker-measurement.md`). **Warning: this way the module can be broken.** A firmware written over the link may not allow the
  next update over Bluetooth (or over the page's USB link) any more; then only the USB cable with PlatformIO brings the module back. Of the programs in
  this repository only `engine_sets` has the link to the page, so `speaker_sweep` or `test_tone` written from the page would certainly cut it off; a
  new version of `engine_sets` allows updates only if its link works, which is not known until it has been tried on a module. Therefore: offer only
  versions that were tried on a module including a further update over Bluetooth after them; for the speaker test prefer a command inside
  `engine_sets` with a button on the page (the same signal, no change of firmware).

  Which builds of `firmware/platformio.ini` come into consideration (all built on 2026-12-05; the app slot of the module is 1.57 MB, and the page and
  the module accept any ESP32-S3 image). **None but `engine_sets` has been written over Bluetooth or tried that way.**

  | Build | What it is | File size | Can be written over Bluetooth (from `engine_sets`) | Bluetooth afterwards | For the offer |
  |---|---|---|---|---|---|
  | `engine_sets` | the module's firmware | 1.11 MB | yes, tried | yes, if the new version's link works | yes: released versions |
  | `speaker_sweep` | sweep for measuring the speaker | 0.28 MB | it fits; not tried | **no, cable only** | candidate, better as a command in `engine_sets` |
  | `test_tone` | 440 Hz tone, checks amplifier and speaker | 0.28 MB | it fits; not tried | **no, cable only** | candidate, better as a command in `engine_sets` |
  | `pulse_measure`, `uart_probe` | diagnostics of the input | 0.26, 0.28 MB | they fit; not tried | **no, cable only** | no: they report only on the USB serial port |
  | `engine`, `engine_pulse`, `engine_diesel`, `engine_truck` | earlier engine firmwares | 0.28 to 0.60 MB | they fit; not tried | **no, cable only** | no: history, their sounds are sets today or were dropped |
  | `engine_gears`, `engine_lab`, `engine_demo` | earlier experiments with sounds (built for another partition table) | 0.81 to 1.17 MB | they fit; not tried | **no, cable only** | no |
  | `engine_real` | a start-up and idle loop from a recording | 0.50 MB | it fits; not tried | **no, cable only** | no: the recording has an unknown licence and must not be published |

  To keep Bluetooth after any other build, the link to the page would have to be added to it first.
- **Bluetooth name: own name and the end of the module's address** (idea, 2026-12-05; not built). Today (since 2026-12-06) a module is `CB SND`, or
  `CB SND-<name>` once a name was set (up to firmware 0.2.2: `CBSound`, `CBSound-<name>`) on the page (`ble-link.md`), so several unnamed modules look the same in the browser's list. Proposed: **own
  name (at most 8 characters, as today), a dash and the last two bytes of the address, at most 14 characters in all**, for example `Tatra-b6:34`;
  without the `CB SND-` prefix (the page finds the module by its Bluetooth service, not by the name). A module without an own name is
  `CB SND-b6:34` (decided 2026-12-05). **The short name is `CB SND` everywhere**, as printed on the rev B board (decided 2026-12-05): the firmware, the page
  and the documents use it since 2026-12-06 (not yet in a release). Over Bluetooth it may be written `CB_SND` instead
  (`CB_SND-b6:34`), if the space turns out to be a nuisance; to be decided when it is tried. **Open:** which address the end is taken from (the MAC address printed during flashing, here `b6:34`, or the Bluetooth
  address of the ESP32-S3, which is that plus 2). The user must be able to find the name without tools: the page shows it when the module is
  connected (over USB too), and it can go on a label on the model.
  **The page** (approved 2026-12-05 on a trial copy with the simulated module; nothing of it is in `web/`): in the box "On the module", under the
  heading, always visible, "Module name over Bluetooth:" with the whole name in large type and a button **Change** (it replaces the button "Module
  name"); under it a short hint, and after a change the note that the new name is used over Bluetooth after the next power-up of the receiver. **Change**
  opens a small panel on the page (changed 2026-12-06, instead of the browser's question window): a field for the own name only (up to 8
  letters, digits, `-` or `_`), a line saying that the module adds the end, a preview of the whole name, a **warning that the new name is used only
  after the module is switched off and on**, and the buttons **Write to the module** and **Cancel** (the same wording as for the sets). Write sends
  and stores the name at once over the open link; Cancel sends nothing. An empty field removes the own name (with the firmware of this version). **Firmware work:** report the end of the address in `@info`, advertise the new form, and accept an empty `@name` (today it is
  refused).
  **The user guide** (with the same version): describe the setting of the name in `user-guide.md`: **Write to the module** sends and stores the name at once over the open
  link, and **the change takes effect only after a restart** of the module (switch the receiver off and on).
- **Say that a new module name needs a restart** (decided 2026-12-05; done 2026-12-06 in `web/index.html` and `user-guide.md`; for today's name `CB SND-<name>`, without waiting for the
  new one):
  - `user-guide.md`, a section "Name of the module" before "Update the firmware": "The button **Module name** in the box **On the module** gives
    the module its own name (1 to 8 letters, digits, `-` or `_`), useful with several modules. **Write to the module** sends and stores it at once over the open link;
    **Cancel** keeps the old name. Over Bluetooth the module then shows as `CB SND-<name>`, but only **after you switch the
    module off and on**. The module has no switch of its own: switch the receiver off and on, and unplug the USB cable if one is connected.
    Windows may show the old name for a while."
  - the page, a panel under the button **Module name** (changed 2026-12-06, instead of the browser's question window): a field for the name
    (1 to 8 letters, digits, `-` or `_`), a preview line "Bluetooth will show: <full name>", the **warning** "The new name is used only after you
    switch the module off and on.", and the buttons **Write to the module** and **Cancel**. With today's firmware the button Write is off while the
    field is empty (the module refuses an empty name).
  - the page, a message after the write: "Name stored. Switch the module off and on; then Bluetooth shows it as <full name>." The page puts in the whole
    name the module will be seen under, the default one or the user's: today `CB SND-Tatra` after naming it `Tatra` (an empty answer keeps the name,
    so there is no way back to the default `CB SND` from the page); with the new name `Tatra-b6:34`, or `CB SND-b6:34` after an empty answer.
- **Learning the controls of the transmitter** (idea, noted 2026-11-25; not designed, nothing built or measured): today the throttle, the ignition and
  the horn are fixed in the firmware (the channels L3, L1 and R1 in `firmware/src/engine_sets/main.cpp`, their rest values and thresholds in
  `firmware/include/config.h`; `controls.md`). The module would instead watch all ten channels while the user moves a control, and keep the channel,
  the rest value and the threshold in NVS; the web app could show the result on a page "Controls". How the learning
  would be started is open: there is no setup mode on the transmitter (`rejected-ideas.md`); starting it from the web page, in the same session as
  the sounds, is one way (not decided).
- **Shield revision ID by a resistor** (considered 2026-11-16, not planned). A resistor (or a divider) on the shield on a free pin of the Zero's right
  column, read by the firmware at start (ADC), would tell one firmware which shield revision the Zero is plugged into; no resistor (breadboard) would mean
  "prototype" and the default setting. The firmware runs on the Zero, which can be moved between boards, so the ID belongs to the shield. Not worth it
  while the shield does not change in function: rev A and rev B do not differ in a way the firmware must know, so rev B gets none. Add it to the first
  revision whose pin assignment, gain or inputs differ; keep a free pin for it when that board is designed.
- **Revisions for the printed parts** (to consider, noted 2026-11-14; the solder stand was changed on 2026-11-22: a thicker base and grooves for rubber
  bands, no revision letters yet): the speaker box, its cap and the solder stand (`hardware/speaker_box/`, `hardware/solder_stand/`) could get revision
  letters like the shield (rev A, ..., git tags `hw-speaker_box-revA` and so on) once printed copies need telling apart, perhaps with the revision
  embossed in the part (a small text in the OpenSCAD model). Until then git alone tracks them.
- **USB audio** (the Zero as a USB speaker for the PC, to compare the same sound from the PC and from the module): tried on 2026-11-08, does not work with
  the current Arduino core; parked until a move to core 3.x (`rejected-ideas.md`).
- **Spare inputs** on the shield (IO10..IO12 on a cable connector), only if a use turns up (`shield-pcb.md`).
- **Iteration 3** of the board with the ESP32-S3 itself instead of the Zero, only if size or cost demands it.
- **A variant for a classic RC receiver** (between receiver and ESC), not needed for CyberBrick (`shield-pcb.md`).

## Done

The detail is in the document named at the end of each line.

- **Solder stand, third iteration** (2026-11-23): the base with the grooves for rubber bands, two sockets and one loose insert for J1 (pins out: J1 on the Zero side, one pass; pins in: J1 on the opposite side, two passes), printed and works, both variants tried; the J1 pins have to be held in place by hand first and then the board is put into the stand (`shield-pcb.md`, `hardware/solder_stand/`).
- **Choose the engine sound** (2026-11-14): the choice is left to the user; the candidates became the default sets of the sets app, with the shift sound in all
  of them (`user-sounds.md`, `sound-research.md`).
- **The other four rev A boards** (2026-12-05): J1, J3 and J4 soldered, an ESP32-S3-Zero fitted in each, `engine_sets` 0.2.2 and the default sets
  written by cable; all four play, so all five boards of the order work (reported by the owner; `shield-pcb.md`, "Revisions").
- **Shield: approve and receive, first power-up** (ordered 2026-11-13, delivered 2026-11-20, the first rev A board works since 2026-11-21): J1, J3 and J4
  soldered, USB and the receiver connected at the same time, the Zero clears the parts under it, sound. The servo cable must go to S4 (`shield-pcb.md`
  "First power-up of rev A").
- **User-changeable sounds** (planned 2026-11-08, working on the module since 2026-11-15): sound sets in the data partition, a web page (Web Serial) that
  lists, tests, edits, writes and deletes them, spoken names, default sets (`user-sounds.md`, `user-guide.md`).
- **Download of the released firmware** (2026-11-29): the page downloads the released version and writes it, tried on the real module over Bluetooth;
  a version is released by naming its tag in `firmware/RELEASE`, the first one is 0.2.0 (`firmware-release.md`).
- **Firmware check and update on the web page** (2026-11-22): the version is shown; the update goes over USB and Bluetooth into the other app slot, with a
  file the user chooses, checked and confirmed first. Not by esptool-js: the page's own protocol (`@fwput`, `@fww`, `@fwend`) was simpler and is tried on the
  real module (`ble-link.md`).
- **Sound sets and firmware update over Bluetooth Low Energy** (2026-11-22): in the one firmware `engine_sets`; a window of 3 minutes after the power-up, a
  spoken random PIN (digits that are easy to hear), a name of the module, reconnecting, a restart after a change; no trigger from the transmitter
  (`rejected-ideas.md`); since 2026-11-28 the window is 90 s and the PIN is spoken only on a connection, see "To check on hardware"
  (`ble-link.md`). Why Bluetooth rather than Wi-Fi is in the same document.
- **Sample layers by rpm** (2026-11-22): several loops at different steady speeds, crossfaded; sets without them play as before; the page edits and previews
  them (`layers-design.md`).
- **Overall volume of the module** (2026-11-22): `@volume`, kept in NVS, a slider on the page (`ble-link.md`, `user-guide.md`).
- **Set numbers without the hard to hear digits 5, 7, 9** (2026-11-22): the default sets are 01, 02, 03, 04, 06, 08, 10 and 13; the page gives only such numbers
  (`user-sounds.md`).
- **Spoken names and the PIN made clearer for the 40 mm speaker** (2026-11-22): `tools/voice_clarify.py`, the same chain in the page (`ble-link.md`).
