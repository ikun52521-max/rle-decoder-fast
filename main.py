#!/usr/bin/env python3
"""Fast run-length decoder: reads the one /input/<id>.in file, writes
/output/<id>.out with each letter repeated its count times, plus a newline.
Input pairs are a lowercase letter followed by a positive decimal count.
"""

import os
from glob import glob


def decode(data: bytes) -> bytes:
    """Expand letter/count pairs in one pass over the raw bytes.

    The first count digit is taken unconditionally (every pair has one),
    further digits fold in only while they last, and each run is a single
    bytes multiplication appended to a list joined once at the end.
    Locally this beat a regex findall version and a per-character loop on
    100k-pair inputs.
    """
    out = []
    append = out.append
    i = 0
    end = len(data) - 1  # trailing newline is not a pair
    while i < end:
        letter = data[i:i + 1]
        count = data[i + 1] - 48
        i += 2
        while i < end and 48 <= data[i] <= 57:
            count = count * 10 + data[i] - 48
            i += 1
        append(letter * count)
    return b"".join(out)


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    src = glob(os.path.join(in_dir, "*.in"))[0]
    stem = os.path.basename(src)[:-3]
    with open(src, "rb") as fh:
        data = fh.read()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "wb") as fh:
        fh.write(decode(data) + b"\n")


if __name__ == "__main__":
    main()
