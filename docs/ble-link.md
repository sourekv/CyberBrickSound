# Bluetooth link

Status: 2026-11-29. Part of the one firmware `engine_sets` (decided the same day: no alternative variants, nothing from
the older firmware is out in the world). It started as a prototype; the idea and the arguments are in `roadmap.md`
("Sound sets and firmware update over Bluetooth Low Energy"); this is what is built, how it behaves and what it showed.
USB stays as the basic and the backup way, see below.

## How it works for the user

Switch the receiver on. For **90 seconds** the module can be reached over Bluetooth, and says nothing about it. On the page
choose **Connect over Bluetooth** and pick the module by its name (`CB SND-b6:34`, or `<own name>-b6:34`: the end of the module's address; up to firmware 0.2.2 `CBSound` or `CBSound-<name>`); the module then sounds two tones and says a
four digit PIN (twice); enter the PIN. It does everything the USB link does (list, test, read, write, delete the sets). If
something was written, deleted or renamed, the module restarts after the page has left and Bluetooth stays off until the next power-up of the receiver;
otherwise the page may connect again within the 90 seconds.

## What was built

- **One firmware, `engine_sets`** (`pio run -e engine_sets -t upload`): Bluetooth is in it (`-DBLE_LINK_ENABLED=1` in
  `platformio.ini`; `=0` leaves it out). The firmware grows from 0.46 MB to 1.1 MB of the 1.5 MB app slot.
- **`firmware/include/ble_link.h`**: `BleUart`, a `Stream` over a Nordic-UART-like GATT service
  (service `6E400001-B5A0-F393-E0A9-E50E24DCCA9E`, RX write `...0002...`, TX notify `...0003...`). The Arduino core's own
  BLE library (Bluedroid), no download.
- **`SetLink` runs unchanged over it** (`SetLink::attach(Stream*)` in `set_link.h`): the same `@` commands as over USB.
  The end of a session (`@select`, `@demo`, `@stop`, changed files) is handled by one function, `applyEnd()`, for the
  USB and the Bluetooth link.
- **Advertising window:** the module advertises for 90 s after power-up (180 s until 2026-11-28) and stays connected as long as the page is.
- **Page:** a `BleTransport` next to `SerialTransport` and the simulated module (`web/index.html`), a button "Connect
  over Bluetooth" (only shown where the browser has Web Bluetooth). The rest of the page is unchanged.

## What it showed

- Chrome/Edge on Windows connected to the module, listed the sets and read one (2026-11-22, the project owner).
- **Reading a set of about 0.5 MB (08 Retro, the Edit button) took about 20 s**, so about 25 kB/s. That is usable for
  sets (the seven default sets are 2 MB, a layered set 0.5 MB). Writing and the firmware update were timed later: see below.
- The firmware of 1.1 MB went over this link in 59 s (18 kB/s), see "Firmware update over the link".

## What was open after the first prototype (state 2026-11-22, history)

Everything the first prototype lacked is done or decided: the PIN, the name, the window of 3 minutes after the power-up, leaving the
session (restart after a change), writing sets and the firmware update. What stays open:

- **Firmware update over Bluetooth and USB: tried on the real module** (see the last sections); until then it has the risk that a
  new firmware that does not start can only be rescued over USB.
- **No trigger from the transmitter**: dropped (see "Trigger from the transmitter").
- **The firmware is one**: Bluetooth is part of `engine_sets`; there is no variant without it (it can be left out with `-DBLE_LINK_ENABLED=0`).

## Several modules: name and PIN (decided 2026-11-22, built)

- **Name of the module** (for example `Truck`, up to about 8 characters, because it goes into the BLE advertising
  of 31 bytes: `Truck-b6:34`; no name: `CB SND-b6:34`). The end of the address is the last two bytes of the address that the flashing tool prints. Kept in **NVS** (`Preferences`), not in the file system: `uploadfs` rewrites the whole data
  partition and would erase it. Set with a new command `@name <text>` from the page, reported in `@info`
  (`name=...`); the page shows it in the device list and in its status line. The module may speak it on entry.
- **PIN at the level of the protocol**, not the operating system's pairing: the first command of a session must be
  `@auth <pin>`, otherwise every command except `@hello` and `@info` answers `@err auth`. It works the same over Bluetooth
  and USB; over USB it is not needed (a cable is physical access) and stays off. Chosen over BLE passkey pairing because
  it needs no handling in the operating system and no stored bond, and it is easy to test.
- **The PIN is random for every service session and spoken by the module** when the service starts: "Bluetooth. Truck.
  PIN four two seven one." Nothing to remember or to write down, only someone standing at the model hears it, and with
  several modules each says its own name and PIN. The page asks for it after connecting. (A fixed PIN set over USB
  could be a fallback.)
- **Open at that time (since settled, see below):** how the spoken digits are made (the numbers of the sets are spoken from `number_names.js`; digits would need
  the same, as short clips in the firmware or as spoken numbers), the length of the PIN (4 digits is enough against
  someone passing by, the service is up for minutes only), a limit on wrong PINs (for example 3, then the service
  closes), and what happens when the module is mute.

## USB stays (decided 2026-11-22)

USB remains the basic and the backup way: the same protocol, no PIN, `pio` as before. It is also the way to the first
flash and the rescue when a firmware does not start (the bootloader is in the chip's ROM), and the way back after a
firmware update over Bluetooth into the other app slot.

## The prototype with name and PIN (2026-11-22)

`engine_sets` has `@name` (NVS), `@auth <pin>` and `auth=`, `name=` in `@info`; a random 4 digit PIN per power-up,
spoken with digit clips from `/voice/d0.wav .. d9.wav` (`tools/make_voice_digits.py`, written by `uploadfs`) when the
advertising starts and every 40 s until the page has authenticated; 3 wrong PINs lock the Bluetooth link until restart;
after a disconnect the PIN is spoken again and the advertising window is renewed. The page asks for the PIN after
connecting over Bluetooth and has a "Module name" button. The PIN is also printed to the USB serial log.

## Tried without USB (2026-11-22)

The module powered only from the receiver (no USB), the spoken PIN, the page connected over Bluetooth and showed
"Connected over Bluetooth to Truck, firmware 0.1.0+f5d134c-dirty". The name (set over USB with `@name`, shown as
`CBSound-Truck`) and the PIN work. Windows may keep the old name of a device that was paired before (it showed
"CBSound" until the name was set). The advertising window of 3 minutes after power-up ended once before the page was
opened: the module must be restarted then (a real version needs a trigger from the transmitter instead).

## Writing a set over Bluetooth (2026-11-22)

A copy of the set 04 diesel (205 kB) was written to the module over Bluetooth, no USB: **12 kB/s, 17 s in all**. The first
try, with blocks of 200 bytes written with response, ran at only 1 kB/s (every write waited for its acknowledgement,
hundreds of ms): about 3 minutes for the same set, and an interrupted write left an empty folder (the module creates
it at the first `@put`; the files appear only when each transfer has ended with a right CRC). The page now writes
without response in blocks of 240 bytes (halved when the stack refuses), which gave the 12 kB/s. Reading was 25 kB/s
before. The page also got a progress bar with percentage, size, speed and time left, and a notice with a beep when a set
is written or deleted.

So over Bluetooth: a default-size set of 0.2 to 0.6 MB takes about 17 to 50 s to write.

## Behaviour agreed after the first trials (2026-11-22, built and tried)

- **Window of 3 minutes after a real power-up**: advertising and the PIN, spoken **once** after the name of the set
  (no repeating while nobody connects). If nobody connects in the 3 minutes, Bluetooth is switched off.
- **A page connects**: the PIN is spoken again (every 40 s) until it has been entered.
- **The page leaves**: advertising off, and after 1.5 s the module **restarts** (loads the new sets, frees the memory).
  After this restart Bluetooth stays **off** (the reset reason is a software reset), so it does not speak the PIN again
  after every session. It starts again at the next real power-up of the receiver.

## Reconnecting within the window (2026-11-22, built and tried)

- **The page leaves and nothing was changed** (only looked, read sets, or the link broke): no restart, the module advertises
  again until the 3 minutes after power-up are over; the page may connect again and again. The PIN is spoken again only
  when a page has connected and not yet entered it.
- **The page leaves after a change** (a set written, moved or deleted, or the name changed): advertising off and, after 1.5 s,
  a restart that loads the changes; Bluetooth stays off after it until the next real power-up of the receiver.
- Three wrong PINs lock the link until the next power-up, in both cases.

## Quiet start and a 90 s window (2026-11-28, built; tried 2026-11-29)

Decided by the project owner; it replaces what the two sections above say about the PIN after power-up and about the 3 minutes.

- **Silent after power-up:** the module advertises, but says nothing about Bluetooth.
- **The PIN is triggered by a connection:** when a page connects, the module says the PIN, and again every 40 s until it has been entered.
  Once the right PIN has been accepted, the rest of the reading is dropped (before, it came after the page's first commands, seconds late).
  Since 2026-12-04 it starts a second after the connection, and the module counts the size and the used space of the data partition once, before it
  advertises, and again only after a change: counting it for every `@info` (about 0.48 s with a nearly full partition) stopped the sound,
  and a digit of the first reading was lost.
- **Window of 90 s** after a real power-up (it was 180 s). If nobody has connected by then, advertising stops until the next power-up; the Bluetooth
  stack stays initialised. A connected page is not cut off. Reconnecting after a session without a change works only within the same 90 s.

On the module (2026-11-29, firmware `0.2.0+bca53e2`): silent about the PIN after power-up, the page connects and the PIN works; the engine and the
horn work. Whether 90 s are enough will show in use.

## Reading a file over Bluetooth (2026-11-29, built and tried)

**Seen:** **Copy** of the set 01 failed with "/sets/01_truck/name.wav: damaged in transfer" (Copy and **Edit** read all files of a set).
**Likely cause** (from the code, not proven): the module cuts a reply into notifications and handed them to the Bluetooth stack with a fixed pause of
6 ms; a notification given while the stack has no room is lost without a word, which a slower link and a long reply (`@get`) make likely.

- **Firmware 0.2.1** (`ble_link.h`): before each notification it waits until the stack has room (`esp_ble_get_cur_sendable_packets_num`), at most 2 s;
  after that the rest of the line is dropped.
- **The page:** a file whose size or CRC does not match, or whose reply does not end, is read again, three times in all. This helps also with an older
  firmware, as long as not every try loses a piece. **Edit** and **Copy** show their progress above the list of sets from the click on.

**Tried on the real module** (2026-11-29, over Bluetooth, firmware `0.2.1+84acadf-dirty`): **Copy** of the set 01 worked and the changed copy was
written as set 13. Not recorded whether the page had to read a file again. Released for the web page as 0.2.1 the same day (`firmware-release.md`).

## The page while connecting (2026-11-29, built; connecting tried on the real module)

- **The PIN is typed into a field on the page**, no longer into a dialog of the browser. The dialog belongs to one tab; when it got out of sight, the
  module kept the connection, repeated the PIN and could not be found by a new search (seen on the module on 2026-11-29). **Cancel** gives the
  connection up.
- **A connection that breaks while it is set up** ("GATT Server is disconnected. Cannot retrieve services", seen on 2026-11-29) is made again, three
  times in all, before the page reports it. The error came back several times in a row on the public page of that day (without the retry); in the
  later tries from the new page, with USB (two connections, recorded on the module: no restart, no drop) and without it, it did not appear. The cause
  is not known; the retry has not been seen to be needed on the real module.

## How the PIN is spoken (2026-11-22, tried)

A signal of two notes (880 and 1320 Hz, 0.18 s each, made by the firmware; until 2026-12-04 a decaying 1 kHz beep from
`/voice/pin.wav`, which was hard to hear), the four digits in a row with gaps of about 160 ms (`/voice/d0.wav .. d9.wav`), a pause of 0.7 s, and
the four digits once more. Spoken when a page connects and again every 40 s until the PIN has been entered (until 2026-11-28 also once after
power-up). Once the right PIN is accepted, the rest of the reading is dropped (since 2026-12-04). Until the PIN is entered, a Bluetooth session does not silence the engine output (it had cut the
spoken PIN into pieces before). Heard whole and without a break by the project owner after these changes.

**Clearer for the 40 mm speaker (2026-11-22, "much better" by the project owner):** the spoken digits are processed by
`tools/make_voice_digits.py` (`clarify`): high-pass at 250 Hz (the speaker plays nothing useful below), +7 dB presence around
2.5 kHz for the consonants, soft compression, peak at -1 dBFS; about 5 to 6 dB louder at the same peak. The word "Pin" was replaced
by the beep. The same treatment may help the spoken names of the sets (`name.wav`), which are not processed yet.

## Trigger from the transmitter

**There is none:** the way is the window after the power-up of the receiver, the PIN spoken when a page connects, the reconnecting within the
window and the restart after a change (see above).

- **2026-11-22:** starting Bluetooth from the transmitter (the free stick R3 held for about 3 s with the ignition off, or an extra button) was dropped
  as overkill.
- **2026-11-28:** thought through again, as a setup mode started by a dedicated button, and dropped again the same day: with the PIN spoken only when
  a page connects, the start is quiet and nothing has to be started by hand. The reasons and the gestures considered: `rejected-ideas.md`.

**Digits of the PIN (2026-11-22, "much better"):** a PIN with five, six, seven and nine (5679) was hard to hear on the small speaker (five
and nine rhyme, six and seven begin alike). The PIN is now drawn only from the digits 0, 1, 2, 3, 4, 6 and 8 (2401 PINs, enough
for three tries before the lock), and the spoken digits are brought to a similar level (`equalise` in `tools/make_voice_digits.py`).

## Which spoken digits are easy to understand (2026-11-22)

Tried on the 40 mm speaker in its box (the owner, listening), English Piper voice, after the clarifying filter of
`tools/voice_clarify.py`:

| Digit | Heard | Why | Use |
|---|---|---|---|
| 0, 1, 2, 3, 4, 6, 8 | clear | different vowels and consonants | **recommended**, the PIN is made of these |
| 5 (five) | hard | rhymes with nine; the quiet fricative "f" is lost on the small speaker | **not recommended** |
| 7 (seven) | hard | begins like six, the two syllables run together | **not recommended** |
| 9 (nine) | hard | rhymes with five | **not recommended** |

The PIN never contains 5, 7 or 9. The same holds for any other thing that is only spoken: the spoken number at the start of
the name of a set ("Five.", "Seven.", "Nine.") is announced less clearly than the others, so a number given to a set by its
name text (for example "Seven. V twelve.") is the weaker way to tell sets apart; the name of the set that follows the number
is what makes it recognisable. The PIN was 5679 when this was found: "much worse", and 0, 1, 2, 3, 4, 6, 8 "much better".

**No same digit twice in a row (2026-11-22):** "two two" or "eight eight" runs together on the small speaker. The PIN is drawn from 0, 1, 2, 3, 4, 6, 8 so
that a digit is never the same as the one before it: 7 x 6 x 6 x 6 = 1512 PINs. With three tries before the lock and only the short window
after the power-up (90 s), the chance of a guess is 3/1512 (0.2 %), which is enough against someone passing by.

## Firmware update over the link (2026-11-22, built and tried)

The page (button **From a file...** in the box Firmware, until 2026-11-29 **Update firmware**) sends a firmware image over the link in use, USB or Bluetooth, with the protocol commands `@fwput <size> <crc>`,
`@fww <base64>` and `@fwend` (`set_link.h`). The module writes the image into the **other app slot** with the `Update` library (the running
firmware is never touched), checks the ESP32-S3 image header in the first block, the size and the CRC, makes the new slot the boot slot only at `@fwend`
and restarts 1.2 s after the reply. The page checks the file too (size 100 kB to 1.5 MB, header) and asks before it writes.

**Tried on the real module:** over USB (the image went at about 74 kB/s) and over Bluetooth with the spoken PIN (1.05 MB in 59 s, 18 kB/s): the module
restarted and came up as `0.1.0+32e540d`, the clean image, from `0.1.0+35d5699-dirty`. The file to choose is
`firmware/.pio/build/engine_sets/firmware.bin` (`pio run -e engine_sets`).

What the trials found: `@fwput` erases the other slot, which takes seconds, and the session timed out (3 s without a command) right after it, so the next block
was answered with "no @fwput". The time of the last command is now taken after the command has run. The page's progress bar for the update had first been
written into the editor, which was hidden: the update has its own bar under the list of sets.

**The risk stays:** there is no automatic return to the old firmware (the Arduino core's bootloader has no rollback). If a new firmware does not start, only USB
helps (`pio run -e engine_sets -t upload`; the bootloader is in the chip's ROM). The Bluetooth update therefore needs a PIN and the page warns before it writes.

## Download of the released firmware (2026-11-29, built and tried)

Besides the file chooser the page offers the released firmware: after connecting it shows the version on the module and
the published one, and **Update to ...** downloads it, checks its size and CRC, asks and sends it as above. The
firmware of the module did not have to change. How a version is released: `firmware-release.md`.

**Tried on the real module** (2026-11-29, over Bluetooth): from `0.1.0+444278e` to the published `0.2.0+bca53e2`, 1.05 MB in 1 min 7 s (16 kB/s).

## Overall volume (2026-11-22)

`@volume <0..100>` sets the volume of the whole module in percent, kept in NVS (the key `volume`, default 60 = the old fixed `MASTER_VOLUME` 0.6); `@info` reports
`volume=`. It scales the engine, starter, horn and shift (`masterVol` in `engine_sets/main.cpp`); the spoken names and the PIN digits are at full level already and follow it only
downwards (`voiceGain`). It takes effect when the session ends (the next Test). The page has the slider "Volume" under the list of sets.
Tried on the real module (2026-11-22): the firmware with the volume (`0.1.0+70170d2`) was sent over Bluetooth with the page's Update firmware, the slider then worked. With an older firmware, whose `@info` has no `volume=`, the page greys the slider out.

## Why Bluetooth rather than Wi-Fi (the original considerations, 2026-11-18)

The ESP32-S3 has BLE (no classic Bluetooth); Chrome and Edge (also on Android) have Web Bluetooth, so the page talks to the module with the same `@` commands over one GATT service, as a third transport next to Web Serial and the simulated module. Against Wi-Fi: the computer keeps its internet (so Convert to speech (with its voice download) works and the spoken name need not be limited to the index), the page stays where it is (disk or GitHub Pages, nothing served by the module, no mixed-content problem), no network to join. Against USB: slower (tens of kB/s: a set of 0.2 to 0.6 MB takes seconds to a minute, a firmware of 1 MB about a minute), Chrome and Edge only (no Safari, Firefox or iPhone), a bigger firmware (the Bluedroid of the Arduino core costs about 0.63 MB), and access control (the PIN, the window after power-up). BLE does not run all the time: it would disturb the receiver's 2.4 GHz link, is open to anyone nearby and costs RAM. The BOOT button is no use to start it, because the module sits inside the model; a trigger from the transmitter is a separate question (see "Trigger from the transmitter").
