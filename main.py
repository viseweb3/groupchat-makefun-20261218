"""One reply that ends the group-chat argument: nobody dares type next."""

from pathlib import Path

RULING = (
    "Official ruling: whoever types next has volunteered to host, cook, "
    "clean, and explain this entire argument to Grandma."
)


ENTRY = RULING


def main() -> None:
    if len(RULING.split()) > 25:
        raise ValueError("ruling must stay within 25 words")
    if len(RULING) > 280:
        raise ValueError(f"ruling is {len(RULING)} characters, over the 280 cap")
    entry_path = Path("/output/entry.txt")
    entry_path.parent.mkdir(parents=True, exist_ok=True)
    entry_path.write_text(RULING, encoding="utf-8")


if __name__ == "__main__":
    main()
