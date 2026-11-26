#!/usr/bin/env python3
"""One-Line Laugh-Off entry.

Writes exactly one funny line -- a cold-read joke, no setup notes,
no explanation -- to /output/entry.txt (or $OUTPUT_DIR/entry.txt).

Gate (kit RULES.txt): the file must be UTF-8 text of 1 to 200
characters, not only whitespace. This program enforces that range
and fails loudly if the line ever falls outside it.
"""

import os
import sys

# The entry, written fresh for this bounty. Twist in one sentence:
# a household machine performs a human work ritual (the morning
# stand-up) and turns the ritual back on its owner, listing the
# human as the blocker.
ENTRY = "My robot vacuum runs our morning stand-up now \u2014 yesterday it listed me as the blocker."

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    os.umask(0o022)

    line = ENTRY.strip()
    if "\n" in line or "\r" in line:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if not line.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        print(
            "error: entry is %d characters, outside the gate range "
            "%d-%d" % (len(line), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        # Only create it when it does not exist; never chmod a
        # grader-provided directory.
        os.makedirs(out_dir, mode=0o755, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    # The grader collects the output as another user: the file we
    # created must be world-readable.
    os.chmod(path, 0o644)

    # Verify what actually landed on disk: re-read the file and
    # confirm it holds exactly the validated line, so a partial
    # write or encoding slip fails here instead of at the gate.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        print("error: entry.txt on disk does not match the entry", file=sys.stderr)
        return 1
    if not MIN_CHARS <= len(written) <= MAX_CHARS:
        print(
            "error: entry.txt on disk is %d characters, outside the "
            "gate range %d-%d" % (len(written), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1

    print("wrote %s (%d characters)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
