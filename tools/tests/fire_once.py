# Fire the sound once from the REPL (NPN wiring; untested).
# usage: python3 tools/cb-repl.py -f tools/tests/fire_once.py

from machine import Pin
import time

trig = Pin(1, Pin.OUT, value=0)   # NPN off: SIG high
time.sleep_ms(500)
trig.value(1)                     # NPN on: SIG low ("dark")
time.sleep_ms(200)
trig.value(0)                     # NPN off: SIG rises, sound plays
print('fired')
