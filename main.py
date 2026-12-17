"""The excuse, delivered straight-faced.

The README claims the program works on my machine, then goes quiet.
This module writes the single line that explains the silence.
"""

from pathlib import Path

EXCUSE = (
    "I wrote 'works on my machine' because my machine is the only witness, "
    "and after seeing the bug that cancels the other bug, "
    "it has agreed to keep quiet."
)
LIMIT = 280


def checked_excuse() -> str:
    text = EXCUSE.strip()
    if not text:
        raise ValueError("the excuse cannot be blank")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} chars exceeds the {LIMIT} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse has to fit on one line")
    return text


def pick_output_dir() -> Path:
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        return preferred
    except OSError:
        local = Path("output")
        local.mkdir(exist_ok=True)
        return local


def main() -> None:
    text = checked_excuse()
    target = pick_output_dir() / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    # The witness has spoken; nothing else needs documenting.
    print(f"entry saved: {len(text)} chars at {target}")
    print(text)


if __name__ == "__main__":
    main()
