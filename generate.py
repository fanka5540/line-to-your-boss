"""Contest entry for "One Line to Your Boss You'd Never Send".

Writes the one line to /output/entry.txt. This version names the exact
moment: a raise called 'bad timing' in March, April, and June, and a
boat named Timing bought right after.
"""

import os

# Entry text (chosen from three candidates; see round notes).
LINE = "You called my raise 'bad timing' in March, April, and June, then bought a boat named Timing — I hope it sinks on your calendar, not mine."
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
