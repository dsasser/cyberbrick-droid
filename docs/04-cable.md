# 04 — Making the Dupont → JST SH 1.0 Cable

A cable from CyberBrick servo port S3 to the sound board. It carries three
conductors from the CyberBrick: signal (to an NPN transistor's base through a
1 kΩ resistor), GND, and power (through a diode) to the coin-cell holder's +
clip. The transistor sits at the sound-board end and pulls SIG to GND.

> **Status:** built and working, including the **NPN transistor** (tested
> 2026-10-18 by shorting the remote's Button1 contacts). The first version of this cable ran the signal
> wire straight to SIG through 1 kΩ, which played only every other time (see
> [01-overview.md](01-overview.md#why-a-transistor)).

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
```

- **Don't connect V+ to the header's VCC pin.** Power goes to the battery +
  clip, so it passes through the board's power switch like the cells did.
- **Remove the coin cells** before connecting the power lead.
- The 470 µF capacitor is optional. Add it only if the sound glitches when
  servos move. The reference build has none so far.
- Pin positions on the Dupont end follow the servo order GND, V+, signal.
  Confirm against your shield first ([03-pinouts.md](03-pinouts.md#servo-port-pin-order)).
- SIG and VCC are labelled A and B because the sensor header has no markings.
  Identify them on your board first ([03-pinouts.md](03-pinouts.md#identify-the-pins-yourself)).

---

## NPN Pinout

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

## Steps

1. **Identify the pins** on your sound board and note which SH wire lands on
   SIG, GND and VCC. Plug the pigtail into the header and measure the wire ends.
2. **Cut the pigtail** to length, about 100–150 mm, or whatever reaches inside
   your droid.
3. **Cut the VCC wire short** at the SH end and cover it with heat-shrink, or
   pull its terminal out of the SH housing. A small needle releases the latch.
4. **Fit the transistor near the sound-board end.**
    1. Solder the **collector** to the SH SIG wire.
    2. Solder the **emitter** to the SH GND wire, which continues to the Dupont GND.
    3. Solder the **base** to the 1 kΩ resistor, and the resistor's other end
       to the wire that goes to the Dupont signal terminal.
    4. Heat-shrink each leg separately, then a larger sleeve over the whole
       transistor.
5. **Check the diode** with a meter in diode mode: red on the plain end,
   black on the stripe end reads ~0.5–0.7. Reversed reads OL.
6. **Make the power lead.** Solder the diode inline in a length of hookup
   wire, stripe toward the sound-board end, and cover it with heat-shrink.
   Leave enough wire to reach the coin-cell holder's top clip.
7. **Optional capacitor:** solder its + leg to the power lead (after the
   diode) and its − leg (stripe side) to the GND wire, near the sound-board end.
8. **Crimp the Dupont terminals** onto the GND, power and signal wires. Strip
   about 2 mm. The wire grips the inner tabs and the insulation grips the
   outer tabs.
9. **Insert into the 1×3 housing:** GND in position 1, power in position 2,
   signal in position 3. The terminals click in with the latch tab facing the
   housing window.
10. **Shrink a 3 mm sleeve** over the bundle near the Dupont housing for strain relief.
11. **Mark the housing** (paint pen or a dot of nail polish) at the GND end so
    it can't be plugged in rotated.
12. **Solder the power lead** to the coin-cell holder's top clip, with the
    cells removed.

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

With S3 held high, SIG should drop to **~0.1–0.2 V**.
