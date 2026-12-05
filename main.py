"""One line to my past self, moments before that trade.

Writes the single warning line to /output/entry.txt. The program is
deliberate and small: it holds exactly one line of text, checks that the
line is really one line and inside the competition's 1-280 character
window, and then writes it out as UTF-8.
"""

# The entry: one line to my past self before the 100x long.
LINE = "Past me, don't open that 100x long on the dog coin at 2 a.m. — it dumps 40% before sunrise and liquidates you along with next month's rent."

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 280


def check_line(line):
    """Refuse anything that is not a single line in the allowed range."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            "entry is %d characters, but one line must be %d-%d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )


def main():
    check_line(LINE)
    import os

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    # Read it back and confirm the file holds exactly the line we meant.
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        saved = handle.read()
    if saved != LINE + "\n":
        raise ValueError("written file does not match the entry line")
    print(
        "wrote %d characters (%d bytes) to %s"
        % (len(LINE), len(saved.encode("utf-8")), OUTPUT_PATH)
    )


if __name__ == "__main__":
    main()
