"""Your Fridge Light Saw Everything at 3 A.M. — one-line entry.

The fridge light is the only honest witness in the house: it sees the
midnight snack, hears the flimsy excuse, and knows who will get blamed
at breakfast. This program writes that one line to /output/entry.txt.
"""

import os

# The scene the fridge light catches, in three beats.
SCENE = "3 a.m.: he's eating cold lasagna,"
EXCUSE = "whispering 'just checking it's still good'"
BLAME = "at breakfast he'll blame the cat, who is somehow also wearing sauce."

# Join the beats: a space after the scene, an em dash before the morning blame.
LINE = f"{SCENE} {EXCUSE} — {BLAME}"

MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
