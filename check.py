# /// script
# requires-python = ">=3.9"
# dependencies = ["hidapi==0.16.0"]
# ///
"""Verify the Alice75 keymap snapshots without changing any keyboard settings."""

import argparse
import json
import struct
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent / "Alice75"
# Each step updates the previous snapshot. Rows and columns on layer 1 start at 0.
STEPS = [
    ("after", {(2, 15): 0x0919, (3, 14): 0x006D, (3, 15): 0x006C, (4, 15): 0x006B}),
    ("with-modifiers", {(5, 1): 0x0800, (5, 2): 0x0400}),
    ("with-snipaste", {(2, 14): 0x003A}),
    ("home-del", {(2, 15): 0x004C}),
]


def snapshot(stage):
    lines = (DATA / f"keymap-{stage}.txt").read_text().splitlines()
    if len(lines) != 26 or lines[:2] != ["protocol 12", "layers 4"]:
        raise ValueError(f"Invalid header or line count in keymap-{stage}.txt")
    cells = []
    for index, line in enumerate(lines[2:]):
        prefix, _, values = line.partition(": ")
        row = values.split()
        if prefix != f"L{index // 6} R{index % 6}" or len(row) != 16:
            raise ValueError(f"Invalid row on line {index + 3} of keymap-{stage}.txt")
        cells.extend(int(code, 16) for code in row)
    struct.pack(">384H", *cells)  # Also check the 16-bit keycode range.
    return cells


def compare(label, expected, actual):
    changes = [
        f"L{i // 96} R{i % 96 // 16} C{i % 16}  expected {a:04X}  found {b:04X}"
        for i, (a, b) in enumerate(zip(expected, actual)) if a != b
    ]
    if changes:
        raise ValueError(f"Keymap differences in {label}\n" + "\n".join(changes))


def read_device():
    import hid

    ports = [p for p in hid.enumerate(0x36B0, 0x3016)
             if p["product_string"] == "Alice75"
             and (p["usage_page"], p["usage"]) == (0xFF60, 0x61)]
    if len(ports) != 1:
        raise ValueError("Connect one Alice75 by USB and close any VIA tabs using it.")
    device = hid.device()

    def query(request):
        # Only VIA protocol version, layer count and keymap buffer reads.
        if request[0] not in (0x01, 0x11, 0x12):
            raise ValueError("Unsupported VIA query.")
        device.write(b"\0" + request.ljust(32, b"\0"))
        reply = bytes(device.read(32, 1200))
        if len(reply) != 32 or not reply.startswith(request):
            raise ValueError("VIA timed out or returned an unexpected response.")
        return reply[len(request):]

    device.open_path(ports[0]["path"])
    try:
        if query(b"\x01")[:2] != b"\x00\x0c" or query(b"\x11")[0] != 4:
            raise ValueError("The keyboard must use VIA protocol 12 and have four layers.")
        raw = bytearray()
        for offset in range(0, 768, 28):
            n = min(28, 768 - offset)
            raw.extend(query(struct.pack(">BHB", 0x12, offset, n))[:n])
        return struct.unpack(">384H", raw)
    finally:
        device.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--live", action="store_true",
        help="also compare the USB keyboard with the latest snapshot",
    )
    args = parser.parse_args()
    definition = json.loads((DATA / "Alice75.json").read_bytes())
    if (definition["vendorId"], definition["productId"], definition["matrix"]) != (
        "0x36B0", "0x3016", {"rows": 6, "cols": 16}
    ):
        raise ValueError("The VIA definition does not match the Alice75.")
    expected = snapshot("before")
    original = expected.copy()
    for stage, updates in STEPS:
        for (row, col), keycode in updates.items():
            expected[96 + row * 16 + col] = keycode
        compare(stage, expected, snapshot(stage))
    if sum(a != b for a, b in zip(original, expected)) != 7:
        raise ValueError("Expected seven changes between the first and last snapshots.")
    print(f"Verified {len(STEPS) + 1} snapshots. All seven changes are on the macOS base layer.")
    if args.live:
        compare("the connected keyboard", expected, read_device())
        print("All 384 positions across four layers match the latest snapshot.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError, ImportError, struct.error) as error:
        sys.exit(str(error))
