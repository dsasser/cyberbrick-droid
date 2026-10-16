# Hold SIG low so you can measure it (NPN wiring; untested).
# S3 high switches the NPN on; SIG should read under ~0.3 V.
# Release with: python3 tools/cb-repl.py "trig.value(0)"
# usage: python3 tools/cb-repl.py -f tools/tests/hold_low.py

from machine import Pin

trig = Pin(1, Pin.OUT, value=1)
print('S3 high: NPN on, SIG held low')
