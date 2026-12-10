#!/usr/bin/env python3
"""Your Mom's Most Repeated Line.

Writes one line -- the sentence my mom has repeated ten thousand times --
to entry.txt in the output directory.
"""

import os

LINE = "Pulang sebelum maghrib \u2014 kalau telat, ibu kunci pintu, tidur di luar sama nyamuk."


def main() -> None:
    # Enforce the competition gate before writing: one line, 1-200
    # characters, not only white space.
    if not (1 <= len(LINE) <= 200) or not LINE.strip() or "\n" in LINE:
        raise ValueError("entry line fails the 1-200 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR")
    if input_dir:
        # This entry needs no input data; the variable is honoured so a
        # harness that provides one does not change the behaviour.
        pass
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
