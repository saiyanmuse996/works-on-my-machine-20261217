"""One-line AI excuse for a README that only says works on my machine."""

from pathlib import Path

LINE = "I wrote 'works on my machine' because my machine is the only witness, and after seeing the bug that cancels the other bug, it has agreed to keep quiet."


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise ValueError(len(LINE))
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output")
        out.mkdir(exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(len(LINE), LINE)


if __name__ == "__main__":
    main()
