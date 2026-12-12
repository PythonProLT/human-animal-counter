# 2. Parts and wiring

The full parts list is in [../hardware/BOM.md](../hardware/BOM.md). This chapter says how to wire them.

## Each sensor node

One micro:bit V2 on a breakout board with its own battery, plus **one or two sensors**:

| Node | Carries | Example pin |
|---|---|---|
| sonar node (x2) | one Sonar:bit | P14 (signal) |
| PIR node (x2) | one AM312 PIR | P15 (signal) |

A node can hold up to 4 channels, so you can put a sonar and a PIR on the same micro:bit. Keep the radio-sensitive,
timing-critical sonar apart from the node that sends the automatic SYNC (see chapter 4).

## Sonar:bit

1. Set its **power jumper to 3V3**. On 5V it works on USB but returns all zeros on battery.
2. Connect its 3 wires: GND, V, signal. The signal goes to **one** pin (P14 in the tests).
3. It reads roughly 3-4 m (a little less on 3V3) and nothing closer than about 4 cm.

## AM312 PIR

1. Connect VCC, OUT and GND to the matching positions on the breakout board. **Check the order on your
   board**; the pin rows on the breakout are usually GND, VCC, signal, and PIR modules differ.
2. Signal to P15 (or any free pin).
3. Give it **30 s to warm up** after power-on before you trust it.

## Which pins

Use 0, 1, 2, 8, 12, 13, 14, 15 or 16. The extension never scans the LED pins (3, 4, 6, 7, 9, 10), the buttons
(5, 11) or I2C (19, 20). On a Wukong board pin 0 also drives the buzzer, so prefer another pin. Microphone
and analog sensors must be on 0, 1, 2, 3, 4 or 10.

## Weatherproofing

Open the bag end **down**, keep the sonar faces and the PIR dome clear (cut holes), use dull black or brown
tape or bags. Switch every board **on before you bag it**: the switch is out of reach afterwards.
