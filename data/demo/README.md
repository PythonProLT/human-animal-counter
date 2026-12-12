# Simulated demo deployment

Four simulated node files from a two-hour deployment with a known answer, to check that your Google Sheet is set up correctly
([analysis/README.md](../../analysis/README.md), section 7).

| File | Role |
|---|---|
| `node1.csv`, `node2.csv` | sonars, 3 m apart |
| `node3.csv` | PIR beside the sonars |
| `node4.csv` | PIR 15 m down the trail |
| `truth.json` | the real answer: 70 people (34 one way, 36 the other), 30 animal visits (13 at `node3`, 17 at `node4`) |

Simulated, not measured: each node has its own power-on time and clock drift, sonars miss about 4 % of passes, and the PIRs fire for people and animals.
The same file format as a real micro:bit export.
