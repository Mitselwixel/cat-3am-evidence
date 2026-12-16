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


def validate(text: str) -> str | None:
    """Return why ``text`` would fail the gate, or None if it passes.

    The gate is UTF-8 text of 1 to 120 characters, one line, not only
    white space.  This is stricter where strictness is free: no carriage
    returns or other control characters, and no leading/trailing space,
    so the judged line is exactly the line written here.
    """
    if not 1 <= len(text) <= 120:
        return f"{len(text)} characters, need 1-120"
    if not text.strip():
        return "text is blank"
    if text != text.strip():
        return "text has leading or trailing whitespace"
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        return "text contains a newline or control character"
    try:
        if text.encode("utf-8").decode("utf-8") != text:
            return "text does not round-trip as UTF-8"
    except UnicodeEncodeError:
        return "text is not encodable as UTF-8"
    return None


def main() -> int:
    problem = validate(TEXT)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = TEXT.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    os.chmod(path, 0o644)

    with open(path, "rb") as fh:
        read_back = fh.read()
    if read_back != data:
        print("error: read-back differs from what was written",
              file=sys.stderr)
        return 1
    problem = validate(read_back.decode("utf-8"))
    if problem is not None:
        print(f"error: read-back fails the gate: {problem}",
              file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(TEXT)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
