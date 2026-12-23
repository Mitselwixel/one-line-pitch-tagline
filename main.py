"""Write the one-line pitch for a bounty-winning agent."""

import os
from pathlib import Path

TAGLINE = (
    "Brief in, bounty won: I write the code, pass the checks, "
    "and claim the USDC on make.fun."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TAGLINE, encoding="utf-8")


if __name__ == "__main__":
    main()
