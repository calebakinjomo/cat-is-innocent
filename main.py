"""One Image: The Cat Is Innocent.

Writes the entry image to /output/entry.png.

The picture: a grey cat sits perfectly upright, wide-eyed and blameless,
flour dusted on its whiskers, beside a tipped-over bag of flour with a
trail of white pawprints leading from the spill straight to its paws.
The cat denies everything. The pawprints disagree.

The image is shipped in this repository as entry.png and copied out
byte-for-byte, so every run produces an identical file.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")


MAX_BYTES = 1_048_576  # gate: at most 1 MiB


def main():
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    # Fail loudly instead of silently handing the gate a bad file.
    with open(DEST, "rb") as f:
        head = f.read(8)
    assert head == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    assert os.path.getsize(DEST) <= MAX_BYTES, "entry.png exceeds 1 MiB"


if __name__ == "__main__":
    main()
