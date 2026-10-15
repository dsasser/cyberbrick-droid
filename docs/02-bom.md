# 02 — Bill of Materials

Parts to add sound to a CyberBrick droid that already has a core, receiver
shield and remote. Prices are rough estimates as of October 2026.

---

## Core Parts

| Ref | Component | Spec | Sourcing | Est. Price | Qty |
|-----|-----------|------|----------|------------|-----|
| U1 | MY-H1650 V6.4 sound module | MY1650A-16S chip, light-sensor trigger, USB-C, coin cells, speaker | TODO: add link | ~$5–10 | 1 |
| — | CyberBrick core + Remote Control Receiver Shield (X11) | Already in the droid | [Bambu Lab store](https://eu.store.bambulab.com/nl/products/remote-control-receiver-shield-1pcs) | — | 1 |
| — | CyberBrick remote (transmitter) | Already in the droid | Bambu Lab store | — | 1 |
| R1 | Resistor, **1 kΩ** | 1/4 W through-hole (or 1/8 W), goes inline in the signal wire | Any | <$0.10 | 1 |
| R2 | Resistor, SIG pull-up, **value TBD** | Replaces the photoresistor. Measure to choose; start with 4.7 kΩ, 2.2 kΩ, 1 kΩ | Any | <$0.10 | 1 |
| D1 | Diode, **1N4001–1N4007** | Rectifier, 1 A. In series with the power lead: 5 V → ~4.2 V | Any | <$0.10 | 1 |
| C1 | Capacitor, **470 µF, ≥10 V** electrolytic | Across the sound board's power, smooths dips when servos draw current | Any | <$0.50 | 1 |

> **Diode choice:** use a standard silicon rectifier (~0.7–0.8 V drop). A
> Schottky (e.g. 1N5817) drops only ~0.3 V and leaves 4.7 V. A TVS diode
> (e.g. P6KE15A) is a surge clamp, not a series diode, and won't work.
>
> **Coin cells aren't needed** after the power mod.

---

## Cable Parts

The cable runs from a receiver-shield servo port (Dupont, 2.54 mm) to the
sound board's 3-pin header (JST SH, 1.0 mm). See [04-cable.md](04-cable.md).

| Component | Spec | Sourcing | Est. Price | Qty |
|-----------|------|----------|------------|-----|
| JST SH 1.0 mm 3-pin pigtail | **Pre-crimped** single-ended lead, 28–30 AWG, ~100–150 mm | Amazon / AliExpress: "JST SH 1.0 3 pin pre-crimped cable" | ~$6 (10-pack) | 1 |
| Dupont 2.54 mm 3-pin female housing | Single-row 1×3 | Dupont connector kit | ~$8 (kit) | 1 |
| Dupont female crimp terminals | 2.54 mm, for 26–30 AWG | Same kit | — | 3 |
| Hookup wire | ~26 AWG, for the power lead to the battery + clip | Any | — | ~15 cm |
| Heat-shrink tubing | ~1.5 mm for the resistor joint, ~3 mm over the bundle | Any | — | ~5 cm |

> **Alternative to crimping Dupont:** cut a female–female Dupont jumper in half
> and solder it to the SH pigtail. Three jumpers give you the GND, power and
> signal wires. Use a 1×3 housing or tape them together so they can't plug in rotated.

---

## Tools

| Tool | Used for |
|------|----------|
| Multimeter (DC volts) | Identifying the sound-board pins, checking the cable |
| Soldering iron + solder | Inline resistor; photoresistor removal |
| Dupont crimper (e.g. SN-28B / PA-09) | Dupont terminals. Not needed with the jumper alternative |
| Flush cutters | Clipping the photoresistor leg, trimming wires |
| Heat gun or lighter | Heat-shrink |
| USB-C data cable | Testing the CyberBrick over the REPL |

---

## Optional

| Component | Why |
|-----------|-----|
| NPN transistor (2N3904 / 2N2222 / BC547) + 1 kΩ base resistor | Fully isolated pull-down instead of open-drain. See [05-wiring.md](05-wiring.md#alternative-npn-pull-down) |
| 100–220 Ω resistor | Replaces R1 if the pull-up has to be strong (~1 kΩ). See [05-wiring.md](05-wiring.md#photoresistor-mod) |
