# 6. Reference

## Commands (typed on the main console; `@node1` before a command sends it to one node, `@*` to all)

| Command | What it does |
|---|---|
| `DATE 11 27 2026` | Set the date on main and every node (month, day, year) |
| `TIME 13 05 00` | Set the time on main and every node (24-hour) |
| `SYNC` | Every node logs its millisecond counter and answers `SYNCED` |
| `@node1 PING` | Check that a node answers; shows hops and path |
| `@node1 STATUS` | Version, seconds since power-on, temperature, signal, clock |
| `@node1 BEEP [word]` | Beep three times and show the node's name (or the word) on its LEDs |
| `@node1 READ 1` | Read channel 1 now |
| `@node1 SONAR 1` | Sonar diagnostics for pin 1 (three independent timings, for a sonar that reads zero) |
| `@node1 CFG` | Show name, quiet time and channels |
| `@node1 PAIR sonar` | Find a sensor (`sonar`, `pir`, `digital`, `mic`, `analog`) on a free pin |
| `@node1 SET ch1 sonar 14 3500` | Set channel 1 by hand: kind, pin, trigger distance |
| `@node1 UNPAIR 1` | Switch channel 1 off |
| `@node1 SET quiet 4` | Seconds between logged triggers on this node |
| `@node1 SET name node1` | Rename a node (best done over USB) |
| `@node1 LOGCLEAR` | Erase that node's log now |
| `@node1 LEAVE 60` / `JOIN` | Take a node out of the mesh for 60 s to test rerouting |
| `@node1 STATS` | Radio counters: heard, duplicates, relayed, `lost` (should stay 0) |
| `HELP` | List commands |

## Troubleshooting

| Symptom | Likely cause | What to do |
|---|---|---|
| Sonar always reads 0 | Power jumper on 5V, or weak battery | Jumper to 3V3; fresh battery; `@node SONAR 1` to see the raw timings |
| `PAIR pir` fails or picks the wrong pin | PIR still warming up, or you did not move in front within 8 s | Wait 30 s, pair the sonar first, wave steadily, or use `SET` |
| `ERR UNKNOWN` | Command not known on that node | `STATUS` for the version; check the program on that node |
| No answer to `PING` | Out of range, wrong radio group, or no sensor program | Move closer, check the group number, reflash the program |
| A node's clock reads the wrong time | It lost power after you set the time | `DATE` and `TIME` again, then `SYNC` |
| Extension will not add in MakeCode | A dependency failed to load, or `pxt.json` is empty/invalid | Add `flashstorage` and `sonarbit` by hand; check `pxt.json` |
| `ms` column drops back toward zero | The node restarted (battery) | Rows after the restart cannot be lined up by SYNC |
| Many more animals than expected | One person filling two PIR blocks, or wind/sun on the PIR | Expect some overstatement (analysis/README.md section 6); aim the PIR away from moving leaves |
| Very few animals | PIR dome blocked, or the PIR is not seeing the trail | Clear the dome; check with `@node READ 1` while you walk past |

## CSV format

`Time (seconds), timestamp, channel, kind, pin, value, ms` (the first column is added by the export page)

| kind | value | pin | meaning |
|---|---|---|---|
| `sonar` | distance in mm | the pin | echo closer than the channel's threshold |
| `pir` | 1 | the pin | motion |
| `sync` | sync number | hop count (0 = this node sent it) | SYNC received; `ms` is this node's counter at that moment |
| `off` | | | a channel was switched off |

## How the mesh works (short)

A message is `to|payload|from`, cut into 19-character radio fragments, each carrying a trail of one-character node tags.
Every node that hears a fragment for the first time repeats it after a short random delay, up to 4 hops (flooding: the copy that
arrives first wins). Each packet is sent twice. There is no acknowledgement and no security: if a command gets no reply, send it again, and
use a different radio group for a separate network. Full description: the [extension's README](https://github.com/PythonProLT/microbitRadioMesh).
