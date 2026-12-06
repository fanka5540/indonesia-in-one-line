"""Contest entry for "Indonesia in One Line".

One line promoting Indonesia to someone who has never been:
seventeen thousand islands, volcanoes, jungle, and rendang.
Writes the entry line to /output/entry.txt (UTF-8, newline-terminated).
"""

import os

LINE = "Indonesia is 17,000 islands of volcanoes, jungle and rendang so good it was voted the world's best dish — pick any horizon and it comes with breakfast."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
