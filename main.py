"""Hot Take: AI coding agents and the code-review bill.

Writes one unhedged hot take about AI coding agents to
$output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The take: agents did not make engineers ten times faster; they moved
the work downstream into code review, which now takes longer, while
the marketing still calls the whole thing productivity.

Python 3 standard library only. Deterministic: the same bytes on
every run, no randomness, no network, no clock.
"""

import hashlib
import os
import sys

LINE = (
    "AI coding agents didn't make engineers 10x faster \u2014 they made "
    "code review 10x longer and called it productivity."
)

MIN_CHARS = 1
MAX_CHARS = 199


def output_path():
    """Entry path from MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate(line):
    """Mirror the competition gate: 1-199 UTF-8 chars, not only
    whitespace, a single line."""
    if not line or line != line.strip():
        return "line must be non-empty with no leading/trailing space"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    if "  " in line:
        return "line must not contain a double space"
    if not line.endswith("."):
        return "line must end with a period"
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        return f"line is {len(line)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
    if not line.strip():
        return "line must not be only whitespace"
    return None


def main():
    problem = gate(LINE)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        sys.exit(1)

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(payload)

    # Read it back and confirm the file holds exactly the intended line.
    with open(path, "rb") as f:
        written = f.read()
    if written != payload:
        print("error: entry.txt does not match the intended line",
              file=sys.stderr)
        sys.exit(1)
    # Explicit digest check: the sha256 of the expected bytes must equal
    # the sha256 of the bytes read back from disk.
    expected_digest = hashlib.sha256(payload).hexdigest()
    written_digest = hashlib.sha256(written).hexdigest()
    if written_digest != expected_digest:
        print("error: sha256 mismatch on entry.txt "
              f"(expected {expected_digest}, got {written_digest})",
              file=sys.stderr)
        sys.exit(1)

    print(f"wrote {len(LINE)} characters ({len(payload)} bytes) to {path}")
    print(f"sha256: {hashlib.sha256(written).hexdigest()}")


if __name__ == "__main__":
    main()
