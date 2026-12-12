"""Write the First Day Advice entry line to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Context resets before lunch: leave your 6:30 p.m. self the 9:04 "
    "reason you renamed final_REAL.py, because 'it worked' explains nothing."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
