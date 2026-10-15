# 01 — Overview

A CyberBrick remote button plays a sound on an MY-H1650 sound module. It works
by imitating the module's light sensor: S3 pulls the sensor line low and then
releases it.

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
| Trigger inputs | On-board push-button; light sensor (photoresistor) on two edge pads; optional 3-pin header |
| Play mode | DIP/slide switch on the board; set to **play once per trigger** here |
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

## Why Open-Drain Instead of Driving High

The first attempt drove S3 high (3.3 V) through 1 kΩ to make the rising edge.
SIG reached **3.16 V**, which fired once and then stopped working.

The sound chip runs from the ~4 V battery. CMOS inputs typically read "high"
at about 70–80 % of supply, roughly **2.8–3.2 V** here, so 3.16 V is marginal.

The working approach uses the ESP32 pin in **open-drain** mode:

1. Pull SIG to GND for 200 ms. The board sees "dark."
2. Release the pin. The pull-up on SIG raises it to its full level.
   The board sees "light" and plays.

The ESP32 never has to supply the "high." Releasing the pin is the same as
unplugging the wire, and unplugging the wire was what first showed this works.

**The pull-up is essential.** On a stock board the photoresistor is SIG's
pull-up (in light). Remove it without fitting a fixed resistor in its place,
and SIG sits at 0 V forever: releasing the pin changes nothing, so the board
never plays. See [05-wiring.md](05-wiring.md#photoresistor-mod).

**Voltage safety.** A released ESP32 pin with SIG above 3.3 V conducts a
little current through the pin's internal protection diode. The 1 kΩ series
resistor limits that current. With a pull-up chosen so SIG rests around
3.4–3.6 V, it's negligible.

---

## Design Decisions

| Decision | Why |
|----------|-----|
| Use servo port **S3** (GPIO 1) | S1 drives the head servo. S2 (GPIO 2) is an ESP32-C3 boot strapping pin |
| Power the sound board from **S3 V+ through a 1N4007**, coin cells removed | One battery for the whole droid. The diode drops 5 V to ~4.2 V (a full lithium cell's voltage, since the sound chip's maximum is unknown) and blocks back-feed |
| **Don't** connect S3 V+ to the header's VCC pin, or keep the cells in | Feeding the header bypasses the board's switch; leaving cells in would fight the droid's supply |
| A fixed **pull-up** replaces the photoresistor | The photoresistor was SIG's pull-up. Without one, SIG never rises and the trigger can't work |
| **1 kΩ** in series | Limits current if the boards are powered differently or the pin is misconfigured |
| **Open-drain**, no transistor | Fewer parts. An NPN pull-down also works if you prefer full isolation |
| Stock firmware + **Code block** | No custom firmware to maintain. The app's Code blocks run MicroPython on a button press |
| Remove the photoresistor | Otherwise room light (or darkness inside the droid) decides whether the trigger works |
