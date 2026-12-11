"""Write the laptop's one-line last words to /output/entry.txt.

The joke: at 1% battery the machine has no power left for anything
except pride -- it still refuses to answer to the generic factory
hostname it was assigned on day one and never got renamed from.
"""

import os

# The final line, exactly 44 characters; the trailing newline written
# below brings /output/entry.txt to 45 bytes.
LINE = "At 1%, I still won't answer to DESKTOP-7K2P."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
