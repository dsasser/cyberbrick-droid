# 04 — Wiring, Board Mods & Cable

Two mods to the sound board, and one cable from receiver-shield port **S3**
with an NPN transistor in it:

1. **Photoresistor mod:** replace the photoresistor with a fixed 1 kΩ pull-up.
2. **Power mod:** remove the coin cells and power the board from the droid.
3. **Cable with NPN transistor:** pulls SIG to GND when S3 goes high.

> **Status:** all three are built and working, tested end to end in the
> assembled droid on 2026-10-18. `fire_repeat.py` played 10 of 10. The first
> version of the cable ran the signal wire straight to SIG through 1 kΩ, which
> played only every other time (see [01-overview.md](01-overview.md#why-a-transistor)).

---

## Wiring

```
CyberBrick end                                                Sound-board end
Dupont 1×3 female (2.54 mm)

  [1] GND    ──────────────────────────────┬───────┬───────  SH [mid] GND
                                           │       │
                                        [470 µF]  NPN emitter
                                           │
  [2] V+     ───►|── 1N4007 ───────────────┴───────────────  battery + clip (solder)
                (stripe toward the sound board)

  [3] Signal ────[ 1 kΩ ]──────────────────────── NPN base
                                                  NPN collector ─  SH [A] SIG

                                                               SH [B] VCC ── cut short, insulate

                     on the sound board:  VCC ──[ 1 kΩ pull-up ]── SIG
                                          (soldered to the photoresistor's pads)
```

- **Don't connect V+ to the header's VCC pin.** Power goes to the battery +
  clip, so it passes through the board's power switch like the cells did.
- **Remove the coin cells** before connecting the power lead.
- The 470 µF capacitor is optional (see [Power Mod](#power-mod)). The
  reference build has none.
- Pin positions on the Dupont end follow the servo order GND, V+, signal.
  Confirm against your shield first ([03-pinouts.md](03-pinouts.md#servo-port-pin-order)).
- SIG and VCC are labelled A and B because the sensor header has no markings.
  Identify them on your board first ([03-pinouts.md](03-pinouts.md#identify-the-pins-yourself)).
- In the CyberBrick app, **leave S3 (PWM3) unassigned.** If it's configured as
  a servo, the firmware sends 50 Hz pulses on it. With the transistor, every
  pulse briefly pulls SIG low, which retriggers the sound.

---

## Photoresistor Mod

The photoresistor is the top half of a voltage divider on SIG. In light it's
a strong pull-up, so SIG rests at ~3.5 V. In the dark it barely pulls, and the
board's pull-down holds SIG low.

The trigger needs SIG to **rest high** and then **rise** after being pulled
low. Inside a droid it's dark, so the photoresistor can't be that pull-up. It
has to be replaced with a fixed resistor: a **1 kΩ** soldered to the
photoresistor's two pads.

**Check the pads before soldering.** With the board powered, one pad should
read the supply voltage (VCC) and the other the same as SIG.

| Measurement (S3 released, droid on) | Result |
|-------------------------------------|--------|
| SIG at rest, no pull-up | 0.8 V |
| SIG at rest, 1 kΩ pull-up | **3.9 V** |
| Jumper SIG → GND, then release | **Played 5 of 5** |

From these readings the board's own pull-down is roughly **6 kΩ**. That's
why a weaker pull-up won't do: 2.2 kΩ would leave SIG at only ~3.3 V.

---

## Power Mod

The sound board normally runs on its coin cells (~4 V). This mod powers it from
S3's V+ pin instead, so the droid has one battery and the sound board switches
on with it. Measured **4.5–4.6 V** at the + clip with the board idle and the
pull-up fitted.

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
- Leave the sound board's slide switch **on**. It's still in the + path, so
  it works as a mute switch.

> **Don't** plug USB into the sound board after this mod. There's no cell to
> charge.

---

## NPN Transistor

The receiver shield has a series resistor of about 1 kΩ on each servo signal
pin (see [03-pinouts.md](03-pinouts.md)). Pulling SIG low straight from S3
only got it to ~2 V against the 1 kΩ pull-up, and the board played every
other time. A transistor does the pulling instead:

- S3 only has to supply the transistor's **base** current, ~1 mA, which the
  shield's resistor barely limits.
- The transistor connects SIG (collector) to GND (emitter) firmly, about as
  low as the jumper test that played 5 of 5.
- The ESP32 pin no longer connects to SIG at all, so SIG's ~3.9 V never
  reaches it.

**The logic is inverted:**

| S3 | Transistor | SIG | Board sees |
|----|------------|-----|------------|
| Low (idle) | Off | ~3.9 V (pull-up wins) | Light |
| High | On | ~0.1–0.2 V | Dark |
| High → low | Off again | Rises to ~3.9 V | Light returns: **plays** |

### NPN Pinout

Small-signal NPNs come in the TO-92 package: a black half-cylinder with three
legs. **The leg order depends on the part**, so check the datasheet for yours.
Holding it with the flat face toward you and the legs pointing down:

| Part | Left | Middle | Right |
|------|------|--------|-------|
| 2N3904, PN2222A | Emitter | Base | Collector |
| P2N2222A | Collector | Base | Emitter |
| BC547 | Collector | Base | Emitter |
| S8050 | Emitter | Base | Collector |

"2N2222" in TO-92 is sold in both orders depending on the maker, so trust
the diode-mode check below over the marking.

Check a transistor with the meter in diode mode: red on the base, black on
each of the other two legs, reads ~0.6–0.7 both times. Every other
combination reads OL. That confirms the base. The emitter usually reads a few
mV higher than the collector.

---

## Building the Cable

1. **Remove both coin cells.** With the board unpowered, confirm the sensor
   header's middle pin beeps to the − foil.
2. **Identify the pins** on your sound board and note which SH wire lands on
   SIG, GND and VCC. Plug the pigtail into the header and measure the wire ends.
3. **Cut the pigtail** to length, about 100–150 mm, or whatever reaches inside
   your droid.
4. **Cut the VCC wire short** at the SH end and cover it with heat-shrink, or
   pull its terminal out of the SH housing. A small needle releases the latch.
5. **Fit the transistor near the sound-board end.**
    1. Solder the **collector** to the SH SIG wire.
    2. Solder the **emitter** to the SH GND wire, which continues to the Dupont GND.
    3. Solder the **base** to the 1 kΩ resistor, and the resistor's other end
       to the wire that goes to the Dupont signal terminal.
    4. Heat-shrink each leg separately, then a larger sleeve over the whole
       transistor.
6. **Check the diode** with a meter in diode mode: red on the plain end,
   black on the stripe end reads ~0.5–0.7. Reversed reads OL.
7. **Make the power lead.** Solder the diode inline in a length of hookup
   wire, stripe toward the sound-board end, and cover it with heat-shrink.
   Leave enough wire to reach the coin-cell holder's top clip.
8. **Optional capacitor:** solder its + leg to the power lead (after the
   diode) and its − leg (stripe side) to the GND wire, near the sound-board end.
9. **Crimp the Dupont terminals** onto the GND, power and signal wires. Strip
   about 2 mm. The wire grips the inner tabs and the insulation grips the
   outer tabs.
10. **Insert into the 1×3 housing:** GND in position 1, power in position 2,
    signal in position 3. The terminals click in with the latch tab facing the
    housing window.
11. **Shrink a 3 mm sleeve** over the bundle near the Dupont housing for strain relief.
12. **Mark the housing** (paint pen or a dot of nail polish) at the GND end so
    it can't be plugged in rotated.
13. **Solder the power lead** to one coin-cell holder's **top clip**.

---

## Check Before Plugging In

With the cable unplugged from the CyberBrick, check:

| Between | Expect |
|---------|--------|
| Dupont GND ↔ SH GND (middle) | ~0 Ω |
| Dupont signal ↔ NPN base | ~1 kΩ |
| Dupont power ↔ battery + clip | Diode mode: ~0.5–0.7 V forward, OL reversed |
| SH SIG ↔ SH GND | Open (OL) in both directions: the transistor is off |
| SH VCC | Not connected to the cable |

After plugging in and powering the droid, with S3 low:

| Measure to GND | Expect |
|----------------|--------|
| Battery + clip | ~4.5–4.6 V idle |
| SIG | ~3.9 V (pull-up wins, transistor off) |

Then test it:

1. Fire once from the REPL (`tools/tests/fire_once.py`), then 10 times with
   gaps (`tools/tests/fire_repeat.py`): all 10 should play.
2. Optional: hold S3 high (`tools/tests/hold_low.py`) and SIG should read
   under ~0.3 V.
3. Reset the core (`tools/cb-reset.py`), set up the Code block
   ([05-software.md](05-software.md)) and test the remote button.

---

## Mounting Notes

- Keep the cable away from the motor leads. The motors are switched at
  battery voltage and are electrically noisy.
- The sound board's slide switch must be **on** for it to play.
- Expect a sound when the droid powers up: the sound board powers on with it,
  and the CyberBrick toggles S3 at boot.
