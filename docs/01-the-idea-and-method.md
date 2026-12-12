# 1. The idea and the method

## The question

When people use a trail, do the animals around it change what they do? To study that you first need to
know **how many people** and **how many animals** passed, hour by hour. Cameras can do it but need
someone to look at the pictures. This project uses cheap motion and distance sensors and some arithmetic.

## Two kinds of sensor

**Sonar (ultrasonic range finder).** It sends a chirp and times the echo, giving the distance to the first
thing in front of it. Mounted at chest height (about 1.2 m) and aimed straight across the trail, it
is tripped by anything big enough to reach that height: people. Most animals walk below the beam.

**PIR (passive infrared motion sensor).** It notices warm things moving across its view. It cannot
tell people from animals: both trip it.

## Two sonars: a cross-check, and direction and speed if you want them

Put two sonars on the same side of the trail, 2-4 m apart, parallel. A person walking past trips one and then the other. The
**order** is the direction and spacing / delay is the speed (3 m and a 2.1 s delay is about 1.4 m/s). The Google Sheets counting method
in [analysis/](../analysis/README.md) does not compute direction or speed; the second sonar serves as a cross-check, because a sonar can
miss a person but cannot invent one.

## Animals are what is left over

Both people and animals trip the PIRs, and only people trip the sonars. Count the 10-second blocks in which each sensor triggered:

```
people  = 10-second blocks with a sonar trigger
motion  = 10-second blocks with a PIR trigger
animals = motion - people
```

This is a rough, relative figure: one person can fill one or two PIR blocks as they walk through, so it tends to overstate animals.
Compare hours or places counted the same way.

## The network

Every micro:bit has a name (`node1`, `node2`...). They relay each other's radio messages ("mesh"), so a
laptop at the trailhead can reach nodes beyond one radio's range, and nodes can be set up from the keyboard
instead of re-flashing. A special **main** micro:bit stays plugged into your computer. Each sensor node logs
what it sees to its **own flash memory**, so the data survives a dead battery and you collect it by USB afterwards.

Clocks: every node counts milliseconds from its own power-on and no two agree, so the main node sends a
**SYNC** that makes every node write down its counter at the same instant. Those `sync` rows let you line two nodes up by hand
if you ever need to compare exact times; the sheet counts below do not need it.

## What the data looks like

One CSV per node, columns `timestamp, channel, kind, pin, value, ms`:

```
2026-11-27 16:02:11,1,sonar,14,1240,3847221     sonar saw something 1240 mm away
2026-11-27 16:02:13,1,sonar,14,1105,3849350     the other sonar saw it 2.1 s later
2026-11-27 16:02:12,1,pir,15,1,3848010          a motion sensor fired
2026-11-27 16:10:03,0,sync,1,4412,4351006       a SYNC row: value=sync number, pin=hops
```

## Limits

- **Groups.** Two people side by side trip one beam once and count as one, and people within the same 10 seconds count once. Fine for counts over hours, poor for individuals.
- **Dogs and children.** A dog at heel does not break the beam; a child may not. The PIR rows they cause
  usually fall in the same 10-second block as the adult's and are not separated from it.
- **Animals near people.** An animal that passes within the same 10 seconds as a person is not separated from them, so animals
  are undercounted on busy trails, while one person filling two PIR blocks overstates them: the two errors do not cancel.
- **Large animals** (deer, bears) may trip a sonar and look like people. Placement and the sonar's trigger
  distance reduce this; calibration walks tell you how much it matters at your site.
- **Species.** None. Add a camera if you need it.
- **Weather and sun.** Direct sun and wind-blown vegetation can trip PIRs. Keep the PIR face clear of leaves.
- **Counts are relative.** Compare hours or sites measured the same way; do not quote the count as an exact census.

Do a few **calibration walks** (walk past it yourself a known number of times, with and without a partner, at a walk and a jog)
before trusting a deployment, and check the sheet gives your number.

## Further reading

- Reilly, M.L., Tobler, M.W., Sonderegger, D.L., Beier, P. (2017). *Spatial and temporal response of wildlife to
  recreational activities in the San Francisco Bay ecoregion.* Biological Conservation 207, 117-126: a camera-trap
  study of the same question, useful for how recreation and wildlife activity are compared.
- The micro:bit MakeCode data-logger guide, for how the flash log and `MY_DATA.HTM` work.
