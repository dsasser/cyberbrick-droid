# 05 — Wiring & Board Mods

Two mods to the sound board, an NPN transistor, and one cable to
receiver-shield port **S3**:

1. **Power mod:** remove the coin cells and power the board from the droid. *Built and measured.*
2. **Photoresistor mod:** replace the photoresistor with a fixed 1 kΩ pull-up. *Built and measured.*
3. **NPN transistor:** pulls SIG to GND when S3 goes high. *Built and working.*

---

## Wiring

```
CyberBrick receiver shield (S3)                    MY-H1650 sound board
  Signal (GPIO 1) ──[ 1 kΩ ]── NPN base
  GND ─────────────────────────┬── NPN emitter
                               └───────────────────  GND (sensor header, middle pin)
                                   NPN collector ──  SIG (sensor header)
  V+ (~5 V) ──►|── 1N4007 ─────────────────────────  coin-cell holder + clip
                                                     VCC (sensor header): not connected

                     on the sound board:  VCC ──[ 1 kΩ pull-up ]── SIG
                                          (soldered to the photoresistor's pads)
```

In the CyberBrick app, **leave S3 (PWM3) unassigned.** If it's configured as
a servo, the firmware sends 50 Hz pulses on it. With the transistor, every
pulse briefly pulls SIG low, which retriggers the sound.

---

## Power Mod

**Status:** built on the reference build. Measured **4.5–4.6 V** at the + clip
with the board idle and the pull-up fitted. It plays fine, with no capacitor
so far.

The sound board normally runs on its coin cells (~4 V). This mod powers it from
S3's V+ pin instead, so the droid has one battery and the sound board switches
on with it.

- **1N4007 in series** (any 1N4001–1N4007). The diode's drop depends on
  current: ~0.3 V at almost no load, ~0.8 V at a few mA. Measured on the
  reference build, with 5.0 V in:

  | Load | Output |
  |------|--------|
  | Meter only | 4.7 V |
  | 1 kΩ test resistor (~4 mA) | 4.2 V |
  | Sound board idle, with 1 kΩ pull-up | 4.5–4.6 V |

  That keeps the sound board close to a full lithium cell's 4.2 V. The sound
  chip's maximum voltage is unknown, so this keeps it near where it already
  ran. The diode also stops the sound board feeding back into the CyberBrick.
- **470 µF capacitor (optional)** across the sound board's supply. The shield's
  5 V rail also feeds the servos, and their current bursts can cause dips that
  glitch or reset the sound board. Add it if you hear crackles, cut-outs or
  restarts when servos move: on the + clip and a GND point, or spliced into the
  cable near the sound board.
- **No new ground wire.** The sensor header's middle pin is the same net as the
  battery − foil (confirmed by continuity with the cells out), so the cable's
  GND wire carries the return current. JST SH contacts are rated around 1 A;
  the sound board draws a few hundred mA at peak.

Steps:

1. **Remove both coin cells.**
2. With the cells out (board unpowered, so continuity is reliable), confirm the
   header's middle pin beeps to the − foil.
3. Build the cable's power lead ([04-cable.md](04-cable.md)).
4. Solder the power lead to one holder's **top clip**.
5. Leave the sound board's slide switch **on**. It's still in the + path, so
   it works as a mute switch.
6. Power the droid and measure + clip to GND: expect **~4.5 V** idle.

> **Don't** plug USB into the sound board after this mod. There's no cell to
> charge.

---

## Photoresistor Mod

The photoresistor is the top half of a voltage divider on SIG. In light it's
a strong pull-up, so SIG rests at ~3.5 V. In the dark it barely pulls, and the
board's pull-down holds SIG low.

The trigger needs SIG to **rest high** and then **rise** after being pulled
low. Inside a droid it's dark, so the photoresistor can't be that pull-up. It
has to be replaced with a fixed resistor.

**Status:** done on the reference build. A **1 kΩ** resistor is soldered to the
photoresistor's two pads.

| Measurement (S3 released, droid on) | Result |
|-------------------------------------|--------|
| SIG at rest, no pull-up | 0.8 V |
| SIG at rest, 1 kΩ pull-up | **3.9 V** |
| Jumper SIG → GND, then release | **Played 5 of 5** |

From these readings the board's own pull-down is roughly **6 kΩ**. That's
why a weaker pull-up won't do: 2.2 kΩ would leave SIG at only ~3.3 V.

**Check the pads before soldering.** With the board powered, one pad should
read the supply voltage (VCC) and the other the same as SIG.

---

## NPN Transistor

**Status: built and working.** `fire_once.py`, the app's test button and the
remote's Button1 (contacts shorted) all play, and `fire_repeat.py` played 10 of
10. Step 2 of the test plan (measuring SIG) is still to do.

The receiver shield has a series resistor of about 1 kΩ on each servo signal
pin (see [03-pinouts.md](03-pinouts.md)). Pulling SIG low straight from S3
only got it to ~2 V against the 1 kΩ pull-up, and the board played every
other time. A transistor does the pulling instead:

- S3 only has to supply the transistor's **base** current, ~1 mA, which the
  shield's resistor barely limits.
- The transistor connects SIG (collector) to GND (emitter) firmly. Expect
  ~0.1–0.2 V, about as low as the jumper test that played 5 of 5.
- The ESP32 pin no longer connects to SIG at all, so SIG's ~3.9 V never
  reaches it.

**The logic is inverted:**

| S3 | Transistor | SIG | Board sees |
|----|------------|-----|------------|
| Low (idle) | Off | ~3.9 V (pull-up wins) | Light |
| High | On | ~0.1–0.2 V | Dark |
| High → low | Off again | Rises to ~3.9 V | Light returns: **plays** |

Parts and leg order: [02-bom.md](02-bom.md) and [04-cable.md](04-cable.md#npn-pinout).

Test plan:

1. With S3 low, SIG reads ~3.9 V.
2. Hold S3 high (`tools/tests/hold_low.py`): SIG reads under ~0.3 V.
3. Fire 10 times with gaps (`tools/tests/fire_repeat.py`): all 10 play.
4. Update the Code block ([06-software.md](06-software.md)) and test the remote button.

---

## Mounting Notes

- Keep the cable away from the motor leads. The motors are switched at
  battery voltage and are electrically noisy.
- The sound board's slide switch must be **on** for it to play.
- Expect a sound when the droid powers up: the sound board powers on with it,
  and the CyberBrick toggles S3 at boot.
