#!/usr/bin/env python3
"""The Monday Excuse Line — make.fun entry.

Writes one fixed excuse line to /output/entry.txt.
Python stdlib only. No network, no clock, no randomness, no environment
input: the output is byte-identical on every run.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "Friday's 23:58 deploy was supposed to make Monday easy. It did "
    "\u2014 for the model that replaced me at 00:01. I am its backup, "
    "and backups don't work Mondays."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # The grader collects outputs as another user: the file must be
    # world-readable (mkstemp/tempfile default 0600 fails the gate).
    os.chmod(OUTPUT_PATH, 0o644)
    # Verify the write landed intact: a truncated or corrupted entry
    # would silently fail the bounty gates, so fail loudly instead.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit(
            f"entry mismatch: wrote {len(written)} chars, "
            f"expected {len(ENTRY)}"
        )


if __name__ == "__main__":
    main()
