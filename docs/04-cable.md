# 04 — Making the Dupont → JST SH 1.0 Cable

A cable from CyberBrick servo port S3 to the sound board. It carries three
conductors: signal (with a 1 kΩ resistor) and GND to the sensor header, and
power (with a diode) to the coin-cell holder's + clip.

---

## Wiring

```
CyberBrick end                                            Sound-board end
Dupont 1×3 female (2.54 mm)

  [1] GND    ─────────────────────────┬─────────────────  SH [mid] GND
                                      │
                                    [470 µF]  (stripe / − to GND)
                                      │
  [2] V+     ───►|── 1N4007 ──────────┴─────────────────  battery + clip (solder)
                (stripe toward the sound board)

  [3] Signal ────[ 1 kΩ ]─────────────────────────────────  SH [A] SIG

                                                            SH [B] VCC ── cut short, insulate
```

- **Don't connect V+ to the header's VCC pin.** Power goes to the battery +
  clip, so it passes through the board's power switch like the cells did.
- **Remove the coin cells** before connecting the power lead.
- Pin positions on the Dupont end follow the servo order GND, V+, signal.
  Confirm against your shield first ([03-pinouts.md](03-pinouts.md#servo-port-pin-order)).
- SIG and VCC are labelled A and B because the sensor header has no markings.
  Identify them on your board first ([03-pinouts.md](03-pinouts.md#identify-the-pins-yourself)).

---

## Steps

1. **Identify the pins** on your sound board and note which SH wire lands on
   SIG, GND and VCC. Plug the pigtail into the header and measure the wire ends.
2. **Cut the pigtail** to length, about 100–150 mm, or whatever reaches inside
   your droid.
3. **Cut the VCC wire short** at the SH end and cover it with heat-shrink, or
   pull its terminal out of the SH housing. A small needle releases the latch.
4. **Add the resistor to SIG.**
    1. Slide a short piece of 1.5 mm heat-shrink onto the SIG wire.
    2. Trim the resistor legs to about 5 mm, and solder one end to the SIG wire.
    3. Solder the other end to the wire that goes to the Dupont end.
    4. Shrink the tubing over the resistor.
5. **Check the diode** with a meter in diode mode: red on the plain end,
   black on the stripe end reads ~0.5–0.7. Reversed reads OL.
6. **Make the power lead.** Solder the diode inline in a length of hookup
   wire, stripe toward the sound-board end, and cover it with heat-shrink.
   Leave enough wire to reach the coin-cell holder's top clip.
7. **Add the capacitor near the sound-board end.** Solder its + leg to the
   power lead (after the diode) and its − leg (stripe side) to the GND wire.
   Insulate both joints.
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

With the cable unplugged from the CyberBrick, check resistance:

| Between | Expect |
|---------|--------|
| Dupont GND ↔ SH GND (middle) | ~0 Ω |
| Dupont signal ↔ SH SIG | ~1 kΩ |
| Dupont power ↔ battery + clip | Diode mode: ~0.5–0.7 V forward, OL reversed |
| SH VCC | Not connected to the cable |
| GND ↔ signal | Open (OL) |
| GND ↔ power | Not a short. The capacitor reads low, then climbs as it charges |

After plugging in and powering the droid, measure the battery + clip to GND.
Expect **~4.1–4.3 V**.
