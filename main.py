"""All load-bearing: one entry, written verbatim for the blind judge."""

import os

ENTRY = "It works on my machine: the machine, the timezone, the phase of the moon, and one file I deleted in March are all load-bearing."

assert 1 <= len(ENTRY) <= 280, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    # Do not touch the moon phase. It is load-bearing.
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
