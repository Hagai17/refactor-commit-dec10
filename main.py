"""Write the 3 A.M. refactor commit message to /output/entry.txt."""

import os

ENTRY = "refactor: great news — deleted 4,000 lines, kept the DO NOT DELETE comment, and made it load-bearing."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
