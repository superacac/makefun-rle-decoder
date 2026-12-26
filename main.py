import os

input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(input_dir)[0]

with open(input_dir + "/" + name, "rb") as source:
    # A letter sentinel terminates the last count without an inner bounds check.
    data = source.read()[:-1] + b"a"

output = bytearray()
position = 0
length = len(data) - 1
while position < length:
    letter = data[position:position + 1]
    position += 1
    start = position
    while data[position] < 97:
        position += 1
    output.extend(letter * int(data[start:position]))

output.append(10)
with open(output_dir + "/" + name[:-3] + ".out", "wb") as target:
    target.write(output)
