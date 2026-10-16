# Fire the sound 10 times, 8 s apart, to check it triggers reliably
# (NPN wiring; untested). Three blue blinks on the core's LED mean "starting";
# each green flash is one fire, so you can tally which ones played.
# usage: python3 tools/cb-repl.py -f tools/tests/fire_repeat.py 95

from machine import Pin
import neopixel
import time

trig = Pin(1, Pin.OUT, value=0)
led = neopixel.NeoPixel(Pin(8, Pin.OUT), 1)


def blink(color, ms):
    led[0] = color
    led.write()
    time.sleep_ms(ms)
    led[0] = (0, 0, 0)
    led.write()


for _ in range(3):
    blink((0, 0, 40), 250)
    time.sleep_ms(250)

for i in range(10):
    time.sleep_ms(8000)
    trig.value(1)
    time.sleep_ms(200)
    trig.value(0)
    blink((0, 40, 0), 300)
    print('fire', i + 1)
