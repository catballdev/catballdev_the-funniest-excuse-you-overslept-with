"""Write the make.fun oversleeping-excuse entry from line.txt to entry.txt deterministically."""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when set and non-empty, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt verbatim to entry.txt in MAKEFUN_OUTPUT_DIR (or /output)."""
    # Resolve line.txt relative to this script so invocation works from any cwd.
    line_path = Path(__file__).resolve().parent / "line.txt"

    # Resolve and create the output directory before writing entry.txt.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write exact UTF-8 bytes verbatim and enforce world-readable 0644 mode.
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(line_path.read_bytes())
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
