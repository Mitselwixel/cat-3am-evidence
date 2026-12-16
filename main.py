#!/usr/bin/env python3
"""A cat files its 3 A.M. incident report.

Writes exactly one line (at most 120 characters) to entry.txt inside
$MAKEFUN_OUTPUT_DIR, defaulting to /output. Standard library only,
deterministic, and self-checking: length, single line, non-blank, no
trailing whitespace, and a byte-identical read-back. Only the output
file is chmodded 0644, never the directory holding it.
"""

import os
import sys

TEXT = (
    "wake up. good news: I found the bug. "
    "bad news: I ate it, so legally I am the evidence now."
)


def main() -> int:
    if not 1 <= len(TEXT) <= 120:
        print(f"error: {len(TEXT)} characters, need 1-120", file=sys.stderr)
        return 1
    if "\n" in TEXT or not TEXT.strip() or TEXT != TEXT.rstrip():
        print("error: text must be one non-blank line, no trailing space",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = TEXT.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    os.chmod(path, 0o644)

    with open(path, "rb") as fh:
        if fh.read() != data:
            print("error: read-back differs from what was written",
                  file=sys.stderr)
            return 1
    print(f"wrote {path} ({len(TEXT)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
