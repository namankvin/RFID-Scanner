import time
from pathlib import Path

print("Watching for dump.txt updates...")

last_mod = None
while True:
    file = Path("dump.txt")
    if file.exists():
        mod_time = file.stat().st_mtime
        if last_mod != mod_time:
            data = file.read_text().strip()
            print("\n[New File Detected]")
            print("Raw dump:", data)
            try:
                ascii_data = bytes.fromhex(data[:32]).decode("ascii", errors="ignore")
                print("Extracted Roll:", ascii_data)
            except Exception as e:
                print("Error decoding:", e)
            last_mod = mod_time
    time.sleep(2)


# manual code

# from pathlib import Path

# data = Path("dump.txt").read_text().strip()
# print("Raw memory dump:", data)

# hex_part = data[:32]
# ascii_data = bytes.fromhex(hex_part).decode("ascii", errors="ignore")
# print("Extracted ASCII:", ascii_data)