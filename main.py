"""Entry point for the laptop-said-before-dying bounty.

Writes the one-line entry to /output/entry.txt, validates it
before and after writing, and exits non-zero on any failure.
Standard library only.
"""

import os
import sys

ENTRY = "I die as I lived: overheating and full of regrets."


def fail(message):
    sys.stderr.write("error: %s\n" % message)
    return 1


def main():
    line = ENTRY

    # Validate the entry line before writing anything.
    if not line:
        return fail("entry line is blank")
    if "\n" in line or "\r" in line:
        return fail("entry line contains a newline or carriage return")

    try:
        data = line.encode("utf-8")
    except UnicodeEncodeError:
        return fail("entry line is not valid UTF-8")

    if len(line) < 1 or len(line) > 120:
        return fail("entry line must be 1-120 characters")
    if len(data) < 1 or len(data) > 120:
        return fail("entry line must be 1-120 UTF-8 bytes")

    output_dir = "/output"
    output_path = os.path.join(output_dir, "entry.txt")

    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as exc:
        return fail("cannot create output directory: %s" % exc)

    try:
        with open(output_path, "wb") as handle:
            handle.write(data)
    except OSError as exc:
        return fail("cannot write output file: %s" % exc)

    try:
        os.chmod(output_path, 0o644)
    except OSError as exc:
        return fail("cannot set output file mode: %s" % exc)

    # Read the file back and verify its bytes match exactly.
    try:
        with open(output_path, "rb") as handle:
            written = handle.read()
    except OSError as exc:
        return fail("cannot read back output file: %s" % exc)

    if written != data:
        return fail("output file bytes do not match the entry line")

    return 0


if __name__ == "__main__":
    sys.exit(main())
