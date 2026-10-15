# Hold S3 low so you can measure SIG with a meter. It should read near 0 V.
# Release with: python3 tools/cb-repl.py "trig.value(1)"
# usage: python3 tools/cb-repl.py -f tools/tests/hold_low.py

from machine import Pin

trig = Pin(1, Pin.OPEN_DRAIN, value=0)
print('S3 held low')
