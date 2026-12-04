#!/usr/bin/env python3
"""Fulfil program/v1 by copying the bundled PNG to /output/entry.png.

The image is prepared in advance; this entry point creates the destination
directory when needed and copies the bundled bytes using the standard library.
"""

from pathlib import Path
from shutil import copyfile


SOURCE_FILENAME = "entry.png"
OUTPUT_DIRECTORY = Path("/output")
OUTPUT_FILENAME = "entry.png"


def main():
    source = Path(__file__).resolve().with_name(SOURCE_FILENAME)
    destination = OUTPUT_DIRECTORY / OUTPUT_FILENAME
    destination.parent.mkdir(parents=True, exist_ok=True)
    copyfile(source, destination)


if __name__ == "__main__":
    main()
