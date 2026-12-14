# SPDX-License-Identifier: MIT
"""Write one voice-note transcription gone wrong to entry.txt.

The joke is a speech-to-text slip: a mundane reminder about
getting the kitchen ready for dinner comes back as an alarming
instruction to clear it like a forest. One line, under the
160-character limit, written to MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = "Don't forget to deforest the kitchen for dinner tonight."


def write_entry(output_dir: str) -> str:
    # Guard the competition limit before writing anything.
    assert len(LINE) <= 160, "entry line exceeds 160 characters"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    return path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir)


if __name__ == "__main__":
    main()
