"""Santa owns up to delivering the wrong gift."""

import os

APOLOGY = (
    "Ho ho-sorry, the elves labelled your present 'fragile: do not "
    "shake,' so naturally I shook it, heard socks, panicked, and "
    "gave you the reindeer's lunch instead."
)


def write_entry(text: str) -> None:
    destination = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(destination), exist_ok=True)
        with open(destination, "w", encoding="utf-8") as stream:
            stream.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as stream:
            stream.write(text)


if __name__ == "__main__":
    write_entry(APOLOGY)
    print(APOLOGY)
