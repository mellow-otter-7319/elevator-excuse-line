#!/usr/bin/env python3
"""Write the elevator's one-line excuse to the entry output file.

Deterministic and offline; standard library only.
"""

from pathlib import Path

LINE = (
    "I didn't break down — Floor 6 said 'we need to talk,' "
    "so I'm hiding between floors until it cools off."
)


def main() -> None:
    for directory in (Path("/output"), Path("output")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
