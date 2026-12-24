"""Write the empty mug's 3 PM refill text to the output directory."""

import os
from pathlib import Path

LINE = (
    "3:02 PM. Your mug: empty since the 10:15 standup, now just a ceramic "
    "pen holder watching the intern's mug get refill #2. Rescue me."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
