# CyberBrick Code block: trigger the MY-H1650 sound module.
#
# Paste this into a Code block in the CyberBrick app and map a remote button's
# "press down" event to it. S3 (GPIO 1) must be left unassigned in the app.
#
# Pulls the sound board's light-sensor line low ("dark"), then releases it.
# The pull-up on SIG raises the line ("light") and it plays. With the
# photoresistor removed, a fixed pull-up resistor (VCC to SIG) is required.
#
# Use time.sleep(), not time.sleep_ms(): the firmware rewrites time.sleep()
# into a non-blocking wait, so servos and motors keep running.

from machine import Pin
import time

trig = Pin(1, Pin.OPEN_DRAIN, value=0)
time.sleep(0.2)
trig.value(1)
