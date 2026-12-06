"""Contest entry for "Indonesia in One Line".

One line promoting Indonesia to someone who has never been:
seventeen thousand islands where strangers feed you rendang before asking your name.
Writes the entry line to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

LINE = "Seventeen thousand islands, and on every one of them someone will wave you in out of the rain, sit you down, and feed you rendang before they ask your name."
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
