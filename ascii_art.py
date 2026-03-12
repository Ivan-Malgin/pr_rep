#!/usr/bin/env python3

import sys


FONT = {
    "A": [
        "  #  ",
        " # # ",
        "#####",
        "#   #",
        "#   #",
    ],
    "B": [
        "#### ",
        "#   #",
        "#### ",
        "#   #",
        "#### ",
    ],
    "C": [
        " ####",
        "#    ",
        "#    ",
        "#    ",
        " ####",
    ],
    "D": [
        "#### ",
        "#   #",
        "#   #",
        "#   #",
        "#### ",
    ],
    "E": [
        "#####",
        "#    ",
        "#####",
        "#    ",
        "#####",
    ],
    "H": [
        "#   #",
        "#   #",
        "#####",
        "#   #",
        "#   #",
    ],
    "L": [
        "#    ",
        "#    ",
        "#    ",
        "#    ",
        "#####",
    ],
    "O": [
        " ### ",
        "#   #",
        "#   #",
        "#   #",
        " ### ",
    ],
    "R": [
        "#### ",
        "#   #",
        "#### ",
        "# #  ",
        "#  # ",
    ],
    "W": [
        "#   #",
        "#   #",
        "# # #",
        "## ##",
        "#   #",
    ],
    "D": [
        "#### ",
        "#   #",
        "#   #",
        "#   #",
        "#### ",
    ],
    " ": [
        "   ",
        "   ",
        "   ",
        "   ",
        "   ",
    ],
}


DEFAULT_CHAR = [
    "***",
    "* *",
    "* *",
    "* *",
    "***",
]


def render_text(text):
    text = text.upper()
    lines = [""] * 5

    for char in text:
        pattern = FONT.get(char, DEFAULT_CHAR)
        for i in range(5):
            # Add a space between characters for readability
            if lines[i]:
                lines[i] += "  "
            lines[i] += pattern[i]

    return "\n".join(lines)


def main(argv):
    if len(argv) < 2:
        print("Usage: python ascii_art.py \"Your text here\"")
        sys.exit(1)

    text = " ".join(argv[1:])
    art = render_text(text)
    print(art)


if __name__ == "__main__":
    main(sys.argv)

