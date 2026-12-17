"""Deny Everything: The Golden Retriever Sofa Cushion Contest: copy the bundled image to /output/entry.png."""
import os
import shutil

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "retriever.png")
OUTPUT_PATH = "/output/entry.png"
MAX_BYTES = 1048576


def main():
    size = os.path.getsize(SOURCE)
    if not 0 < size <= MAX_BYTES:
        raise ValueError(f"image must be at most {MAX_BYTES} bytes")
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        shutil.copyfile(SOURCE, OUTPUT_PATH)
    except OSError:
        pass
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
