# Counting people and animals in Google Sheets

Every count comes from one formula pattern, entered in a Google Sheet. No programs to install.

## 1. Load the data

1. Make a new Google Sheet.
2. **File > Import > Upload**, choose one node's CSV, set **Import location: Insert new sheet(s)**, import. Repeat for every node.
3. **Rename each tab to the node's name** (`node1`, `node2`, `node3`, `node4`) so the formulas below work as written.

Each tab has the same columns:

| A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|
| Time (seconds) | timestamp | channel | kind | pin | value | ms |

Row 1 is the header. `kind` is `sonar`, `pir` or `sync`. Column A is that node's own time in seconds since it was powered on.

## 2. The counting formula

**People, from a sonar tab:**

```
=IFERROR(ROWS(UNIQUE(FILTER(INT($A$2:$A/10), $D$2:$D="sonar"))),0)
```

**Motion-sensor triggers, from a PIR tab:** the same formula with `"pir"`:

```
=IFERROR(ROWS(UNIQUE(FILTER(INT($A$2:$A/10), $D$2:$D="pir"))),0)
```

To count a different node from another tab, put its tab name in front of each range, for example for `node2`:

```
=IFERROR(ROWS(UNIQUE(FILTER(INT(node2!$A$2:$A/10), node2!$D$2:$D="sonar"))),0)
```

**How it works.** `INT($A$2:$A/10)` numbers every row's time in 10-second blocks (0-9.99 s is block 0, 10-19.99 s is block 1, and so on). `FILTER(..., $D$2:$D="sonar")` keeps only the sonar rows. `UNIQUE` collapses repeats and `ROWS` counts what is left, so the answer is **the number of 10-second blocks in which that sensor triggered**. One person passing a sonar produces several rows within a couple of seconds, and they count once. `IFERROR(..., 0)` returns 0 for a tab with no such rows.

## 3. The Counts tab

Make a tab called `Counts` and fill it like this (change the tab names to your own nodes):

| | A | B |
|---|---|---|
| 1 | Measure | Count |
| 2 | People, sonar 1 | `=IFERROR(ROWS(UNIQUE(FILTER(INT(node1!$A$2:$A/10), node1!$D$2:$D="sonar"))),0)` |
| 3 | People, sonar 2 | `=IFERROR(ROWS(UNIQUE(FILTER(INT(node2!$A$2:$A/10), node2!$D$2:$D="sonar"))),0)` |
| 4 | **People** | `=MAX(B2,B3)` |
| 5 | Motion triggers, PIR 1 | `=IFERROR(ROWS(UNIQUE(FILTER(INT(node3!$A$2:$A/10), node3!$D$2:$D="pir"))),0)` |
| 6 | Motion triggers, PIR 2 | `=IFERROR(ROWS(UNIQUE(FILTER(INT(node4!$A$2:$A/10), node4!$D$2:$D="pir"))),0)` |
| 7 | **Animals at PIR 1** | `=B5-B4` |
| 8 | **Animals at PIR 2** | `=B6-B4` |

The logic is the project's original one: both people and animals trip the motion sensors, only people trip the sonars, so **motion triggers minus people leaves the animals**. Use the larger of the two sonar counts as the people count (a sonar can miss someone, it cannot invent them); pick one rule and keep it. Do not add the two PIR rows together: both see the same people.

## 4. Only count part of the day

Put a start and an end time in `Counts!B10` and `Counts!B11` (for example `2026-11-27 15:30:00` and `2026-11-27 17:30:00`), then add two conditions to the `FILTER`:

```
=IFERROR(ROWS(UNIQUE(FILTER(INT(node1!$A$2:$A/10), node1!$D$2:$D="sonar", node1!$B$2:$B>=Counts!$B$10, node1!$B$2:$B<=Counts!$B$11))),0)
```

Use the same two conditions on every tab so people and animals cover the same window. This needs each node's clock to have been set: column B must show 2026 dates, not year 2000, and Sheets must have recognised column B as a date and time (right-aligned in the cell).

## 5. Check each tab before you trust it

| Check | Formula | Healthy |
|---|---|---|
| Clock was set | `=MIN(node1!$B$2:$B)` | a date in this year, not year 2000 |
| First and last row | `=MIN(node1!$B$2:$B)` and `=MAX(node1!$B$2:$B)` | the last row is near when you collected (a much earlier last row means the battery died or flash storage filled) |
| SYNC rows | `=COUNTIF(node1!$D$2:$D,"sync")` | 1 or more |
| Restarts | in `node1!H3` type `=IF(G3<G2,1,0)`, fill down column H, then `=SUM(node1!H:H)` | 0. Column G (ms) only counts up; a drop means the node restarted |
| Stuck sonar | `=IFERROR(ROWS(UNIQUE(FILTER(node1!$F$2:$F, node1!$D$2:$D="sonar"))),0)` | more than 1 (the same distance on every row means a stuck sensor) |

## 6. What this method does not do

- **No direction or speed.** The sheet counts triggers; it does not pair the two sonars.
- **No clock alignment between nodes.** Column A starts at each node's power-on. Counts for a whole recording need no alignment. A time window (section 4) relies on each node's own clock being set, which is only good to about 1 second.
- **10-second blocks are an approximation.** Two people within the same 10 seconds count once; one person whose rows straddle a block boundary can count twice. Change `10` in the formula to try a different block length, and use the same number everywhere.
- **Animals are a rough, relative figure.** A person can fill one or two PIR blocks as they walk through, which is why PIR minus people overstates animals (see the demo below). Compare hours or places counted the same way; do not quote it as an exact count.

## 7. Try it on the demo data

`data/demo/` holds four simulated CSVs (`node1` and `node2` sonars, `node3` and `node4` PIRs) from a two-hour deployment with **70 people and 30 animal visits** (13 at `node3`, 17 at `node4`; see `truth.json`). Import them as in section 1. The formulas should give:

| Cell | Value |
|---|---|
| People, sonar 1 (`node1`) | 67 |
| People, sonar 2 (`node2`) | 69 |
| Motion triggers, `node3` | 103 |
| Motion triggers, `node4` | 107 |
| Animals at PIR 1 / PIR 2 | 34 / 38 |

If you get these numbers your sheet is set up correctly. The people count lands within 1 of the true 70. The animal figures are about double the true 13 and 17: that is the overstatement from section 6, not an error in your sheet.
