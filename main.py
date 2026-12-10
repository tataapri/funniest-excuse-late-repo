"""Write the funniest one-line excuse for being late to /output/entry.txt."""

import os

ENTRY = "I got stuck behind a hearse, and overtaking felt rude."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
