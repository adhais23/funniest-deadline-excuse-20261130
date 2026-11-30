"""The Funniest Deadline Excuse — make.fun entry.

Writes one line to /output/entry.txt: the funniest excuse a human gives
for missing a deadline. Deterministic, stdlib only, no network. Refuses
to write (exit non-zero) if the line would fail the gate: UTF-8 text,
1 to 120 characters, not only whitespace, single line.

Grader note: /output is a mount owned by root, not by the program user
(uid 65534), so the program must never chmod /output itself — that raises
PermissionError and the run exits 1. It only creates files inside /output;
a file it creates itself is already readable (0644 under umask 022), and
its chmod is best-effort only.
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
    # /output already exists in the grader (empty, writable, mode 0777);
    # mkdir is a no-op there and only helps a plain local run. Never
    # chmod the directory itself: it is owned by root, chmod raises
    # PermissionError for the program user and the run exits 1.
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(data)
    try:
        os.chmod(OUTPUT, 0o644)
    except OSError:
        pass  # default mode under umask 022 is already 0644; never fail the run over it
    # Read back what was written and re-check the gate on the file itself.
    written = OUTPUT.read_bytes().decode("utf-8")
    if written != ENTRY or not 1 <= len(written) <= 120:
        print("gate fail: read-back does not match the validated entry", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT} ({len(ENTRY)} chars, read-back verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
