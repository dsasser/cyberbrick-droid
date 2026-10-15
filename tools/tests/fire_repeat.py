# Fire the sound three times, 5 s apart, to check it triggers reliably.
# usage: python3 tools/cb-repl.py -f tools/tests/fire_repeat.py 17

from machine import Pin
import time

trig = Pin(1, Pin.OPEN_DRAIN, value=1)
for i in range(3):
    time.sleep_ms(5000)
    trig.value(0)
    time.sleep_ms(200)
    trig.value(1)
    print('fire', i + 1)
