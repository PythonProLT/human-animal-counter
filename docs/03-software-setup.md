# 3. Software setup

## What you need

- A computer with **Chrome or Edge** (for MakeCode and for the serial terminal website).
- A serial terminal at **115200 baud**. Recommended: **https://github.com/PythonProLT/serial-terminal-mesh-logger** (a fork of serialTerminal.com that works offline in Chrome or Edge,
  hides the mesh's `[node -> me: 2 hops via ...]` tags, and shows a live table and CSV download per node: see its README). Any other works: a Chrome serial
  terminal website, PuTTY or Tera Term on Windows, or `screen` on a Mac.
- A Google account, for the Google Sheet that does the counting (chapter 5).

## 1. Add the extension to MakeCode

The network code is the `radio-mesh` MakeCode extension, which is **not part of this repository**. It lives at
**https://github.com/PythonProLT/microbitRadioMesh**.

1. Open [makecode.microbit.org](https://makecode.microbit.org), choose **New Project**.
2. Click **Extensions**, paste `https://github.com/PythonProLT/microbitRadioMesh`, press Enter, click the result.
3. MakeCode only sees what is on GitHub. The repository's `pxt.json` must be a valid, non-empty file, with version 0.10.4 or newer,
   listing `radio`, `datalogger`, `flashstorage` and `sonarbit` as dependencies. If it is empty, MakeCode will refuse to add the extension.

New toolbox groups appear: *Sensor node, Main node, Mesh, Channel, Clock, Commands*. If MakeCode says it cannot find `flashstorage`
or `sonarbit`, add them by hand the same way: `https://github.com/bsiever/microbit-pxt-flashstorage` and
`https://github.com/elecfreaks/pxt-sonarbit`. The extension's own README on GitHub documents every block and command.

## 2. Flash the two programs

Both programs are in [`firmware/programs/`](../firmware/programs) (they use the extension above):

| File | Goes on |
|---|---|
| `main.py` | the **main** micro:bit only (it stays plugged into your computer) |
| `sensor.py` | **every sensor** micro:bit (same program on all of them) |

1. In your MakeCode project switch from Blocks to **Python**, delete everything, paste the file.
2. **Download** and copy the `.hex` onto the `MICROBIT` drive.
3. On **one motion-sensor node only**, remove the `#` in front of `sensornode.sync_every(10)` in `sensor.py` before
   flashing it. That node then sends an automatic SYNC every 10 minutes. Leave it commented on all other nodes,
   and never use a sonar node for this.

Flashing erases the micro:bit's data log. Never reflash a node that holds data you want.

## 3. Name every node (once, over USB)

1. Plug in one sensor micro:bit, open its serial terminal at 115200 baud.
2. Type `SET name node1` and press Enter. It replies `OK name=node1`.
3. Type `CFG` to check, `STATUS` to see `v=0.10.10` (or your version).
4. Unplug it and put a label on it. Repeat with `node2`, `node3`, `node4`.

The main micro:bit is already called `main`. Use short lowercase names: **the name becomes the CSV file name**.

## Bench-test programs

If a part misbehaves, the four programs in [`firmware/bench-tests/`](../firmware/bench-tests) test one thing each, in order:
`step1_sonar_scan` (is the sonar alive, which pin), `step2_datalogger_test`, `step3_pir_log`, `step4_mesh_sender`.
