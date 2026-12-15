"""Read one C620 feedback payload per line from stdin."""
import struct
import sys


def decode(payload):
    if len(payload) != 8:
        raise ValueError("Expected eight bytes")
    ticks, rpm, current, temperature = struct.unpack(">HhhBx", payload)
    if ticks >= 8192:
        raise ValueError("Encoder outside 13-bit range")
    return ticks, rpm, current, temperature


def delta(now, previous):
    return (now - previous + 4096) % 8192 - 4096


if __name__ == "__main__":
    print("ticks,rpm,current_raw,temp_c,relative_ticks")
    previous = None
    position = 0
    for number, line in enumerate(sys.stdin, 1):
        try:
            ticks, rpm, current, temp = decode(bytes.fromhex(line))
        except ValueError as error:
            sys.exit(f"Line {number}: {error}")
        if previous is not None:
            position += delta(ticks, previous)
        print(ticks, rpm, current, temp, position, sep=",")
        previous = ticks
