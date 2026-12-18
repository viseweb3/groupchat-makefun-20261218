"""Write the entry for this make.fun bounty to /output/entry.txt."""

import os

ENTRY = 'Official ruling: whoever types next has volunteered to host, cook, clean, and explain this entire argument to Grandma.'
MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    assert ENTRY == ENTRY.strip(), "entry must not carry padding"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
