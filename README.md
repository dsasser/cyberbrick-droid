# CyberBrick Droid Sound Module

Add sound to a Bambu Lab **CyberBrick** droid. A button on the CyberBrick
remote triggers a cheap **MY-H1650 V6.4** sound module, the kind with a light
sensor, coin cells and a small speaker.

You need a three-wire cable with a resistor and a diode in it, one pull-up
resistor on the sound board, and a short Python snippet pasted into the
CyberBrick app's Code block. The CyberBrick firmware stays stock, and the
sound board runs off the droid's battery instead of its coin cells.

> **Status:** The trigger worked reliably on the bench (2026-10-13). After the
> install and photoresistor removal it stopped, because SIG lost its pull-up.
> The pull-up value and the power mod are next and **not yet tested**.

---

## How It Works

The H1650 is normally triggered by its light sensor. Shade the sensor, uncover
it, and the board plays a sound. The sensor's signal comes out on the board's
optional 3-pin connector.

The CyberBrick fakes that shade-and-uncover. A receiver-shield servo port (S3)
pulls the sensor line to GND for 200 ms, then lets go. The sound board's own
pull-up brings the line back high, and it plays.

```
CyberBrick remote          CyberBrick receiver                   MY-H1650 sound board
  Button1  ── ESP-NOW ──▶  Code block runs
                           S3 signal (GPIO 1) ──[1 kΩ]────────▶ SIG (header)
                           S3 GND ─────────────────────────────▶ GND (header middle pin)
                           S3 V+ (5 V) ──►|── 1N4007 ──────────▶ battery + clip (~4.2 V)
                                                                 VCC (header): not connected
```

A pull-up resistor from VCC to SIG replaces the removed photoresistor.

The details are in [docs/01-overview.md](docs/01-overview.md). In short, the
ESP32 can't simply drive the line high: the sound chip runs at about 4 V, and
3.3 V is too close to its threshold.

---

## Quick Start

1. Get the parts in the [Bill of Materials](docs/02-bom.md).
2. Identify the pins on your sound board: see [Pinouts & Connectors](docs/03-pinouts.md).
3. Make the [Dupont → JST SH 1.0 cable](docs/04-cable.md) with the inline 1 kΩ resistor and the power lead.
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
│   ├── 05-wiring.md            Wiring and the photoresistor mod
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

- [x] Remove the photoresistor (done; it was SIG's pull-up, so the trigger stopped).
- [ ] Measure and choose the SIG pull-up value
      ([05-wiring.md](docs/05-wiring.md#photoresistor-mod)).
- [ ] Build and test the [power mod](docs/05-wiring.md#power-mod); measure the
      servo-port V+ and the sound board supply.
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
