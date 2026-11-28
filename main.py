#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun entry.

Writes one line to /output/entry.txt: the Moon's first reply after four
billion years of one-sided wishes. UTF-8, no trailing newline.
"""

import os
import stat

LINE = "Four billion years of wishes, howls, and 2 a.m. promises — and not one of you has ever wished me anything back. So no, I'm not making him text you."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
