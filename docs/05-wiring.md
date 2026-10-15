# 05 — Wiring & Board Mods

Two mods to the sound board, then one cable to receiver-shield port **S3**:

1. **Power mod:** remove the coin cells and power the board from the droid.
2. **Photoresistor mod:** replace the photoresistor with a fixed pull-up.

---

## Wiring

```
CyberBrick receiver shield (S3)               MY-H1650 sound board
  Signal (GPIO 1) ──[ 1 kΩ ]────────────────  SIG (sensor header)
  GND ─────────────────────────────┬────────  GND (sensor header, middle pin)
                                 [470 µF]
  V+ (~5 V) ──►|── 1N4007 ─────────┴────────  coin-cell holder + clip (~4.2 V)
                                              VCC (sensor header): not connected

                     on the sound board:  VCC ──[ pull-up R2 ]── SIG
```

In the CyberBrick app, **leave S3 (PWM3) unassigned.** If it's configured as
a servo, the firmware sends 50 Hz pulses on it. Every pulse is a rising edge,
which retriggers the sound.

---

## Power Mod

**Status:** planned on the reference build, **not yet tested.**

The sound board normally runs on its coin cells (~4 V). This mod powers it from
S3's V+ pin instead, so the droid has one battery and the sound board switches
on with it.

- **1N4007 in series** (any 1N4001–1N4007). A silicon diode drops ~0.7–0.8 V,
  turning ~5 V into **~4.2 V**, the voltage of a full lithium cell. The sound
  chip's maximum voltage is unknown, so this keeps it where it already runs.
  The diode also stops the sound board feeding back into the CyberBrick.
- **470 µF capacitor** across the sound board's supply. The shield's 5 V rail
  also feeds the servos, and their current bursts cause dips that could
  glitch or reset the sound board.
- **No new ground wire.** The sensor header's middle pin is the same net as the
  battery − foil, so the cable's GND wire carries the return current. JST SH
  contacts are rated around 1 A; the sound board draws a few hundred mA at peak.

Steps:

1. **Remove both coin cells.**
2. With the cells out (board unpowered, so continuity is reliable), confirm:
   - the header's middle pin beeps to the − foil;
   - the two holders' top clips beep to each other (parallel). If one clip
     instead beeps to the other holder's − foil, they're in series: stop and
     rethink, because the board expects more than 4.2 V.
3. Build the cable's power lead and capacitor ([04-cable.md](04-cable.md)).
4. Solder the power lead to one holder's **top clip**.
5. Leave the sound board's slide switch **on**. It's still in the + path, so
   it works as a mute switch.
6. Power the droid and measure + clip to GND: expect **~4.1–4.3 V**.

> **Don't** plug USB into the sound board after this mod. There's no cell to
> charge.

---

## Photoresistor Mod

The photoresistor is the top half of a voltage divider on SIG. In light it's
a strong pull-up, so SIG rests at ~3.5 V. In the dark it barely pulls, and the
board's pull-down holds SIG near 0 V.

The trigger needs SIG to **rest high**. The CyberBrick pulls SIG low and lets
go, and the pull-up brings it back. Inside a droid it's dark, so the
photoresistor can't do that job reliably. It has to be replaced with a fixed
resistor (R2).

**Status:** photoresistor removed on the reference build. **That broke the
trigger:** SIG now rests near 0 V, and only shorting SIG to VCC plays a sound.
R2's value is not chosen yet.

### Choosing R2

R2 is a balance:

- **Too high** (weak): loses to the board's pull-down, so SIG rests too low to
  count as "light."
- **Too low** (strong): the CyberBrick, pulling down through the 1 kΩ in the
  cable, can't drag SIG low enough. Against a 1 kΩ pull-up it only gets SIG to
  ~2 V, which doesn't register as "dark."

Steps:

1. Unplug the signal wire, power the board, and measure SIG to GND. ~0 V
   confirms no pull-up.
2. Hold resistors across **VCC and SIG** (or the photoresistor's old pads):
   try **4.7 kΩ, 2.2 kΩ, 1 kΩ**. For each:
   - measure SIG to GND. **Aim for ≥ 3.4 V**;
   - short SIG to GND and release. **It should play on release.**
3. Solder in the highest value that passes both checks.
4. If only ~1 kΩ gets SIG high enough, replace the cable's 1 kΩ series resistor
   with **100–220 Ω** so the CyberBrick can pull SIG low enough. SIG rests
   around 3.5 V, below where the ESP32 pin's protection diode conducts, so it's
   still safe.
5. Reconnect the signal wire and test the remote button.

---

## Alternative: NPN Pull-Down

If you'd rather not have the ESP32 pin see the sound board's ~4 V at all, use
a transistor. The code is the same in reverse: S3 **high** pulls SIG low.

```
S3 Signal ──[ 1 kΩ ]── NPN base           (2N3904 / 2N2222 / BC547)
S3 GND ─────────────── NPN emitter ── SIG-header GND
                       NPN collector ── SIG
```

Fire with `trig.value(1); time.sleep(0.2); trig.value(0)` on a normal
`Pin.OUT` pin. This still needs the R2 pull-up.

---

## Mounting Notes

- Keep the cable away from the motor leads. The motors are switched at
  battery voltage and are electrically noisy.
- The sound board's slide switch must be **on** for it to play.
- Expect a sound when the droid powers up: the sound board powers on with it,
  and the CyberBrick toggles S3 at boot.
