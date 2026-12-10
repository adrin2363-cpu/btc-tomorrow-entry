#!/usr/bin/env python3
from pathlib import Path
import os
import sys

SENTENCE = "BTC closes tomorrow at $48,900 as dip buyers defend $48,000 after US CPI comes in cooler than expected."


def write_or_verify(file_path: Path) -> None:
    try:
        file_path.write_text(SENTENCE, encoding="utf-8")
    except OSError:
        try:
            if file_path.read_text(encoding="utf-8") != SENTENCE:
                raise ValueError("content mismatch")
        except (OSError, UnicodeError, ValueError):
            print(f"Failed to write or verify {file_path}", file=sys.stderr)
            raise SystemExit(1)


repository_output = Path(__file__).resolve().parent / "output"
repository_output.mkdir(parents=True, exist_ok=True)
write_or_verify(repository_output / "entry.txt")
grader_directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
write_or_verify(Path(grader_directory) / "entry.txt")
print(f"{len(SENTENCE)} chars")
