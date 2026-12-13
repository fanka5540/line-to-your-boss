"""Contest entry for "One Line to Your Boss You'd Never Send".

Writes the one line to /output/entry.txt. This version names the exact
moment: bathroom breaks tracked on a spreadsheet, then the boss wondering
why morale is down.
"""

import os

# Entry text (chosen from three candidates; see round notes).
LINE = "You tracked my bathroom breaks on a spreadsheet, then wondered why morale is down — morale is in stall two, taking its legally protected fifteen minutes."
OUTPUT_PATH = "/output/entry.txt"

assert 1 <= len(LINE) <= 200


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
