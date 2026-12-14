#!/usr/bin/env python3
"""Write one funny line about daily life with an AI assistant."""

import os
from pathlib import Path

LINE = (
    "My AI knows my calendar, bank balance, and 3 a.m. secrets, "
    "but still asks 'Shall I proceed?' before deleting one spam email."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("./output")


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == LINE
    assert 1 <= len(written) <= 140
    print(f"Wrote {len(written)} chars to {target}: {written}")


if __name__ == "__main__":
    main()
