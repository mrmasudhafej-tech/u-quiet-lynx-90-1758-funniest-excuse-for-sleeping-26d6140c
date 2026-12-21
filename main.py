#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty."""

import os
from pathlib import Path

LINE = "My alarm went off, but I was dreaming I was the alarm, so I stayed quiet to avoid waking the real me up again."


def resolve_output_path() -> Path:
    """Resolve the output path from the environment, with a local fallback."""
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return Path(entry_output)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def write_entry(path=None) -> Path:
    """Write LINE plus a trailing newline to path (or the resolved path)."""
    target = Path(path) if path is not None else resolve_output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
