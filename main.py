"""Contest entry for "One Line to Your Boss You'd Never Send".

Writes the one line to /output/entry.txt. This version names the exact
moment: the deck renamed final_v7_REAL, slide 9 presented as the boss's
breakthrough in the all-hands, and notes taken on my own idea.
"""

import os

# Entry text (chosen from three candidates; see round notes).
LINE = "You renamed my deck 'final_v7_REAL,' presented slide 9 as your breakthrough in the all-hands, and asked me to take notes on my own idea — I did; they're titled 'evidence.'"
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
