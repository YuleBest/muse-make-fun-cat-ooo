#!/usr/bin/env python3
"""Entry for make.fun's "Cat's Out-of-Office" bounty.

Writes one line to /output/entry.txt: the out-of-office auto-reply a cat
sets up while its owner is on vacation. The joke stacks three feline
truths -- the cat promotes itself the moment the human leaves, it sits
in the inbox because sitting in things is the job, and anything slid
under the door gets knocked to the floor, in order received, like a
proper queue.
"""

import os

LINE = (
    "Out of office: my human is on vacation, so I'm management now and "
    "will be sitting in this inbox. Urgent matters: slide them under the "
    "door with tuna; I'll knock them to the floor in order received."
)


def main() -> None:
    # The gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), len(LINE)
    assert "\n" not in LINE, "the auto-reply must stay a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
