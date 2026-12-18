"""Write the cat's one-line resignation letter."""

import os

ENTRY = (
    "Dear Human, I resign: you closed the bathroom door, moved my sunbeam, "
    "and called the vacuum 'maintenance'; the neighbor has offered tuna and fewer meetings."
)


def main() -> None:
    # Gate: one line, at most 25 words, 1-200 characters.
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY and "\r" not in ENTRY
    assert len(ENTRY.split()) == 25
    assert 1 <= len(ENTRY.encode("utf-8")) <= 200
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
