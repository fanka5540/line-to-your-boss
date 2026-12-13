"""Contest entry for "One Line to Your Boss You'd Never Send".

Writes the one line to /output/entry.txt.
"""

import os

# Entry text (chosen from three candidates; see round notes).
LINE = "Funny how my 11:47 p.m. fix became 'per my last email' at 9:02 a.m. — the email where you approved the bug yourself, with a thumbs-up emoji."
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
