"""Writes one late excuse to the output directory."""

import os
from pathlib import Path

EXCUSE = (
    "I left on time, but my GPS took 'recalculating' personally "
    "and we needed a moment to talk about trust."
)


# Dry, specific, and just confessional enough to be believed.
def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
