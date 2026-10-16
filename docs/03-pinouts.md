# 03 — Pinouts & Connectors

Pin maps for both boards, the connector types, and how to identify the pins on
your own sound board with a multimeter.

---

## MY-H1650 V6.4: 3-Pin Header

The board has two 3-pin **JST SH 1.0 mm** headers on the component side, with
no silkscreen labels. The trigger is on the one we call the **sensor header**
(black wires in the [close-up photo](images/h1650-connectors-closeup.jpg)).

| Pin | Function | Measured (board on) | Board off | Connect to |
|-----|----------|---------------------|-----------|------------|
| Outer pin A | **SIG**: light-sensor line, trigger input | ~3.5 V in room light, drops toward 0 V in the dark | 0 V | CyberBrick S3 signal through 1 kΩ |
| Middle | **GND** | 0 V | 0 V | CyberBrick S3 GND |
| Outer pin B | **VCC**: battery after the power switch | ~4.0 V | 0 V | **Nothing.** Also one end of the SIG pull-up resistor |

The power switch is on the + side (all pins read 0 V with the board off).

### Power points (for the power mod)

| Point | What it is | Use |
|-------|------------|-----|
| Coin-cell holder **top clip** | Battery + (before the switch) | Power lead from S3 V+ through the 1N4007 |
| Round foil pad under the cell | Battery − | Nothing to solder to on most boards. Not needed: it's the same net as the header's middle pin |
| Header **middle pin** | GND | Carries the power return as well as the signal reference |

With the cells **out**, the board is unpowered, so a continuity check is
reliable. On the reference board, the header's middle pin beeps to the −
foil. Check yours before relying on it.

> **TODO:** say which physical side SIG is on, relative to the board edge or
> the connector latch. Until then, identify it with the steps below. It takes
> two minutes.

### Identify the pins yourself

Unplug anything from the header, switch the board on, and put the black probe
on a known ground. The **metal shell of the USB-C port** works.

1. Measure each pin.
   - **0 V** → GND.
   - **Steady ~4 V** → VCC.
   - **Changes with light** → SIG. Cover the photoresistor and watch it drop.
2. Confirm SIG: with the sensor uncovered, touch SIG to GND with a jumper for
   one second, then remove it. The sound should play **when you remove it**.

> **Don't trust a continuity beep** on this board with the cells installed.
> The meter's beep is fooled by the powered circuit. It reported the GND pin
> as connected to battery + on our board.
>
> **Never short VCC to GND.** It shorts the battery.

---

## CyberBrick Receiver Shield (X11)

The receiver shield maps its ports to the CyberBrick core's ESP32-C3 GPIOs.
All signals are **3.3 V logic**.

| Port | GPIO | Stock use | Notes |
|------|------|-----------|-------|
| S1 | 3 | Servo 1 (PWM1) | Head servo in this build |
| S2 | 2 | Servo 2 (PWM2) | **Boot strapping pin.** A device pulling it low at power-up can stop the core booting |
| **S3** | **1** | Servo 3 (PWM3) | **Used for the sound trigger.** Its V+ (~5 V) powers the sound board. Also an analog input |
| S4 | 0 | Servo 4 (PWM4) | Also an analog input |
| M1 | 4, 5 | Motor 1 via HTD8811 driver | Battery-voltage outputs, not logic. **Never** wire to the sound board |
| M2 | 6, 7 | Motor 2 via HTD8811 driver | Same as M1 |
| D1 | 21 | WS2812 LED 1 / buzzer 1 | |
| D2 | 20 | WS2812 LED 2 / buzzer 2 | |
| (core) | 8 | On-board RGB LED | |
| (core) | 9 | User button | |
| (core) | 10 | Role pin: low = receiver, high = remote | |

S1–S4 were confirmed from the stock firmware (`/bbl/servos.py`:
`SERVO_CHANNEL1 = 3` … `SERVO_CHANNEL4 = 0`). The other rows come from the
[rotorman CyberBrick_ESPNOW wiki](https://github-wiki-see.page/m/rotorman/CyberBrick_ESPNOW/wiki/CyberBrick-Receiver-Shield-(X11)).

> **Servo signal pins have a series resistor on the shield, ~1 kΩ.** With
> GPIO 1 driven low and a 1 kΩ pull-up on the far end, the S3 header pin only
> reached **1.8 V**. That's estimated from voltage readings, not confirmed on
> the PCB. It's harmless for servos, which draw almost no signal current, but
> it means a servo pin **can't pull a load firmly to GND**. Use a transistor
> for anything that needs a solid low.

### Servo-port pin order

Servo ports normally follow the hobby-servo layout:

| Position | Function | Typical servo wire |
|----------|----------|--------------------|
| 1 | GND | Brown / black |
| 2 | V+ | Red |
| 3 | Signal | Orange / yellow / white |

> **TODO:** confirm against the receiver shield silkscreen. Before crimping,
> check with a meter: GND reads 0 V against the battery negative, and V+
> reads the servo supply voltage.

**Servo V+ voltage:** not published as a spec. The shield takes a
7.4–12.6 V battery, and the store page says the servo ports accept
"universal 5V servo motors," so expect ~5 V regulated. Measure yours.
Source: [Bambu Lab store](https://eu.store.bambulab.com/nl/products/remote-control-receiver-shield-1pcs).

---

## Connector Types

| Where | Connector | Pitch | Notes |
|-------|-----------|-------|-------|
| H1650 sensor header | **JST SH**, 3-pin | **1.0 mm** | Use pre-crimped pigtails. SH crimps are tiny and fiddly |
| CyberBrick servo ports S1–S4 | **Dupont** (2.54 mm header) | 2.54 mm | Female Dupont housing on the cable |
