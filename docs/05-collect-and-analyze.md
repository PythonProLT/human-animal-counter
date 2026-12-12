# 5. Collect the data and count it

## Before you power anything down

If the nodes are still running, plug the main micro:bit into your computer and type `SYNC` once more; confirm every
node answers. Optionally `@node1 STATUS` to see its clock.

## Export one CSV per node

1. Bring each node home **with its battery still connected** and plug it into the computer with a data cable.
   **Do not flash anything onto it:** a new program erases the log.
2. The `MICROBIT` drive appears. Open **`MY_DATA.HTM`** in a web browser.
3. The page shows the log as a table. Use its **download** button to save a CSV.
4. **Rename the file to the node's name** (`node1.csv`).

The log can be cleared by reflashing or (according to the micro:bit data-logging guide, not tested here) by pressing A+B together; export first.
`@node1 LOGCLEAR` over the mesh also clears one node's log.

## What a file looks like

`Time (seconds), timestamp, channel, kind, pin, value, ms`

```
3847.22,2026-11-27 16:02:11,1,sonar,14,1240,3847221     sonar saw something 1240 mm away
3849.35,2026-11-27 16:02:13,1,sonar,14,1105,3849350     the other sonar saw it 2.1 s later
3848.01,2026-11-27 16:02:12,1,pir,15,1,3848010          a PIR fired
4351.01,2026-11-27 16:10:03,0,sync,1,4412,4351006      SYNC row: value = number, pin = hops
```

| kind | value | pin | meaning |
|---|---|---|---|
| `sonar` | distance in mm | the pin | echo closer than the channel's threshold |
| `pir` | 1 | the pin | motion |
| `sync` | sync number | hop count (0 = this node sent it) | SYNC received; `ms` is this node's counter at that moment |
| `off` | | | a channel was switched off |

## Count in a Google Sheet

Import every CSV into a Google Sheet, one tab per node named after the node, and use the counting formula:

```
=IFERROR(ROWS(UNIQUE(FILTER(INT($A$2:$A/10), $D$2:$D="sonar"))),0)
```

It gives the number of 10-second blocks in which a sonar triggered, which is the number of people. The same formula with `"pir"` counts motion
triggers, and **motion minus people = animals**. Everything else is in **[analysis/README.md](../analysis/README.md)**:

1. loading the CSVs and setting up the `Counts` tab,
2. counting only part of the day (for example 15:30-17:30),
3. checking each file (clock set, SYNC rows, restarts, stuck sonar, dead battery),
4. a worked demo with known answers (`data/demo/`) so you can confirm your sheet is set up right.

## Using the results

Report people and animal figures **per hour** and the ratio, with the limits in chapter 1 stated. To compare two places, use the same sensors,
spacing, block length and time window at both.
