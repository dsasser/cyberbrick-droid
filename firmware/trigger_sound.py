# CyberBrick Code block: trigger the MY-H1650 sound module.
#
# Tested 2026-10-18 with the NPN transistor wiring in docs/04-wiring.md.
#
# Paste this into a Code block in the CyberBrick app and map a remote button's
# "press down" event to it. S3 (GPIO 1) must be left unassigned in the app.
#
# S3 high switches the NPN on, pulling the sound board's light-sensor line to
# GND ("dark"). S3 low switches it off, the pull-up raises the line ("light"),
# and the board plays.
#
# Use time.sleep(), not time.sleep_ms(): the firmware rewrites time.sleep()
# into a non-blocking wait, so servos and motors keep running.

from machine import Pin
import time

trig = Pin(1, Pin.OUT, value=1)
time.sleep(0.2)
trig.value(0)
