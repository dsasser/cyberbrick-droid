# 06 — Troubleshooting

Symptoms, causes and fixes, most of them found the hard way.

---

## Sound Doesn't Play

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| Nothing plays, even with a jumper SIG → GND and release | Sound board off or unpowered | Slide switch on. Measure the + clip to GND: ~4.5 V idle with the droid on (power mod). The board's push-button is volume, not a trigger |
| Remote button does nothing, REPL test works | Button not mapped to the Code slot, config not uploaded, or the remote's button not closing | Re-check the mapping and upload; try the app's **test** button for the event |
| **Plays every other time** (1, 3, 5…) | SIG isn't pulled low enough. The shield's ~1 kΩ on S3 stops a direct pull getting below ~2 V | Use the [NPN transistor](04-wiring.md#npn-transistor) |
| S3 header pin reads ~1.8 V while the GPIO is driven low | The shield's built-in series resistor on servo signal pins | Expected. Don't drive loads directly from servo pins; use a transistor |
| Worked once, then never again | Driving S3 **high** to make SIG rise. 3.3 V is marginal against the ~4 V chip | Let a pull-up make the "high"; only pull SIG low |
| Works in daylight, not in the droid | Photoresistor still fitted; the dark pulls SIG low | Do the [photoresistor mod](04-wiring.md#photoresistor-mod) |
| Works sometimes with the sensor taped | Tape lets light through | Better cover, or do the mod |
| Pulling SIG low through 1 kΩ doesn't trigger | The photoresistor in light is only ~1 kΩ, so 1 kΩ to GND only reaches ~2 V | Pull low with the GPIO or a direct short, not a resistor to GND |
| Stopped working after removing the photoresistor; only shorting SIG to VCC plays | The photoresistor was SIG's pull-up, so SIG now rests at ~0 V and never rises | Fit a 1 kΩ pull-up on the photoresistor's pads ([photoresistor mod](04-wiring.md#photoresistor-mod)) |
| Results make no sense from one test to the next | Temporary connections (pressed-on or wrapped resistor legs, test clips) | Tack-solder test parts; wiggle the cable while checking continuity |
| Plays repeatedly, or at random | S3 assigned as a servo in the app (50 Hz pulses) | Unassign PWM3 |
| NPN fitted, SIG stuck low | Collector and emitter swapped, or S3 stuck high | Check the leg order ([NPN pinout](04-wiring.md#npn-pinout)); reset the core |
| NPN fitted, SIG never goes low | No base current: base resistor open, base/emitter swapped, or the Code block still uses open-drain | Check joints and leg order; use the NPN Code block |

## Power Mod

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| 0 V at the + clip | Diode backwards, or V+ / GND swapped at the Dupont end | Stripe toward the sound board; check the servo-port pin order |
| ~4.7 V or more at the + clip with the sound board connected | A Schottky diode was used (a 1N4007 gave 4.5–4.6 V idle) | Use a 1N4001–1N4007 |
| ~5 V at the + clip | Diode shorted or bypassed | Check the solder joints |
| Sound glitches, cuts out or restarts when servos move | Servo current bursts sag the shared 5 V rail | Add or enlarge the capacitor (470 µF+) close to the sound board |

## Expected Behaviour

| Behaviour | Why |
|-----------|-----|
| Plays once whenever the droid powers up | The firmware sets up PWM on all servo pins at startup, toggling S3; with the power mod the sound board also powers on at the same moment |
| Plays when you unplug or plug in the cable | Plugging in powers the board up; with the old direct wiring, unplugging released SIG just like the trigger |
| Head servo freezes for a moment on trigger | `time.sleep_ms()` used in the Code block. Switch to `time.sleep()` |

## REPL / USB

| Symptom | Cause | Fix |
|---------|-------|-----|
| `No board found` / no `/dev/cu.usbmodem*` | Charge-only cable, loose adapter, or core not plugged in | Use a data cable; reseat or skip adapters |
| Port exists but the board is silent (no echo) | Intermittent USB connection | Reseat the cable/adapter, then reset the core |
| `Resource busy` | CyberBrick app or another serial tool has the port | Quit it |
| `could not enter raw repl` | `mpremote` soft reset restarted the stock program | Use `tools/cb-repl.py` |
| Output cut off | Line mode reads for 1 s | Use `-f file.py <seconds>` |
| Remote and servos dead after testing | Stock program paused by the REPL | Reset the core |

## Measuring Tips

- Use the **USB-C port shell** on the sound board as the ground reference.
- Measure **voltages with the board powered**. Continuity and resistance
  readings are only reliable with the board unpowered: coin cells out, or
  the droid off after the power mod.
- Stick to SIG↔GND and SIG↔VCC when experimenting. SIG connects to VCC only
  through resistance, so shorting it is harmless.
  **VCC↔GND is a dead short across the battery.**
