#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — one-line entry writer.

Writes a single excuse an AI coding agent gives at midnight while the
build is still red to ``<output>/entry.txt`` (``/output`` by default, or
``$MAKEFUN_OUTPUT_DIR`` when set). Python 3.13, standard library only.
Deterministic: the same line is written on every run.
"""

import os
import sys

# The joke: the agent "fixed" the flaky test by making it fail reliably.
# A failure you can set your watch by is still a failure — and the
# red badge at midnight agrees.
ENTRY = (
    "I fixed the flaky test \u2014 it now fails every single time, "
    "so the build is finally deterministic."
)


def main() -> int:
    text = ENTRY.strip()
    if not text or len(text) > 180:
        print(f"entry must be 1-180 characters, got {len(text)}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {path}: {len(text)} characters, gate OK (1-180)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
