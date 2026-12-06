#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one single-sentence prediction about what AI does to a specific
kind of work by 2027 to /output/entry.txt.

The line is a roast of the junior developer's future: once models write
every pull request, the human left in the loop is the one stamping
"looks good to me" on code that appeared at 3 a.m. — a real ritual of
modern software work, pinned to one job, landing in a single beat.

The output is fully deterministic: the exact bytes are pinned below and
verified (sha256 + byte count) before anything is printed.
"""

import hashlib
import os
import sys

# The entry: one sentence, 110 characters, plain ASCII.
LINE = "By 2027, junior developers will exist only to type 'looks good to me' on pull requests a model wrote at 3 a.m."

# Pinned expected output, verified before the program prints anything.
EXPECTED_SHA256 = "e1b10f6a74db5fe94134630611101d30afb0063faefc7eec3c8bc0e715565e67"
EXPECTED_BYTES = 110
EXPECTED_CHARS = 110

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    data = LINE.encode("utf-8")

    # Gate the entry ourselves before writing: 1-140 chars, not blank,
    # a single sentence (exactly one sentence-ending period, at the end).
    if not 1 <= len(LINE) <= 140:
        print(f"entry length {len(LINE)} outside 1-140 characters", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    # A sentence ends with ". " or at the end of the line; abbreviations
    # like "a.m." hold periods but no period-space, so they are not a
    # second sentence. Exactly one sentence: no ". " inside, ends with ".".
    if ". " in LINE or not LINE.endswith("."):
        print("entry is not exactly one sentence", file=sys.stderr)
        return 1

    # Verify the pinned output before writing it anywhere.
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"sha256 mismatch: got {digest}, expected {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    if len(data) != EXPECTED_BYTES:
        print(f"byte count mismatch: got {len(data)}, expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)

    # Read it back and confirm what landed on disk matches the pin.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        print("written file does not match pinned sha256", file=sys.stderr)
        return 1

    print(LINE)
    print(f"wrote {OUTPUT_PATH}: {len(written)} bytes, sha256 {EXPECTED_SHA256}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
