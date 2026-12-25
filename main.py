"""One line from the suitcase after the trip."""

import os

TEXT = (
    "I carried your souvenirs, your wet swimsuit, and one shoe you swear "
    "was not yours. Open me slowly. I have seen some things."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
