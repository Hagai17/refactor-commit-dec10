import os
ENTRY = "refactor: great news — deleted 4,000 lines, kept the DO NOT DELETE comment, and made it load-bearing."
def main():
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.strip() and "\n" not in ENTRY
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
