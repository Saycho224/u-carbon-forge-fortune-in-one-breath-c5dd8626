"""Fortune in One Breath — writes the entry line to /output/entry.txt.

Reads entry.txt next to this script, copies it to the output directory
given by MAKEFUN_OUTPUT_DIR (default /output), and verifies the copied
file's size matches the source.
"""

import hashlib
import os
import shutil

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    with open(SOURCE, "rb") as f:
        data = f.read()
    if not 1 <= len(data.decode("utf-8")) <= 80:
        raise SystemExit("entry must be 1-80 characters")
    if not data.decode("utf-8").strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    if os.path.getsize(OUTPUT) != len(data):
        raise SystemExit("output size mismatch")
    with open(OUTPUT, "rb") as f:
        copied = f.read()
    if hashlib.sha256(copied).hexdigest() != hashlib.sha256(data).hexdigest():
        raise SystemExit("output sha256 mismatch")


if __name__ == "__main__":
    main()
