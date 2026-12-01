# CyberBrick Droid Sound Module

Add sound to a Bambu Lab **CyberBrick** droid. A button on the CyberBrick
remote triggers a cheap **MY-H1650 V6.4** sound module, the kind with a light
sensor, coin cells and a small speaker.

You need a three-wire cable with an NPN transistor, a resistor and a diode in
it, one pull-up resistor on the sound board, and a short Python snippet pasted
into the CyberBrick app's Code block. The CyberBrick firmware stays stock, and
the sound board runs off the droid's battery instead of its coin cells.

![The assembled droid with its CyberBrick remote](docs/images/droid-assembled.jpg)

> **Status (2026-10-18):** Working, and tested end to end in the assembled
> droid. Remote Button1 plays the sound through the **NPN transistor** cable. Driving SIG straight from S3 was unreliable
> (played every other time), because the receiver shield has a ~1 kΩ resistor
> in each servo signal line. `fire_repeat.py` played 10 of 10.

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
3. Do the photoresistor and power mods, and build the cable with the transistor:
   [Wiring, Board Mods & Cable](docs/04-wiring.md).
4. Paste [`firmware/trigger_sound.py`](firmware/trigger_sound.py) into a Code block
   and map a remote button to it: [Software Setup](docs/05-software.md).
5. If it doesn't play, see [Troubleshooting](docs/06-troubleshooting.md).

---

## Repository Structure

```
droid/
├── README.md
├── docs/
│   ├── 01-overview.md          How the trigger works, design decisions
│   ├── 02-bom.md               Parts, tools, sourcing
│   ├── 03-pinouts.md           CyberBrick shield + H1650 pinouts, connector types
│   ├── 04-wiring.md            Wiring, board mods, building the cable
│   ├── 05-software.md          CyberBrick app Code block, testing over the REPL
│   ├── 06-troubleshooting.md   Symptoms, causes, and what we learned debugging
│   └── images/                 Board and build photos
├── firmware/
│   └── trigger_sound.py        Code block for the CyberBrick app
├── tools/
│   ├── cb-repl.py              Run Python on a CyberBrick core over USB
│   ├── make_sounds.py          Synthesizes the droid sounds in sounds/
│   └── tests/                  Bench-test scripts for cb-repl.py
└── sounds/                     MP3s loaded on the sound module (generated)
```

---

## Known Gaps / TODO

- [x] Remove the photoresistor and fit a 1 kΩ pull-up on its pads (SIG rests at 3.9 V).
- [x] Power mod: S3 V+ → 1N4007 → battery + clip (4.5–4.6 V idle).
- [x] Fit the NPN transistor; `fire_once.py`, the app's test button and the
      remote's Button1 all play ([04-wiring.md](docs/04-wiring.md#npn-transistor)).
- [x] `fire_repeat.py`: 10 of 10 played (2026-10-18).
- [ ] Confirm the servo-port pin order on the receiver shield silkscreen and
      update [03-pinouts.md](docs/03-pinouts.md).
- [ ] Add sourcing links for the MY-H1650 module.
- [x] Replace the licensed sounds with original ones made by
      [`tools/make_sounds.py`](tools/make_sounds.py).
- [x] Purge the old sound files from git history.
- [ ] Choose a license.
- [ ] Optional: stop the sound playing once each time the CyberBrick boots.

---

## Sounds

The droid chatter in `sounds/` is synthesized from scratch by
[`tools/make_sounds.py`](tools/make_sounds.py): short tones with fast pitch
slides, grouped into "words". Each slot has a mood preset (acknowledged,
excited, worried, shout, screaming, or general chatter) that sets its pitch
range, speed and slide direction. To regenerate or tweak them:

```bash
pip install numpy lameenc
python tools/make_sounds.py --wav   # --wav also writes previews
```

---

## Acknowledgements

Debugged and documented with help from Claude (Anthropic). The CyberBrick pin
map builds on the [rotorman/CyberBrick_ESPNOW wiki](https://github-wiki-see.page/m/rotorman/CyberBrick_ESPNOW/wiki/CyberBrick-Receiver-Shield-(X11)).
