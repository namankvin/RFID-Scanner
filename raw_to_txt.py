import serial
from pathlib import Path

port = '/dev/tty.usbserial-110'   # 👈 This is where your PN532 (or ESP32) shows up
baud = 115200                     # 👈 Communication speed
ser = serial.Serial(port, baud, timeout=5)

print("🔌 Connected to PN532. Waiting for NFC data...")

data = ser.read(4096).decode(errors="ignore")

Path("dump.txt").write_text(data)

print("✅ Dump saved to dump.txt")
ser.close()