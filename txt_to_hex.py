import re

input_file = "dump.txt"
output_file = "output.hex"

full_hex = ''

with open(input_file, "r") as fin:
    for line in fin:
        # Find all hex data inside brackets
        match = re.search(r'\[([^\]]+)\]', line)
        if match:
            # Split by colon, strip whitespace, and join
            hex_bytes = [x.strip() for x in match.group(1).split(':')]
            full_hex += ''.join(hex_bytes)

# Save hex string into output file
with open(output_file, "w") as fout:
    fout.write(full_hex)

print(f"Wrote {len(full_hex)//2} bytes in hex format to {output_file} ")
