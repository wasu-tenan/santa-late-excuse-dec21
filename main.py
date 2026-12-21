"""Write Santa's excuse for a late Christmas delivery.

The entry is one sentence Santa might actually say at the door: the
elves unionized mid-shift, and the parcel only moved once he signed.
It is written to entry.txt inside the directory named by the
MAKEFUN_OUTPUT_DIR environment variable, falling back to /output.
"""

import os
from pathlib import Path

# Six candidates were compared pairwise; this line won on density:
# a time (11:47), a demand (dental), a count (2,000 trains), a pen.
EXCUSE = (
    "Your parcel's late: the elves unionized at 11:47, demanded dental, "
    "and hid all 2,000 toy trains until I signed in glitter pen."
)

ENTRY_FILENAME = "entry.txt"


def output_directory():
    """Return where entry.txt belongs: MAKEFUN_OUTPUT_DIR or /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def write_entry(directory):
    """Create the output directory if needed and write the excuse."""
    directory.mkdir(parents=True, exist_ok=True)
    entry_path = directory / ENTRY_FILENAME
    entry_path.write_text(EXCUSE + "\n", encoding="utf-8")
    return entry_path


def check_line(line):
    """Guard the contest limit: one line, at most 140 characters."""
    assert "\n" not in line
    assert 1 <= len(line) <= 140, len(line)
    return line


def main():
    check_line(EXCUSE)
    write_entry(output_directory())


if __name__ == "__main__":
    main()
