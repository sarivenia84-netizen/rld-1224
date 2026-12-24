"""Speed entry: fastest run-length decoder in Python 3.

Competition: u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8

Reads the single file in $MAKEFUN_INPUT_DIR (fallback /input) in binary,
decodes one line of pairs (lowercase a-z letter + decimal count, 1..7
digits, one trailing LF), and writes the expansion -- each letter repeated
its count, in pair order, plus exactly one LF -- to $MAKEFUN_OUTPUT_DIR
(fallback /output) under the input's name with a trailing ".in" replaced
by ".out" (name unchanged if it does not end with ".in"). Only `os` is
imported.
"""

import os

# translate table: lowercase a-z -> space, every other byte -> identity
_TO_SPACE = bytes(0x20 if 0x61 <= i <= 0x7A else i for i in range(256))


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    (name,) = os.listdir(indir)
    with open(os.path.join(indir, name), "rb") as f:
        raw = f.read()

    # letters in pair order: delete every digit byte (trailing LF is
    # harmless -- zip below stops at the shorter sequence)
    letters = raw.translate(None, delete=b"0123456789")
    # counts in pair order: letters -> space, then split on whitespace
    counts = raw.translate(_TO_SPACE).split()

    parts = []
    append = parts.append  # hot: bound method, no attribute lookup per pair
    single = tuple(bytes((i,)) for i in range(256))  # 1-byte bytes per code point
    to_int = int
    for ch, n in zip(letters, counts):
        append(single[ch] * to_int(n))
    out = b"".join(parts) + b"\n"

    out_name = name[:-3] + ".out" if name.endswith(".in") else name
    with open(os.path.join(outdir, out_name), "wb") as f:
        f.write(out)


if __name__ == "__main__":
    main()
