# CyberBrick Droid Sound Module

Add sound to a Bambu Lab **CyberBrick** droid. A button on the CyberBrick
remote triggers a cheap **MY-H1650 V6.4** sound module, the kind with a light
sensor, coin cells and a small speaker.

You need a three-wire cable with an NPN transistor, a resistor and a diode in
it, one pull-up resistor on the sound board, and a short Python snippet pasted
into the CyberBrick app's Code block. The CyberBrick firmware stays stock, and
the sound board runs off the droid's battery instead of its coin cells.

> **Status (2026-10-18):** Working. Shorting remote Button1's contacts plays
> the sound through the **NPN transistor** cable (the switch itself is suspect). Driving SIG straight from S3 was unreliable
> (played every other time), because the receiver shield has a ~1 kΩ resistor
> in each servo signal line. `fire_repeat.py` played 10 of 10. Still to do: a SIG
> measurement with the transistor on.

---

## How It Works

The H1650 is normally triggered by its light sensor. Shade the sensor, uncover
it, and the board plays a sound. The sensor's signal (SIG) comes out on the
board's optional 3-pin connector.

The CyberBrick fakes that shade-and-uncover. A Code block sets receiver-shield
servo port S3 high for 200 ms, which switches on an NPN transistor that pulls
SIG to GND ("dark"). S3 then goes low, the transistor lets go, a 1 kΩ pull-up
on the sound board brings SIG back high ("light"), and it plays.

```
CyberBrick remote          CyberBrick receiver (S3)                MY-H1650 sound board
  Button1  ── ESP-NOW ──▶  Code block runs
                           Signal (GPIO 1) ──[1 kΩ]── NPN base
                           GND ──────────────────────┬ NPN emitter
                                                     └──────────▶ GND (header middle pin)
                                                      NPN collector ─▶ SIG (header)
                           V+ (5 V) ──►|── 1N4007 ──────────────▶ battery + clip (~4.2–4.6 V)
                                                                  1 kΩ pull-up: VCC ↔ SIG
```

The details, including why the transistor is needed, are in
[docs/01-overview.md](docs/01-overview.md).

---

## Quick Start

1. Get the parts in the [Bill of Materials](docs/02-bom.md).
2. Identify the pins on your sound board: see [Pinouts & Connectors](docs/03-pinouts.md).
3. Make the [Dupont → JST SH 1.0 cable](docs/04-cable.md) with the transistor and the power lead.
4. Do the power mod and the photoresistor swap, then wire it up: [Wiring & Board Mods](docs/05-wiring.md).
5. Paste [`firmware/trigger_sound.py`](firmware/trigger_sound.py) into a Code block
   and map a remote button to it: [Software Setup](docs/06-software.md).
6. If it doesn't play, see [Troubleshooting](docs/07-troubleshooting.md).

---

## Repository Structure

```
droid/
├── README.md
├── docs/
│   ├── 01-overview.md          How the trigger works, design decisions
│   ├── 02-bom.md               Parts, tools, sourcing
│   ├── 03-pinouts.md           CyberBrick shield + H1650 pinouts, connector types
│   ├── 04-cable.md             Building the Dupont → JST SH 1.0 cable
│   ├── 05-wiring.md            Wiring, power mod, photoresistor mod
│   ├── 06-software.md          CyberBrick app Code block, testing over the REPL
│   ├── 07-troubleshooting.md   Symptoms, causes, and what we learned debugging
│   └── images/                 Board photos
├── firmware/
│   └── trigger_sound.py        Code block for the CyberBrick app
├── tools/
│   ├── cb-repl.py              Run Python on a CyberBrick core over USB
│   └── tests/                  Bench-test scripts for cb-repl.py
└── sounds/                     MP3s loaded on the sound module
```

---

## Known Gaps / TODO

- [x] Remove the photoresistor and fit a 1 kΩ pull-up on its pads (SIG rests at 3.9 V).
- [x] Power mod: S3 V+ → 1N4007 → battery + clip (4.5–4.6 V idle).
- [x] Fit the NPN transistor; `fire_once.py`, the app's test button and the
      remote's Button1 (contacts shorted) all play ([05-wiring.md](docs/05-wiring.md#npn-transistor)).
- [x] `fire_repeat.py`: 10 of 10 played (2026-10-18).
- [ ] Measure SIG with the transistor on (`hold_low.py`, expect under ~0.3 V).
- [ ] Confirm the servo-port pin order on the receiver shield silkscreen and
      update [03-pinouts.md](docs/03-pinouts.md).
- [ ] Add sourcing links for the MY-H1650 module.
- [ ] Remove `sounds/` from the repo and its history before making it public.
      The files are for personal use only and aren't licensed for redistribution.
- [ ] Choose a license.
- [ ] Optional: stop the sound playing once each time the CyberBrick boots.

---

## Acknowledgements

Debugged and documented with help from Claude (Anthropic). The CyberBrick pin
map builds on the [rotorman/CyberBrick_ESPNOW wiki](https://github-wiki-see.page/m/rotorman/CyberBrick_ESPNOW/wiki/CyberBrick-Receiver-Shield-(X11)).
