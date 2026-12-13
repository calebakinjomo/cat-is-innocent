"""One Image: The Cat Is Innocent.

Writes the entry image to /output/entry.png.

The picture: a grey tabby cat sits bolt upright, wide-eyed and blameless,
wrapped head to tail in unspooled toilet paper like a mummy, an empty
cardboard toilet-paper roll perched on its head like a little hat, shredded
paper strewn all over the floor around its paws. The cat denies everything.
The toilet paper disagrees.

The image is shipped in this repository as entry.png and copied out
byte-for-byte, so every run produces an identical file.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")


MAX_BYTES = 1_048_576  # gate: at most 1 MiB
MAX_SIDE = 1_024  # gate: at most 1024x1024


def png_dimensions(path):
    """Read width/height from a PNG's IHDR chunk (no image library needed)."""
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG")
    length, chunk_type = struct.unpack(">I4s", head[8:16])
    if chunk_type != b"IHDR" or length != 13:
        raise ValueError("entry.png has no valid IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    if not os.path.isfile(SOURCE):
        raise FileNotFoundError("shipped entry.png missing next to main.py")
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    # Fail loudly instead of silently handing the gate a bad file.
    width, height = png_dimensions(DEST)
    assert width <= MAX_SIDE and height <= MAX_SIDE, (
        f"entry.png is {width}x{height}, over the 1024x1024 gate"
    )
    assert os.path.getsize(DEST) <= MAX_BYTES, "entry.png exceeds 1 MiB"


if __name__ == "__main__":
    main()
