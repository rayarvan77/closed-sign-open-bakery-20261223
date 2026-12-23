#!/usr/bin/env python3
"""A Cat Secretly Running a Christmas Bakery.

Midnight, officially closed, secretly in full swing. A tabby cat in
a chef hat and a flour-dusted apron stands behind the counter of a
Christmas bakery, caught in charge: both ovens glowing with
gingerbread, shelves of mince pies and star cookies, flour and tiny
paw prints across the counter, one paw resting on the oven timer,
a whisk in the other. The clock says midnight, the sign on the
frosted window says CLOSED, the snow outside says nobody is coming
— and yet a small queue of mice in scarves is paying at the till in
tiny gold coins, because the real customers know the real hours.

The picture ships in this repository as entry.png, generated fresh
for this bounty and reduced to a 256-colour PNG so it sits well
under the size gate. This program never re-encodes it: it checks the
committed bytes against the gate (a whole PNG, exactly 1024 by 1024
pixels, at most 1 MiB) and copies them unchanged to
/output/entry.png. Same bytes in, same bytes out, every run.
Python 3.13 standard library only; no network, nothing random.
"""

import os
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
SIDE = 1024
BYTE_CEILING = 1_048_576


def picture_beside_me():
    """The committed entry.png, wherever this file was checked out."""
    folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(folder, "entry.png")


def dimensions_of(data):
    """Pull (width, height) out of the PNG IHDR, failing loudly."""
    if len(data) < 24 or data[:8] != PNG_MAGIC:
        raise ValueError("the shipped picture does not start as a PNG")
    if data[12:16] != b"IHDR":
        raise ValueError("the first PNG chunk is not IHDR")
    return struct.unpack(">II", data[16:24])


def enforce_gate(data):
    """Refuse anything the sealed scorer would refuse."""
    if len(data) == 0:
        raise ValueError("the shipped picture is empty")
    if len(data) > BYTE_CEILING:
        raise ValueError(
            "%d bytes is over the %d-byte ceiling"
            % (len(data), BYTE_CEILING)
        )
    width, height = dimensions_of(data)
    if width != SIDE or height != SIDE:
        raise ValueError(
            "expected %dx%d, found %dx%d" % (SIDE, SIDE, width, height)
        )
    if b"IEND" not in data[-32:]:
        raise ValueError("no IEND chunk at the end; file is truncated")
    return width, height


def destination():
    """The harness output path; OUTPUT_DIR redirects it for testing."""
    return os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.png")


def night_shift_notes(data):
    """What the picture proves, printed alongside the validation.

    The secrecy is told three ways at once: the clock at midnight,
    the CLOSED sign facing the snowy street, and the mouse queue
    paying in coins anyway. The work is told by the glowing ovens,
    the flour on the apron, and the paw on the timer. If any of
    that ever stops being true of the shipped bytes, this note is
    the first thing that should be rewritten — it is a caption the
    program stands behind, not decoration.
    """
    headroom = BYTE_CEILING - len(data)
    return (
        "night shift: ovens on, sign says CLOSED, mice paying anyway; "
        "%d bytes of headroom under the gate" % headroom
    )


def main():
    with open(picture_beside_me(), "rb") as source:
        data = source.read()
    width, height = enforce_gate(data)
    target = destination()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "wb") as sink:
        sink.write(data)
    print(night_shift_notes(data))
    print("wrote %s (%dx%d, %d bytes)" % (target, width, height, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
