"""Write the houseplant's one-line text to /output/entry.txt."""

import os

LINE = "I dropped my best leaf on your pillow so you'd find the body."


def main() -> None:
    assert 1 <= len(LINE) <= 140 and len(LINE.split()) <= 20
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
