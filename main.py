"""Contest entry for "One Line to Your Boss You'd Never Send".

Writes the one line to /output/entry.txt. This version names the exact
moment: the boss asked ChatGPT to write his apology and CC'd the prompt —
"make it sound sincere but admit nothing."
"""

import os

# Entry text (chosen from three candidates; see round notes).
LINE = "You asked ChatGPT to write your apology and CC'd me on the prompt — 'make it sound sincere but admit nothing' was the most honest thing you've sent all year."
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
