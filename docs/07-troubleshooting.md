# 07 — Troubleshooting

Symptoms, causes and fixes, most of them found the hard way.

---

## Sound Doesn't Play

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| Nothing on any trigger, including the board's own button | Sound board off or unpowered | Slide switch on. Measure the + clip to GND: ~4.1–4.3 V with the droid on (power mod) |
| Remote button does nothing, REPL test works | Button not mapped to the Code slot, or config not uploaded | Re-check the mapping and upload again |
| Worked once, then never again | Driving S3 **high** instead of open-drain. 3.3 V is marginal against the ~4 V chip | Use `Pin.OPEN_DRAIN`: pull low, then release |
| Works in daylight, not in the droid | Photoresistor still fitted; the dark pulls SIG low | Do the [photoresistor mod](05-wiring.md#photoresistor-mod) |
| Works sometimes with the sensor taped | Tape lets light through | Better cover, or do the mod |
| Pulling SIG low through 1 kΩ doesn't trigger | The photoresistor in light is only ~1 kΩ, so 1 kΩ to GND only reaches ~2 V | Pull low with the GPIO or a direct short, not a resistor to GND |
| Stopped working after removing the photoresistor; only shorting SIG to VCC plays | The photoresistor was SIG's pull-up, so SIG now rests at ~0 V and never rises | Fit a fixed pull-up from VCC to SIG ([choosing R2](05-wiring.md#choosing-r2)) |
| Pull-up fitted, SIG rests high, but the remote still doesn't trigger | Pull-up too strong for the 1 kΩ series resistor: SIG doesn't go low enough | Higher-value pull-up, or a 100–220 Ω series resistor |
| Plays repeatedly, or at random | S3 assigned as a servo in the app (50 Hz pulses) | Unassign PWM3 |

## Power Mod

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| 0 V at the + clip | Diode backwards, or V+ / GND swapped at the Dupont end | Stripe toward the sound board; check the servo-port pin order |
| ~4.6–4.7 V at the + clip | A Schottky diode was used | Use a 1N4001–1N4007 |
| ~5 V at the + clip | Diode shorted or bypassed | Check the solder joints |
| Sound glitches, cuts out or restarts when servos move | Servo current bursts sag the shared 5 V rail | Add or enlarge the capacitor (470 µF+) close to the sound board |

## Expected Behaviour

| Behaviour | Why |
|-----------|-----|
| Plays once whenever the droid powers up | The firmware sets up PWM on all servo pins at startup, toggling S3; with the power mod the sound board also powers on at the same moment |
| Plays when you unplug the cable | Unplugging releases SIG, just like the trigger does |
| Head servo freezes for a moment on trigger | `time.sleep_ms()` used in the Code block. Switch to `time.sleep()` |

## REPL / USB

| Symptom | Cause | Fix |
|---------|-------|-----|
| `No board found` / no `/dev/cu.usbmodem*` | Charge-only cable, or core not plugged in | Use a data cable |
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
