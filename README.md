# Human / Animal Trail Counter

Count how many **people** and how many **animals** use a trail, using a handful of
battery-powered [micro:bit V2](https://microbit.org) boards that talk to each other over radio.
Everything needed to build it, deploy it and analyse the data is in this repository, except the micro:bit extension (linked below).

```
             sonar 1 <-- 3 m --> sonar 2                 PIR (motion)
   trail  ------[node1]----------[node2]------ ...... ----[node4]------
                    \             /
                     [node3 PIR]            main micro:bit stays with you (USB)
```

## How it tells people from animals

| Sensor | Mounted | Sees |
|---|---|---|
| Two ultrasonic range finders (Sonar:bit), 2-4 m apart | chest height (about 1.2 m / 4 ft) | people only: small animals walk under the beam |
| PIR motion sensors (AM312) | with a clear view of the trail | people **and** animals |

The sonars count the people; the PIRs count people and animals together. **PIR triggers minus people = animals.** Details: [docs/01-the-idea-and-method.md](docs/01-the-idea-and-method.md).

## Start here

| I want to... | Read |
|---|---|
| understand the idea and its limits | [docs/01-the-idea-and-method.md](docs/01-the-idea-and-method.md) |
| buy the parts and wire them | [docs/02-parts-and-wiring.md](docs/02-parts-and-wiring.md) + [hardware/BOM.md](hardware/BOM.md) |
| talk to the main micro:bit and watch the data live | [serial-terminal-mesh-logger](https://github.com/PythonProLT/serial-terminal-mesh-logger) |
| print the box | [hardware/enclosure/](hardware/enclosure/) |
| install the software and flash the micro:bits | [docs/03-software-setup.md](docs/03-software-setup.md) |
| set up, bench-test and deploy the sensors | [docs/04-configure-and-deploy.md](docs/04-configure-and-deploy.md) |
| collect the data and get counts | [docs/05-collect-and-analyze.md](docs/05-collect-and-analyze.md) |
| look up a command or fix a problem | [docs/06-reference.md](docs/06-reference.md) |
| read it all as one illustrated booklet | [docs/booklet/](docs/booklet/) |

## Count in a Google Sheet (no software to install)

Import each node's CSV into a Google Sheet tab named after the node, then use one formula pattern:

```
=IFERROR(ROWS(UNIQUE(FILTER(INT($A$2:$A/10), $D$2:$D="sonar"))),0)
```

It counts the 10-second blocks in which a sonar triggered (people). The same formula with `"pir"` counts motion-sensor triggers,
and **motion triggers minus people = animals**. Full set-up, a time-of-day variant, file checks and a worked demo: [analysis/README.md](analysis/README.md).

## What is in the repository

```
firmware/programs/     main.py (main micro:bit) and sensor.py (every sensor micro:bit), plus demos
firmware/bench-tests/  four small programs for finding out which part is broken
analysis/              the Google Sheets counting formulas and how to use them
data/demo/             simulated deployment with a known answer, to check your sheet
data/mt-thom-2026-11/  real test recordings from the first trail tests (read its README first)
hardware/              parts list and the 3D-printable box (hardware/enclosure/)
docs/                  step-by-step guides, command reference, original deployment manual (PDF), booklet
```

A serial terminal that fits this project (offline, hides the mesh hop tags, live table and CSV per node) is a separate repository:
[github.com/PythonProLT/serial-terminal-mesh-logger](https://github.com/PythonProLT/serial-terminal-mesh-logger).

The micro:bit network code is **not** in this repository: it is the `radio-mesh` MakeCode extension at
[github.com/PythonProLT/microbitRadioMesh](https://github.com/PythonProLT/microbitRadioMesh). You add it to MakeCode by that address
([docs/03](docs/03-software-setup.md)).

## Honest limits

- The sonar and PIR rules are simple. Two people walking together can look like one; a dog walking with its owner is counted as a person;
  an animal that passes at the same moment as a person is hidden. See [docs/01](docs/01-the-idea-and-method.md#limits).
- The PIR cannot say which species. It says *something warm and moving that no person explains*.
- The sheet method gives no direction or speed, and its animal figure is a rough, relative number (on the simulated demo it is about double the true value).
  Do a few calibration walks first ([docs/04](docs/04-configure-and-deploy.md)).

## License

MIT. The `radio-mesh` extension depends on two other MIT-licensed MakeCode extensions that MakeCode adds for you:
[flash storage](https://github.com/bsiever/microbit-pxt-flashstorage) and [Sonar:bit](https://github.com/elecfreaks/pxt-sonarbit).
Background reading on the method is in [docs/01](docs/01-the-idea-and-method.md#further-reading).
