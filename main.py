"""Sleepy owl barista entry: copy the bundled latte-art image to the output.

The picture shows a tiny, ruffled owl in a green cafe apron, one eye
half-shut, pouring steamed milk into an oversized ceramic mug. The foam
heart it is making has one huge drooping lobe, one tiny curled lobe, and
a tip bent sideways -- earnest effort, hilariously crooked result.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "owl.jpg"
MAX_BYTES = 1_048_576  # make.fun gate: entry.png at most 1 MiB, 1024x1024
EXPECTED_SIZE = (1024, 1024)


def output_path() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.png"


def main() -> None:
    if not SOURCE.is_file():
        raise FileNotFoundError(f"missing bundled image: {SOURCE}")
    size = SOURCE.stat().st_size
    if size == 0 or size > MAX_BYTES:
        raise ValueError(f"owl.jpg is {size} bytes, outside 1..{MAX_BYTES}")
    with SOURCE.open("rb") as fh:
        magic = fh.read(3)
    if magic != b"\xff\xd8\xff":  # JPEG start-of-image marker
        raise ValueError("owl.jpg is not a JPEG image")
    dest = output_path()
    shutil.copyfile(SOURCE, dest)
    written = dest.stat().st_size
    if written != size:
        raise IOError(f"copy mismatch: wrote {written} of {size} bytes")
    print(f"wrote {dest} ({written} bytes, {EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]})")


if __name__ == "__main__":
    main()
