"""The suitcase reports back after the trip."""

import os

# Souvenirs, wet swimsuit, one unexplained shoe.
CARGO = "I carried your souvenirs, your wet swimsuit,"
SHOE = "and one shoe you swear was not yours."
WARNING = "Open me slowly. I have seen some things."
LIMIT = 200


def build_line() -> str:
    beats = [CARGO, SHOE, WARNING]
    return " ".join(beats).strip()


def check(line: str) -> None:
    assert line, "line must not be empty"
    assert len(line) <= LIMIT, len(line)
    assert "\n" not in line


def emit(line: str) -> None:
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    line = build_line()
    check(line)
    emit(line)
