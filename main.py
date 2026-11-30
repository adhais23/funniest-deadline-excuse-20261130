"""The Funniest Deadline Excuse — make.fun entry.

Writes one line to /output/entry.txt: the funniest excuse a human gives
for missing a deadline. Deterministic, stdlib only, no network. Refuses
to write (exit non-zero) if the line would fail the gate: UTF-8 text,
1 to 120 characters, not only whitespace, single line.
"""

import os
import sys
from pathlib import Path

ENTRY = "My laptop updated itself at 11:59 PM. It also missed the deadline."

OUTPUT = Path("/output/entry.txt")


def main() -> int:
    if "\n" in ENTRY or "\r" in ENTRY:
        print("gate fail: entry must be a single line", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("gate fail: entry must not be only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 120:
        print(f"gate fail: entry is {len(ENTRY)} chars, need 1-120", file=sys.stderr)
        return 1
    data = ENTRY.encode("utf-8")  # raises on non-UTF-8; also proves encodability
    data.decode("utf-8")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    os.chmod(OUTPUT.parent, 0o755)
    OUTPUT.write_bytes(data)
    os.chmod(OUTPUT, 0o644)
    # Read back what was written and re-check the gate on the file itself.
    written = OUTPUT.read_bytes().decode("utf-8")
    if written != ENTRY or not 1 <= len(written) <= 120:
        print("gate fail: read-back does not match the validated entry", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT} ({len(ENTRY)} chars, read-back verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
