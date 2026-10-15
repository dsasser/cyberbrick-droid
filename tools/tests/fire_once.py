# Fire the sound once from the REPL.
# usage: python3 tools/cb-repl.py -f tools/tests/fire_once.py

from machine import Pin
import time

trig = Pin(1, Pin.OPEN_DRAIN, value=1)
time.sleep_ms(500)
trig.value(0)
time.sleep_ms(200)
trig.value(1)
print('fired')
