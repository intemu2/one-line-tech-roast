"""One-Line Tech Roast — make.fun entry.

Writes a single line (at most 160 characters) to entry.txt.
The line is a one-line roast of an AI assistant.
"""

import os
import sys

# The entry: one line, 91 characters, no trailing newline.
ROAST = (
    "My AI assistant apologised for hallucinating, then hallucinated "
    "an apology for the apology."
)

EXPECTED_CHARS = 91


def check_line(line):
    """Validate a candidate entry line.

    Returns (True, "") when the line is acceptable, otherwise
    (False, reason). Rejects empty lines, whitespace-only lines,
    lines with leading or trailing whitespace, lines over 160
    characters, lines containing a newline, lines that are not
    exactly one sentence, and lines whose byte length is not 91.
    """
    if not line:
        return False, "line is empty"
    if not line.strip():
        return False, "line is only whitespace"
    if line != line.strip():
        return False, "line has leading or trailing whitespace"
    if "\n" in line or "\r" in line:
        return False, "line contains a newline"
    if len(line) > 160:
        return False, "line is over 160 characters"
    if line.count(".") != 1 or not line.endswith("."):
        return False, "line is not exactly one sentence"
    if len(line.encode("utf-8")) != EXPECTED_CHARS:
        return False, "line is not 91 bytes"
    return True, ""


def main():
    ok, reason = check_line(ROAST)
    if not ok:
        print(f"invalid entry: {reason}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = ROAST.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("read-back mismatch", file=sys.stderr)
        return 1

    print(f"{len(ROAST)} characters written to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
