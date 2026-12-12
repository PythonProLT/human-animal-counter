# 4. Configure, bench-test and deploy

Do parts 1-3 once, at your desk. Repeat the **time and SYNC** steps in the field. All commands are typed on the
**main** micro:bit's serial console (115200 baud). Put `@node1` in front to send a command to one node, `@*` to
send it to every node. Every line you type is echoed as `> your line` and the reply follows.

## 1. Set the time and date on every node

A node's clock lives in RAM and is **lost whenever the node loses power**. Set it after the last power-on, in the
field, and again if any node restarts.

1. Power on every sensor node and the main node; keep them in radio range.
2. `DATE 11 27 2026` (month day year)
3. `TIME 13 05 00` (24-hour). Press Enter exactly on that second of a reference clock such as your phone.
4. Check a node: `@node1 STATUS`. The `clk=` field should show the time you set.

TIME and DATE are not acknowledged; a node out of range is simply missed, so check each one.

## 2. Tell each node what is on which pin

A node can have up to 4 sensors (channels). Either let it find the sensor:

```
@node1 PAIR sonar        hold something 20 cm - 4 m in front of the sonar. Pair the sonar first.
@node3 PAIR pir          wave in front of the PIR within 8 seconds
@node1 CFG               check
@node1 READ 1            sonar returns millimetres; PIR returns 0 at rest, 1 on movement
```

or set it yourself: `@node1 SET ch1 sonar 14 3500` (channel 1 is a sonar on pin 14 that triggers for any echo closer than
3500 mm) and `@node3 SET ch1 pir 15 1`. `@node3 UNPAIR 1` removes a channel. **Set the sonar distance a little past
the far edge of the trail but shorter than the nearest bush or trunk behind it.**

### Quiet time

Minimum seconds between two logged triggers on one node.

- Sonar nodes: `@node1 SET quiet 4` (a person is in the beam 2-3 s; 1 would log several rows per pass).
- PIR nodes: `@node3 SET quiet 2`.

## 3. SYNC the clocks

```
SYNC
```

Every node that hears it logs a `sync` row and answers `SYNCED <number> hops=<n>`: expect one answer per node.
Run it again when you come back to collect, before powering down. Two or more syncs let you correct drift by hand if you ever need exact times
(two crystals drift apart 20-40 ppm, about 0.5-0.7 s over 5 h). The node with `sync_every(10)` also does it every
10 minutes by itself, starting 30 s after power-on. If a node restarts, its counter goes back to zero and the rows
before the restart cannot be lined up with the rows after.

## 4. Bench test every node before you go out

You cannot easily fix a node once it is bagged and mounted. For each node, with sensors wired and batteries in:

| Check | Command | Healthy answer |
|---|---|---|
| Reach | `@node1 PING` | `PONG hops=1 via ...` (2+ hops = relayed by another node) |
| Identify | `@node1 BEEP` | beeps three times, shows a heart, scrolls its name |
| Version and clock | `@node1 STATUS` | `v=0.10.x`, `clk=` correct |
| Sensor | `@node1 READ 1` | sonar: mm, changes when you hold a hand there. PIR: 0 then 1 |
| Logging | trigger it, then look in the log (chapter 5) | rows with its name, channel, kind |
| Sync | `SYNC` | a `SYNCED` from every node |

A sonar that always reads 0 is almost always on the **5V** jumper. A node that fails PING may be out of range, on
another radio group, or not running the sensor program.

## 5. Deploy

Mount the nodes first, **power them on, then set the time** (power-on is what resets each clock).

**Place the sensors**

- Sonars: both at about chest height (1.2 m), same side of the trail, aimed straight across and **parallel**, 2-4 m
  apart. **Measure that spacing with a tape**; write it down: it is needed if you ever want direction and speed.
- Check the trail width: with a person standing at the far edge, `READ` the sonar.
- PIRs: clear view of the trail, front free of leaves. Write down where each PIR is along the trail.
- Radio: tens of metres in the open, less through trees. After mounting, check each node from where the main
  micro:bit will sit.

**On-site order**

1. Switch on every node, wait 30 s for the PIRs to warm up.
2. `@* PING` and fix any node that does not answer.
3. `DATE`, then `TIME`, then check one node with `STATUS`.
4. `SYNC`; confirm every node answers.
5. `@node1 BEEP` for each node to confirm which board is which; test each sensor with `READ`.
6. **Write down** the sonar spacing, the PIR positions and where every node is.
7. **Calibration walks** (below), then leave.

### Calibration walks (15 minutes, worth it)

Walk past the sonars a known number of times: some each direction, some at a walk, some at a jog, a few with a
partner side by side. Write down the count and the clock time of the first walk. After collecting, count only that time window in the sheet
([analysis/README.md](../analysis/README.md), section 4): the people count should be close to the number of walks, and your walks should not
show up as animals (motion minus people near zero).

### Battery

A sonar node on a LiPo lasts roughly 25 h, a motion-only node 35 h or more; cold nights cut that by 10-30%. These
are estimates: bench-test one node if the end of the recording matters.

## 6. Plan the visit

Example plan: deploy around 12-1 PM, collect the next morning (~9 AM), analyse the 3:30-5:30 PM
window with the time-window formula in [analysis/README.md](../analysis/README.md). The sensor program can wipe the log once a day at a time you choose and stop
wiping from 16:00 so the evening is kept: see `sensornode.clear_log_at` / `keep_data_from` in the
[extension's README](https://github.com/PythonProLT/microbitRadioMesh).
