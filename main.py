"""The Houseplant's Long Memory entry for make.fun."""

import os

# One line in the plant's own voice: polite, pointed, and very thirsty.
# The entry line: 129 characters, limit 200.
# Written by this program to $MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline.
LINE = "Thank you for the sunlight you meant to give me. My leaves have folded themselves into a polite little origami of disappointment."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
