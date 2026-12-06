# Set up CyberBrick to work with the module

What to do in the CyberBrick app so that the receiver in the model sends the channels to the sound module. It is done once; the
configuration then stays in the transmitter and the receiver until you send another one. The original firmware of CyberBrick is not changed:
only a configuration is sent with the app.

```
transmitter --radio--> receiver in the model --S4 servo header (S, V, G)--> sound module
```

## Steps

1. Take **`Truck_with_Engine_Sound_Data.json`** from this repository (`docs/cyberbrick-config/`). It is the stock truck configuration plus our
   small program on the receiver; the other files in that folder are older or for tests (`cyberbrick-config/README.md`).
2. In the CyberBrick app **import** the file.
3. Use *Send to Device* for the **transmitter** and again for the **receiver**. Both need it: each uses its own part of the configuration
   (`controls.md`, the table at the top).
4. Connect the module to the receiver's **S4** header with the servo cable (`getting-started.md`, step 5) and switch on the transmitter and
   the truck, in any order. The receiver and the transmitter pair, and within about a second the data start by themselves.

## What the configuration does

- The **receiver runs our program** ("Sound data", `cyberbrick-code/uart_forward.py`): every 20 ms it sends all ten channels as serial data
  from S4 (115200 baud, a frame of 23 bytes). The module also takes its power from this header.
- **It starts by itself** after power-up: the left stick's left / right channel (L2) has its centre moved to 600, so the stick at rest counts as
  "far to the right" and fires the event that starts the program (`controls.md`, "How the program starts by itself").
- The truck drives as before; the lights and the other controls of the stock truck work as they did.

Two side effects: **L2 cannot be used for anything else**, and if the program stops (another Code program was started), a **long press of the
left shoulder button** starts it again.

## Check that it works

The Zero's LED on the module: a blue flash at start, then **green** when data arrive; **red** means no signal (cable, port, transmitter or the
configuration missing in one of the two devices); **dark** with the power LED of the board lit means the servo cable is turned round
(`getting-started.md`, "When something does not work"). The engine stays silent until you turn the ignition on or drive off.

## Back to the stock truck

Import `Truck_stock.json` and send it to the transmitter and the receiver again. The receiver then sends no data, so the module has nothing to play: take it out of the truck (unplug the servo cable from S4). Without our configuration the module makes no sense in the model.
