#!/usr/bin/env python3
"""Entry program for make.fun competition u-shino-name-the-final-boss-bba81f6d.

Writes the boss name "The Loading Screen" to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), validates it against the competition gate
(UTF-8 text, 1-60 characters, not only whitespace), then verifies the
written file byte-for-byte (size + SHA-256) and fails loudly on mismatch.

Python 3 standard library only; no network access.
"""

import hashlib
import os
import sys

ENTRY = "The Loading Screen"
MIN_CHARS = 1
MAX_CHARS = 60
MIN_WORDS = 1
MAX_WORDS = 3


def fail(message):
    print("ERROR: " + message, file=sys.stderr)
    sys.exit(1)


def validate(entry):
    """Check the entry against the competition gate and the judge brief."""
    try:
        raw = entry.encode("utf-8")
    except UnicodeEncodeError as exc:
        fail("entry is not valid UTF-8: %s" % exc)
    if not (MIN_CHARS <= len(entry) <= MAX_CHARS):
        fail(
            "entry length %d chars outside gate range %d-%d"
            % (len(entry), MIN_CHARS, MAX_CHARS)
        )
    if not entry.strip():
        fail("entry is only whitespace")
    if entry != entry.strip():
        fail("entry has leading or trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in entry):
        fail("entry contains control characters")
    words = entry.split()
    if not (MIN_WORDS <= len(words) <= MAX_WORDS):
        fail(
            "entry has %d words, judge brief requires %d-%d"
            % (len(words), MIN_WORDS, MAX_WORDS)
        )
    return raw


def main():
    raw = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "wb") as handle:
        handle.write(raw)

    # Verify the written file byte-for-byte: size + SHA-256.
    with open(out_path, "rb") as handle:
        written = handle.read()
    if written != raw:
        fail(
            "verification failed: written bytes differ from entry "
            "(wrote %d bytes, expected %d)" % (len(written), len(raw))
        )
    digest = hashlib.sha256(written).hexdigest()
    expected = hashlib.sha256(raw).hexdigest()
    if digest != expected:
        fail(
            "verification failed: sha256 mismatch "
            "(file %s, expected %s)" % (digest, expected)
        )
    print("wrote %s (%d bytes, sha256 %s)" % (out_path, len(written), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
