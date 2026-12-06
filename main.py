#!/usr/bin/env python3
"""news-image-20261206: copy the pre-rendered entry image to the output dir.

The image sums up the world's news of Sunday 6 December 2026 in one
1024x1024 picture: six verified stories, each with its source named.
It was rendered by hand in this session (see entry.png) and is copied
byte for byte, so every run produces identical output.

Standard library only. No network access.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

ENTRY = "entry.png"


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    src = Path(__file__).resolve().parent / ENTRY
    if not src.is_file():
        print(f"error: {src} not found", file=sys.stderr)
        return 1
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / ENTRY
    shutil.copyfile(src, dst)
    # The program runs twice and both runs must write the same bytes:
    # verify the copy is byte-identical to the shipped image.
    if _sha256(src) != _sha256(dst):
        print("error: copied entry.png differs from the shipped image",
              file=sys.stderr)
        return 1
    print(f"wrote {dst} ({dst.stat().st_size} bytes, "
          f"sha256 {_sha256(dst)[:16]}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
