"""Last Words at One Percent — make.fun entry.

Writes the single line a phone battery says at 1% before the screen
goes black, to MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. The entry is a fixed string: the battery as a witness
that kept the evidence — every 3 a.m. text typed, deleted, never sent —
and takes it with it as it dies. Concrete scene, twist in the final
short clause ("I'm taking the evidence with me — all of it."), one
plain line, no label or stage direction, no begging for a charger and
no obvious goodbye. The em dash is U+2014, written as an escape so the
source stays pure ASCII.
"""

import os

LINE = "I saw every 3 a.m. text you typed, deleted, and never sent. I'm taking the evidence with me \u2014 all of it."

assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
assert LINE.strip(), "entry must not be whitespace-only"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
