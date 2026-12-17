"""Deny Everything: The Golden Retriever Sofa Cushion Contest: copy the bundled image to /output/entry.png."""
# Caught on the sofa cushion, denying everything with that face.
import shutil
from pathlib import Path

MAX_BYTES = 1048576
IMAGE_NAME = "retriever.png"


def run():
    src = Path(__file__).resolve().parent / IMAGE_NAME
    n = src.stat().st_size
    if n == 0 or n > MAX_BYTES:
        raise ValueError(f"image must be 1..{MAX_BYTES} bytes, got {n}")
    dest = Path("/output/entry.png")
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
    except OSError:
        pass
    print(dest)


if __name__ == "__main__":
    run()
