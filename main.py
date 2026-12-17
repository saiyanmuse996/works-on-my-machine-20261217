"""All load-bearing: one entry, written verbatim for the blind judge.

The joke: the excuse escalates from machine to timezone to moon phase
to a long-deleted file, each one quietly holding the whole system up.
"""

import os

ENTRY = (
    "It works on my machine: the machine, the timezone, the phase of "
    "the moon, and one file I deleted in March are all load-bearing."
)

assert 1 <= len(ENTRY) <= 280, len(ENTRY)


def write_entry():
    for folder in ("/output", "output"):
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            return path
        except OSError:
            continue
    raise OSError("no writable output folder")


if __name__ == "__main__":
    # Do not touch the moon phase. It is load-bearing.
    print(write_entry(), len(ENTRY))
