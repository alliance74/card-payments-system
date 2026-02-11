"""
Simple RFID test script for ESP8266
Upload this to test if RFID reader is working
"""
from mfrc522 import MFRC522
from machine import Pin
import time

print("=" * 40)
print("RFID Reader Test")
print("=" * 40)

# Initialize RFID reader
# ESP8266 pins: SCK=14(D5), MOSI=13(D7), MISO=12(D6), CS=15(D8), RST=4(D2)
try:
    rdr = MFRC522(sck=14, mosi=13, miso=12, rst=4, cs=15)
    print("✓ RFID reader initialized")
except Exception as e:
    print("✗ RFID initialization failed:", e)
    import sys
    sys.exit()

print("\nWaiting for card...")
print("Hold an RFID card near the reader")
print("-" * 40)

while True:
    (stat, tag_type) = rdr.request(rdr.REQIDL)
    
    if stat == rdr.OK:
        print("\n✓ Card detected!")
        
        (stat, raw_uid) = rdr.anticoll()
        
        if stat == rdr.OK:
            uid = "".join(["%02X" % x for x in raw_uid])
            print(f"Card UID: {uid}")
            print(f"Raw UID: {raw_uid}")
            print("-" * 40)
            time.sleep(2)
    
    time.sleep(0.1)
