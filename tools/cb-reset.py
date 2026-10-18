#!/usr/bin/env python3
"""Reset a CyberBrick core so the stock program (remote, servos, motors) runs again.

Run this after any cb-repl.py test.

usage:
  cb-reset.py
"""
import glob
import sys
import time

import serial

ports = glob.glob('/dev/cu.usbmodem*')
if not ports:
    sys.exit('No board found. Plug in the core and quit the CyberBrick app.')
s = serial.Serial(ports[0], 115200, timeout=0.2)

for _ in range(3):          # Ctrl-C: stop whatever is running
    s.write(b'\x03')
    time.sleep(0.1)
s.write(b'\x02')            # Ctrl-B: normal REPL prompt
time.sleep(0.5)
s.write(b'import machine; machine.reset()\r')
time.sleep(0.5)
s.close()
print('Core reset. Remote, servos and motors should respond in a few seconds.')
