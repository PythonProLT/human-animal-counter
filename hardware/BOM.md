# Parts list

Quantities are for one trail site with two sonars and two motion sensors. Prices are left out on
purpose: they change. Everything is common hobby electronics.

| Qty | Part | Notes |
|---|---|---|
| 5 | **micro:bit V2** | 1 main node + 4 sensor nodes. **V2 only**: a V1 has no flash log and cannot be a sensor. |
| 2 | **Sonar:bit** ultrasonic sensor (ElecFreaks, 3-wire) | Power jumper on **3V3**. On 5V it returns zeros on battery. Reads about 3-4 m. |
| 2 | **AM312 mini PIR** motion sensor module | Sold under several labels (one batch is marked "U1 HW 740"). 3-pin: GND, VCC, signal. |
| 4 | **Breakout board with battery power** | The prototype used Wukong boards with LiPo packs. Any micro:bit breakout with a battery connector and a power switch works. |
| 4 | LiPo battery pack (for the boards above) | A sonar node lasted roughly 25 h, a motion-only node 35 h or more (estimates; test one). |
| 1 | USB **data** cable (micro-USB) | Not a power-only cable. |
| - | Jumper wires, masking tape, zip bags (dull black or brown) | Weather cover: open end down, holes cut for sonar faces and PIR domes. |
| 1 | Tape measure | The sonar spacing is the one distance the analysis needs. |
| 1 | Computer with Chrome or Edge | MakeCode, serial terminal, Google Sheets. |

Optional: a spare micro:bit as a bench-test sender, labels or stickers for node names. The 3D-printable box is in [enclosure/](enclosure/).

Pins that work: sonar on **P14**, PIR on **P15** (used in the tests). Free pins: 0, 1, 2, 8, 12-16. On a Wukong
board pin 0 also drives the buzzer, so prefer another pin.
