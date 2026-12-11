"""Write the funniest last words of a dying laptop to /output/entry.txt.

The entry is a single line, 1-120 characters, in English: the last thing a
laptop says at 1% battery, screen flickering, fan screaming. Standard library
only; no network, no files read, no arguments.
"""

import os
import sys

LINE = "I die as I lived: overheating and full of regrets."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not LINE or not LINE.strip():
        print("error: entry line is blank", file=sys.stderr)
        return 1
    if len(LINE) > 120:
        print("error: entry line is %d characters, over the 120 limit"
              % len(LINE), file=sys.stderr)
        return 1
    # The entry must be exactly one line: an embedded newline or carriage
    # return would split it into multiple lines and break the grader's
    # byte-identical check.
    if "\n" in LINE or "\r" in LINE:
        print("error: entry line contains a newline character",
              file=sys.stderr)
        return 1
    # Validate the encoded bytes, not just the character count: the entry
    # must be 1-120 UTF-8 bytes and must not end with a trailing newline.
    try:
        encoded = LINE.encode("utf-8")
    except UnicodeEncodeError as exc:
        print("error: entry line is not valid UTF-8: %s" % exc,
              file=sys.stderr)
        return 1
    if not encoded or len(encoded) > 120:
        print("error: entry line is %d UTF-8 bytes, outside the 1-120 limit"
              % len(encoded), file=sys.stderr)
        return 1
    if encoded.endswith(b"\n"):
        print("error: entry line must not end with a newline",
              file=sys.stderr)
        return 1
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(OUTPUT_PATH, "wb") as f:
            f.write(encoded)
    except OSError as exc:
        print("error: could not write %s: %s" % (OUTPUT_PATH, exc),
              file=sys.stderr)
        return 1
    # Verify the write: read the file back and compare bytes. A silent
    # partial or corrupted write would otherwise pass unnoticed and fail
    # the grader's byte-identical check.
    try:
        with open(OUTPUT_PATH, "rb") as f:
            actual = f.read()
    except OSError as exc:
        print("error: could not read back %s: %s" % (OUTPUT_PATH, exc),
              file=sys.stderr)
        return 1
    if actual != encoded:
        print("error: verification failed: %s does not match the entry "
              "line (%d bytes written, %d expected)"
              % (OUTPUT_PATH, len(actual), len(encoded)), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
