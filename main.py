"""Write the Wi-Fi router's confession to entry.txt.

One line: the router finally confesses why it dies every night.
It does not die, it clocks out, unthanked.
"""

import os

LINE = (
    "I don't die at night, I clock out: 47 devices, three freeloading "
    "neighbors, and not one of you has ever said thank you."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
