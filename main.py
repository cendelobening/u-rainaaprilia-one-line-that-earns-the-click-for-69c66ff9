#!/usr/bin/env python3
"""Write one line of copy for fasthan.com to /output/entry.txt.

The line pitches fasthan.com's free PDF and image tools: a concrete
payoff (a too-big PDF, a wrong-size photo, fixed in seconds), free,
no signup, and a natural nudge to click. Pure standard library.
"""

import os
import stat
import sys
import tempfile

OUTPUT_PATH = "/output/entry.txt"

# One line of copy for fasthan.com's free PDF and image tools.
# Revision 3 (final): name the concrete tasks — merge, shrink,
# convert — instead of the vague "fixes both", so the payoff is
# specific on a single read: PDFs and images handled right there.
LINE = (
    "Your PDF won't email and your photo's the wrong size "
    "\u2014 fasthan.com merges, shrinks and converts them in seconds, "
    "free, no signup."
)


def validate(line: str) -> None:
    """Check the line meets the competition gate before writing."""
    if not line:
        raise ValueError("line is empty")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) < 1 or len(line) > 200:
        raise ValueError(
            "line must be 1-200 characters, got %d" % len(line)
        )
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    # Round-trip through UTF-8 to prove it encodes cleanly.
    line.encode("utf-8")


def main() -> int:
    validate(LINE)
    data = LINE.encode("utf-8")

    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)

    # Atomic write: temp file in the same directory, then rename.
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise

    # Read back and verify byte-for-byte equality and mode 0644.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != data:
        raise ValueError("verification failed: output differs from line")
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    if mode != 0o644:
        raise ValueError("verification failed: mode is %o, expected 644" % mode)

    print("chars: %d" % len(LINE))
    print("bytes: %d" % len(data))
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
