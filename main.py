"""Write the 3 A.M. refactor commit message to /output/entry.txt."""

import os

ENTRY = (
    "refactor: great news — deleted 4,000 lines, kept the DO NOT DELETE "
    "comment, and made it load-bearing."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
