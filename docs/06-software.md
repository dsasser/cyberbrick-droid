# 06 — Software Setup

The trigger runs as a **Code block** in the CyberBrick app, on stock firmware.
You can test it first over USB with `tools/cb-repl.py`.

---

## CyberBrick App: Code Block

1. Open your droid's config in the CyberBrick app.
2. In the **Code** block, paste the contents of
   [`firmware/trigger_sound.py`](../firmware/trigger_sound.py) into a slot
   (e.g. "Code 1").
3. Map a remote button's **press down** event to that Code slot. Button1
   is used here.
4. Leave **S3 / PWM3 unassigned**.
5. Upload the config to the receiver and press the button.

Menu names in the app may differ slightly. These steps were worked out from
the uploaded config (`/rc_config` on the core). The app's **test** button
for an event sends it through the firmware's simulation path, so it runs the
Code block without the remote.

> **The Code block changed for the NPN transistor** (tested 2026-10-18 by
> shorting the remote's Button1 contacts). The transistor inverts the logic: S3 high pulls SIG low. The old
> open-drain version (`Pin.OPEN_DRAIN`, pull low, then release) only suits a
> direct connection to SIG, which turned out to be unreliable (see
> [01-overview.md](01-overview.md#why-a-transistor)).

### How Code blocks run

From the stock firmware's `/bbl/executor.py` (receiver firmware RC 01.00.01.01):

- Your code is indented automatically and runs inside an `async` function.
  Write it flat.
- `time.sleep(x)` is rewritten to `await asyncio.sleep(x)`, so other tasks
  keep running. **`time.sleep_ms()` isn't rewritten** and blocks everything.
- `while True:` is rewritten so the loop stops when the block is stopped.
- Some commands are blocked for safety (e.g. `exec`, `eval`, `os.`).

---

## Testing Over the REPL

The REPL is a live Python prompt on the CyberBrick core over USB. Use it to
test pins and signals before involving the app.

**One-time setup:**

```bash
python3 -m pip install --user mpremote   # also installs pyserial
```

**Each session:** quit the CyberBrick app (it holds the USB port), then plug
the core into your computer with a USB-C data cable.

**Run a test:**

```bash
python3 tools/cb-repl.py -f tools/tests/fire_once.py       # one trigger
python3 tools/cb-repl.py -f tools/tests/fire_repeat.py 95  # ten, 8 s apart
python3 tools/cb-repl.py -f tools/tests/hold_low.py        # hold SIG low to measure
python3 tools/cb-repl.py "print(1+1)"                      # one-off lines
```

The test scripts use the NPN logic (S3 high = SIG low). Run
`tools/cb-reset.py` afterwards to bring the remote back. `fire_repeat.py` blinks the core's LED blue three times to
say "starting," then green on each fire, so you can tally which ones played.

**If the board goes silent** (no output, not even the echo of your code) or
reports `No board found`, suspect the USB cable or adapter before the core.
A loose USB-C to USB-A adapter caused both during testing.

**Restore the core afterwards:** testing pauses the stock program (remote,
servos and motors stop responding). Reset with:

```bash
python3 tools/cb-reset.py
```

or press the core's reset button, or replug it.

### Why not plain `mpremote`?

The core's `boot.py` starts the receiver program on every boot. `mpremote`
soft-resets the board, which restarts that program, then fails with
`could not enter raw repl`. `cb-repl.py` sends Ctrl-C to stop the program and
Ctrl-B for a normal prompt, then types your code. Use `-f` (paste mode) for
multi-line files.

`mpremote ... resume fs cp` does work for copying files off the core, because
`resume` skips the reset:

```bash
mpremote connect /dev/cu.usbmodem2101 resume fs cp :rc_config rc_config
```

`cb-repl.py` finds the first `/dev/cu.usbmodem*` port, which is the macOS
naming. On Linux, change the glob to `/dev/ttyACM*`.
