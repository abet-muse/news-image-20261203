#!/usr/bin/env python3
"""THE WORLD IN ONE DAY - entry program for make.fun news-image-20261203.

The finished front-page image ships in this repository as ``entry.png``
(1024x1024, 160,521 bytes). It was rendered once, at build time, from the
world news of Thursday, 3 December 2026; every headline and summary is
printed on the image itself.

This program is deliberately the simplest thing that can work on the
grader: it uses nothing but the Python standard library, reads the
bundled ``entry.png`` that sits next to this file, and writes those
exact bytes to ``$MAKEFUN_OUTPUT_DIR/entry.png`` (default ``/output``).
No network, no clock, no randomness - the output is byte-identical to
the bundled image on every run.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.png")

    with open(SOURCE, "rb") as fh:
        data = fh.read()

    # Write to a fresh file in the output directory. The grader mounts
    # the repository read-only and hands us an empty, writable output
    # directory, so there is nothing to clean up and nothing to rename.
    with open(target, "wb") as fh:
        fh.write(data)

    # The grader reads /output back as a different user than the one
    # running this program, so pin the file to world-readable 0644
    # regardless of the ambient umask in the sandbox.
    os.chmod(target, 0o644)

    return 0


if __name__ == "__main__":
    sys.exit(main())
