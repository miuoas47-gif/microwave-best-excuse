#!/usr/bin/env python3
"""The Microwave's Best Excuse.

A microwave defends itself: why the food is still cold after two minutes.
Writes one funny line, first person as the microwave, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic, stdlib only, no network, no arguments.
"""

import os
import stat

LINE = (
    "Your food is still cold because I spent the full two minutes "
    "rehearsing my beep \u2014 heating was never in the script."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
