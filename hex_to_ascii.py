# Reads hex from output.hex and converts to ASCII

input_file = "output.hex"

with open(input_file, "r") as fin:
    hex_string = fin.read().strip()

# Convert hex string to ASCII (ignoring unprintable characters)
ascii_chars = []
for i in range(0, len(hex_string), 2):
    byte = int(hex_string[i:i+2], 16)
    # Only show printable ASCII (32-126); can be adjusted for full range
    if 32 <= byte <= 126:
        ascii_chars.append(chr(byte))
    else:
        ascii_chars.append('.')  # dot for unprintable chars

ascii_text = ''.join(ascii_chars)
ascii_text = ascii_text[16:25]
print(ascii_text)
