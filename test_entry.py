# SPDX-License-Identifier: MIT
"""Gate checks for the entry: run main.py twice, verify the output."""

import hashlib
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def run_once(out_dir: str) -> bytes:
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
    subprocess.run(
        [sys.executable, "-P", "-s", os.path.join(HERE, "main.py")],
        check=True,
        env=env,
        capture_output=True,
        text=True,
    )
    with open(os.path.join(out_dir, "entry.png"), "rb") as fh:
        return fh.read()


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        first = run_once(os.path.join(tmp, "a"))
        second = run_once(os.path.join(tmp, "b"))

    assert first == second, "two runs must produce identical bytes"
    assert len(first) <= 1_048_576, f"over 1 MiB gate: {len(first)} bytes"
    assert first[:2] == b"\xff\xd8" and first[-2:] == b"\xff\xd9", "not whole JPEG"

    sys.path.insert(0, HERE)
    from main import jpeg_dimensions

    assert jpeg_dimensions(first) == (1024, 1024), jpeg_dimensions(first)
    print(
        f"PASS entry.png {len(first)} bytes 1024x1024 "
        f"sha256={hashlib.sha256(first).hexdigest()[:16]} deterministic"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
