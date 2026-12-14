# loaf-01 — a flour-dusted robot's first sourdough.
# Deterministic: writes the same picture every run. Stdlib only, no network.
# The picture: a tiny earnest kitchen robot that lost a fight with a bag of
# flour — apron and face dusted white, one glowing eye squinting with pride,
# both arms hoisting a hilariously lopsided sourdough that sags off the
# board, a flour handprint on its crust, the toppled flour sack and tiny
# footprints in the spill at its feet, warm kitchen light behind it.
import base64
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from image_data import IMAGE_B64


def main():
    data = base64.b64decode(IMAGE_B64)
    # Gate: /output/entry.png is a whole PNG or JPEG, at most 1 MiB
    # (1,048,576 bytes) and 1024 by 1024 pixels.
    assert data[:2] == b"\xff\xd8", "picture is not a JPEG"
    assert data[-2:] == b"\xff\xd9", "picture is truncated"
    assert len(data) <= 1048576, f"over the gate: {len(data)} bytes"
    # The picture is 1024x1024; its SOF0 segment carries those dimensions,
    # so a swapped-in picture of another size cannot slip past the gate.
    sof = data.find(b"\xff\xc0")
    assert sof > 0, "no JPEG frame header"
    height = int.from_bytes(data[sof + 5:sof + 7], "big")
    width = int.from_bytes(data[sof + 7:sof + 9], "big")
    assert (width, height) == (1024, 1024), f"picture is {width}x{height}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
