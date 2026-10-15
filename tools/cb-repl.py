#!/usr/bin/env python3
"""Stop a CyberBrick core's program and run Python in its REPL.

usage:
  cb-repl.py "line" ["line" ...]      run each line, print the output
  cb-repl.py -f test.py [seconds]     run a whole file, wait for output (default 3 s)
"""
import glob
import sys
import time

import serial

ports = glob.glob('/dev/cu.usbmodem*')
if not ports:
    sys.exit('No board found. Plug in the core and quit the CyberBrick app.')
s = serial.Serial(ports[0], 115200, timeout=0.2)


def read_for(seconds):
    end, out = time.time() + seconds, b''
    while time.time() < end:
        out += s.read(1024)
    return out.decode(errors='replace')


for _ in range(3):          # Ctrl-C: stop the stock program
    s.write(b'\x03')
    time.sleep(0.1)
s.write(b'\x02')            # Ctrl-B: normal REPL prompt
read_for(0.8)

if sys.argv[1:2] == ['-f']:
    code = open(sys.argv[2]).read()
    s.write(b'\x05')        # Ctrl-E: paste mode
    time.sleep(0.1)
    s.write(code.encode().replace(b'\n', b'\r') + b'\x04')  # Ctrl-D: run
    print(read_for(float(sys.argv[3]) if len(sys.argv) > 3 else 3).strip())
else:
    for line in sys.argv[1:]:
        s.write(line.encode() + b'\r')
        print(read_for(1.0).strip())
