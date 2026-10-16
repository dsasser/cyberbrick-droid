# 01 — Overview

A CyberBrick remote button plays a sound on an MY-H1650 sound module. It works
by imitating the module's light sensor: an NPN transistor, switched by S3,
pulls the sensor line low and then releases it.

---

## The Sound Module

The **MY-H1650 V6.4** is a small, inexpensive sound board sold for toys and
props. From the board in hand:

| Feature | Detail |
|---------|--------|
| Sound chip | MY1650A-16S |
| Storage | GigaDevice 64 Mbit SPI flash (markings partly hidden); holds the sounds (see `sounds/`) |
| Power | Two coin-cell holders (likely in parallel, given ~4 V); measured **3.9–4.0 V** at the switch output. This build removes the cells and powers the board from the CyberBrick (see [05-wiring.md](05-wiring.md#power-mod)) |
| Charging / data | USB-C |
| Trigger input | Light sensor (photoresistor) on two edge pads, also brought out on the optional 3-pin header |
| Controls | On/off slide switch; slide toggle for playback mode (set to **play once per trigger** here); push-button for **volume** (not a trigger) |
| Other | LED +/− pads on the back |
| Connectors | Two 3-pin JST SH 1.0 mm headers on the component side |

Photos: [component side](images/h1650-component-side.jpg),
[connector close-up](images/h1650-connectors-closeup.jpg),
[back side](images/h1650-back-side.jpg).

---

## How the Board Triggers

The photoresistor and a resistor on the board form a voltage divider. The
sound chip watches the voltage between them, and that voltage is the **SIG**
pin on the 3-pin header.

| Light on sensor | SIG voltage |
|-----------------|-------------|
| Room light | ~3.5 V |
| Covered | ~0 V |

**The chip plays on a rising edge from dark to light.** These bench tests
confirm it:

| Sensor | SIG starts | SIG shorted to | Result |
|--------|------------|----------------|--------|
| Uncovered | high | GND | Plays **on release** |
| Uncovered | high | VCC | Nothing (no change) |
| Covered | low | GND | Nothing (no change) |
| Covered | low | VCC | Plays |

---

## Why a Transistor

Three approaches were tried, in this order.

**1. Drive SIG high from S3.** S3 at 3.3 V through 1 kΩ only got SIG to
**3.16 V**. The sound chip runs at ~4 V, and CMOS inputs typically read "high"
at about 70–80 % of supply (2.8–3.2 V here), so that's marginal. It fired once,
then stopped.

**2. Open-drain: S3 pulls SIG low, then lets go.** The board's own pull-up
supplies the "high," so the ESP32 never has to. This seemed to work on the
bench (3 of 3, then the remote button), but only while the photoresistor was
still fitted. After it was replaced with a fixed 1 kΩ pull-up, 10 fires gave a
strict every-other pattern: 1, 3, 5, 7 and 9 played.

Measuring with S3 held low found why:

| Point (S3 held low) | Voltage |
|---------------------|---------|
| SIG, with 1 kΩ in the cable | 2.6 V |
| SIG, with ~200 Ω in the cable | 2.1 V |
| S3 signal pin at the shield header | 1.8 V |

The ESP32 drives its pin to 0 V, yet the header pin stays at 1.8 V. **The
receiver shield has a resistor of roughly 1 kΩ between the chip and each servo
signal pin** (estimated from these readings; not confirmed on the PCB). It
stops S3 pulling SIG below ~2 V, which is in the chip's grey zone. A jumper
from SIG to GND, which takes SIG to ~0 V, played 5 of 5.

**3. NPN transistor (current design, untested).** S3 only switches the
transistor on, which takes ~1 mA, so the shield's resistor barely matters. The
transistor connects SIG to GND as firmly as a jumper. The logic is inverted:
S3 **high** pulls SIG low.

**The pull-up is essential either way.** On a stock board the photoresistor is
SIG's pull-up (in light). Remove it without fitting a fixed resistor in its
place, and SIG sits at 0 V forever, so the board never plays. A 1 kΩ pull-up
gives 3.9 V at rest with this board. See [05-wiring.md](05-wiring.md#photoresistor-mod).

---

## Design Decisions

| Decision | Why |
|----------|-----|
| Use servo port **S3** (GPIO 1) | S1 drives the head servo. S2 (GPIO 2) is an ESP32-C3 boot strapping pin |
| Power the sound board from **S3 V+ through a 1N4007**, coin cells removed | One battery for the whole droid. The diode drops 5 V to ~4.2 V (a full lithium cell's voltage, since the sound chip's maximum is unknown) and blocks back-feed |
| **Don't** connect S3 V+ to the header's VCC pin, or keep the cells in | Feeding the header bypasses the board's switch; leaving cells in would fight the droid's supply |
| A fixed **1 kΩ pull-up** replaces the photoresistor | The photoresistor was SIG's pull-up. Without one, SIG never rises. 1 kΩ gives 3.9 V at rest; a weaker one loses too much to the board's ~6 kΩ pull-down |
| **NPN transistor** pulls SIG low | The shield's built-in ~1 kΩ on S3 makes a direct pull too weak (~2 V). The transistor pulls to ~0 V and keeps the ESP32 pin off SIG entirely |
| **1 kΩ** base resistor (in the cable) | Limits base current to ~1 mA, plenty to switch the transistor fully on |
| Stock firmware + **Code block** | No custom firmware to maintain. The app's Code blocks run MicroPython on a button press |
| Remove the photoresistor | Otherwise room light (or darkness inside the droid) decides whether the trigger works |
