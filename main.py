"""Write one short make.fun entry text to the output directory."""

import os
import sys
from pathlib import Path

TEXT = "At 3 a.m. the export lands: 900,000 rows, ids shuffled, three copies of id 7. By 3:01 there are 899,997 rows in ascending order, and the id 7 that remains still wears its original timestamp."


def output_directory() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    destination = Path(output_directory())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
